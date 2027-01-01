# Fluctuating dynamics near an A₃ glass singularity below six dimensions (PC-3048)

**Summary.** *Part (a).* Near an A₃ singularity of mode-coupling theory (MCT) the local deviation $g(x,t)$ of the density correlator from its plateau obeys a stochastic equation with a random field that is frozen in time, a gradient term, the MCT memory kernel and a cubic term, Eq. (E). All couplings are given by the static structure factor. The upper critical dimension is 6. The derivation rests on four assumptions [H1]–[H4] (Sec. 1, 7). (E) is the leading order in one small parameter, $g_0$, the amplitude below which fluctuations are strong (Sec. 5). Its leading correction from ladder loops is known as well: the random field is not strictly frozen, it makes a slow random walk while the correlator decays, (2.20′), and with this field (E) has to be used in its two-time form (2.20″). That further loops of this kind are smaller is derived for regions that move, for any fixed number of time steps; for many time steps, and where a region at rest begins to move next to others, it is supported by numbers ([H4]).
*Part (b).* In $d=3$ the mean-field laws $1/\ln^2t$ and $-B\ln t$ do not survive close to the singularity; $\ln t$ remains the scaling variable, with effective exponents of random-field hysteresis. They hold for $|\sigma|\gg\sigma_G=\mu_3g_0^3$, with $g_0$ from Sec. 5; closer to it only the first stage of the decay follows mean field. The window of the law $-B\ln t$ is limited at any distance. In $\ln t$ it has the width $1.9\,\mu_3^{-1/3}|\sigma|^{-1/6}$ for $|\sigma|\ge\sigma_G$, is nowhere wider than $1.5\,\ell_0$, $\ell_0=[\zeta(2)/(\mu_3g_0)]^{1/2}$ (2.3 decades for the square well, 2.7 with the full memory kernel), and closes for $\sigma\to0$ on the path $\mu_1=0$. The singularity moves to $\mu_1=-0.66(3)\,\mu_3g_0^2$. There $1/\ln^2t$ is replaced by a plateau with a very slow drift, compatible with the expected $(\ln t)^{-\theta}$, $\theta\approx0.02$, and the decay below it is a function of $\ln t/\ln t_*$ with a fixed height and $\ln t_*\propto|\sigma-\sigma_c|^{-\varphi}$, $\varphi=1.2$–$1.45$ measured, depending on the time scale (Sec. 12), 1.33(23) expected (mean field: $\frac16$). About half of this decay is still nearly straight in $\ln t$, over 0.3–0.5 $\ln t_*$, but its slope and width do not follow the mean-field law. In $d=4$ and 5, simulated with noise that is strong on the scale of the lattice constant, the same scaling form holds with $\theta=0.11(2)$ and 0.20(3) instead of 2 at the singularity, and with $\varphi=0.95(7)$ and 0.90(5) instead of $\frac16$ below it (effective exponents over one decade of $|\sigma-\sigma_c|$, on lattices with $L\le32$ in $d=4$ and $L\le16$–32 in $d=5$; the errors do not contain finite-size effects); for weak noise this is expected there by universality. What is proved, simulated and conjectured is listed in Sec. 15.

**Where to find what.** (a): result, Sec. 1; derivation, Secs. 2.1, 2.2 (plateau and frozen field), 3 (gradient) and 4 (dynamics at $\lambda\to1$); which diagrams are kept and which are dropped, Secs. 2.3–2.5, 5 and 7, with details on the dropped loops in Apps. A and B; numbers, Sec. 6. (b): result, Sec. 8; exact statements with proofs, Sec. 9; far from the singularity, Sec. 10; on the path $\mu_1=0$, Sec. 11; at the shifted singularity, Sec. 12; other dimensions and the effect of the dropped loops, Sec. 13; consequences for a fluid, Sec. 14; level of control, Sec. 15; the gap to a full answer, Sec. 16.

Labels: **[D]** derived here, algebra checked by computer where a script is named; **[N]** numerical; **[C]** taken from a cited source; **[H1]–[H4]** assumptions, listed
in Sec. 1. Scripts are in `code/`, their printed output in the `.out` files next to them (`code/README.md` lists the commands).

Units: hard-core diameter 1. $n$ density, $S_k$ structure factor, $c_k=(1-1/S_k)/n$ direct correlation function,
$F(k,t)=\langle\rho_k(t)\rho_{-k}(0)\rangle/N=S_k\phi_k(t)$, $f_k$ plateau of $\phi_k$, $F_c=Sf$, $\int_q=\int d^dq/(2\pi)^d$, $\ell=\ln t$, $\zeta(2)=\pi^2/6$.
$\sum_k$ runs over the wave-number grid that discretises the mode-coupling (MCT) functional; shell $k$ has $w_k=\Omega_dk^{d-1}\Delta k/(2\pi)^d$ modes per unit volume.
"LJS" is Laudicina, Janssen, Szamel, arXiv:2512.13092. Their construction at A₂ is summarised in `M1_A2_construction.md`. "GS" is Götze and Sperl, cond-mat/0205289.

---
# Part (a). The effective stochastic equation

## 1. Result

Near an A₃ singularity of MCT, for times on the plateau,
$$\phi_k(x,t)=f_k+(1-f_k)\,[a_k\,g(x,t)+X_k\,g(x,t)^2+\dots],\qquad F(k,t)=S_k\langle\phi_k(x,t)\rangle_s ,$$
$$\boxed{\;\sigma+s(x)=-\Gamma\nabla^2g+\mu_1g+\mu_2g^2+J[g]+\mu_3g^3\;},\qquad
J[g](x,t)=\frac{d}{dt}\int_0^t g(x,t-u)\,g(x,u)\,du-g(x,t)^2, \tag{E}$$
$s$ is a time-independent Gaussian field with $\langle s\rangle=0$, $\langle s(x)s(y)\rangle=\Delta\sigma^2\,\delta(x-y)$.
$\mu_2=0$ at A₃; $\mu_1=0$ on the path through A₃ along which $\sigma$ is the leading control variable.

| coupling | microscopic expression | source |
|---|---|---|
| $\sigma$ | $\sum_k a^*_k(1-f_k)\{\mathcal F_k[V;f]-\mathcal F_k[V^c;f]\}$, $V^c$: vertex at the singularity | [C: GS] |
| $\mu_1$ | $-\sum_k a^*_k\{\delta A^{(1)}a+2A^{(2)}[a,Y]-2aY\}_k$ | [C: GS, $-\epsilon_2$ without its term $\propto\epsilon_1$]; Sec. 4 |
| $\mu_2$ | $1-\sum_k a^*_kA^{(2)}_k[a,a]=1-\lambda$ | [C: GS] |
| $\mu_3$ | $\sum_k a^*_k\{a^3+2aX-2A^{(2)}[a,X]\}_k$ | [C: GS] |
| $\Gamma$ | $-\frac1{4d}\sum_k a^*_k(1-f_k)\int_p V_{k;p,l}\,f_l(1-f_p)a_p\;[G\nabla_K^2G-\lvert\nabla_KG\rvert^2]/G^2\big\rvert_{K=k}$, $\;l=k-p$ | [D] Sec. 3.2; operator [C: cond-mat/0605733] |
| $\Delta\sigma^2$ | $\left(\frac{d\sigma}{dn}\right)^2nS_0+\sum_k(a^*_k)^2\frac{2f_k(2-f_k)}{(1-f_k)^2\,w_k}$ | [D] Sec. 2.2, an estimate |

$V_{k;p,l}=nS_kS_pS_l[\hat k\cdot(p\,c_p+l\,c_l)]^2/k^2$; $a,a^*$ right and left critical eigenvectors; $A^{(1)},A^{(2)},X,Y,G$ are defined where they are used. All entries need only $S_k$ at the
singularity and its derivatives with respect to density and temperature. $\Delta\sigma^2$ is an estimate because its second term assumes Gaussian statistics of the hard modes. A Cauchy–Schwarz bound that does not use this
assumption, but MCT's value of $f_0$, exceeds the estimate by 8 % at the A₃ point of Sec. 6 (Sec. 2.2).

**In what sense this is a resummation.** The mean field is MCT. The fluctuations that dominate below $d=6$ are *critical ladders*, MCT bubbles in series that carry a small total momentum. A loop of
ladders is most singular when it is closed by a frozen fluctuation of the local distance to the singularity. (E) sums all tree diagrams of critical ladders with such insertions, to all
orders. Their weights are not taken from an enumeration of diagrams; they follow from expanding the local MCT closure [H1] in the frozen source. The assumptions are:

* **[H1]** the hard modes ($k=O(1)$) obey MCT, also when the local structure varies slowly in space. This is the closure used by LJS.
* **[H2]** the hard modes are in equilibrium at the instantaneous density of their neighbourhood. This is exact for a density mode of vanishing wave number.
* **[H3]** the fluctuations of the hard modes' structure factor in a finite region are those of Gaussian variables. It is used only for the second term of $\Delta\sigma^2$.
* **[H4]** loops of critical ladders without frozen insertion are negligible. By naive power counting they are at least as relevant as the kept terms. In the static theory Sec. 2.5 shows to all orders that each of them is of relative order $g_0$ or smaller (close to local instabilities the effect is larger, but it still vanishes for $g_0\to0$).
  In the dynamics their leading effect for $g_0\to0$ is that the random field is not strictly frozen: while $g(x,t)$ decays by $\Delta g$, the field at $x$ makes a random walk with the variance $4\mathcal T|\Delta g|$, (2.20′). For the square well of Sec. 6 this is 5 % of $\Delta\sigma^2$ for $\Delta g=g_0$. With this field (E) has to be used in its two-time form (2.20″). To leading order $g(x,t)$ is then the solution for a frozen field with the present value. The walk weakens the memory term by a relative amount of order $[\mathcal T/(\mu_3\Delta\sigma^2)](\mu_3g_0)^{1/2}$ in $d=3$, (2.17), which vanishes with $g_0$ (1–2 % for the square well). To all orders, the loops can change only the coefficient of $J$ at second order in $g$, and they come only from chains of times with comparable distances (Sec. 2.5).
  Further loops are smaller at every order where all regions within the range of the response move fast, as long as the number of time steps is fixed. At a region at rest next to a moving one this is not so, but such a region starts to move at once, and then it holds again (two loops, numbers for up to eight time steps, Sec. 2.5(e)). Not proved is it for the limit of many time steps, for the last stage before $g$ comes to rest, and for three and more loops where regions begin to move. Two loops are calculated for a $g$ that is uniform in space (about 0.1 % for the square well), three loops for up to twelve time steps. For $\mu_1<0$ the walk can also change the state in which a region comes to rest. In a simulation with a simplified rule this and the changed variance of the field move the branch by about $-0.5\,\tau\,\sigma_G$, $\tau=g_0\mathcal T/\Delta\sigma^2$, i.e. $-0.006$ to $-0.007\,\sigma_G$ for the square well (Sec. 13).

**What is new and what is not.** Known before:
* $\sigma,\mu_1,\mu_2,\mu_3$ and the reduction for uniform $g$ (GS).
* For $\lambda<1$ and without $\mu_3$, (E) is the equation of stochastic beta-relaxation (Rizzo, arXiv:1405.6557), derived from diagrams by LJS. LJS state $d_c=6$ at A₃. They expect that the equation there can be derived along the same lines if higher orders of the expansion are kept, and, without giving a range, that the logarithmic decay persists. Part (b) finds the latter only at a distance from the singularity.
* At A₂: to all orders, the leading diagrams of the static replica theory are those of a cubic field theory in a frozen Gaussian random field (Franz, Parisi, Ricci-Tersenghi, Rizzo, arXiv:1105.5230); static formulas, in the replica-HNC approximation, for the counterparts of $\Gamma$, of $\Delta\sigma^2$ and of the couplings of the cubic theory, with a Ginzburg criterion (Franz, Jacquin, Parisi, Urbani, Zamponi, arXiv:1206.2482, arXiv:1210.7304, where the gradient coefficient is called $\sigma$). At A₃: the mapping on a $\phi^4$ theory in a random field with $d_c=6$, at one loop (Franz, Parisi, Ricci-Tersenghi, arXiv:1203.4849); the logarithmic decay from the static replica theory, together with the remark that its fate beyond mean field is not understood (Leuzzi, Rizzo, arXiv:2403.07565).
* From inhomogeneous MCT at A₃ (Nandi et al., arXiv:1401.3253): $d_c=6$, a correlation length $\xi\propto\ln^2t$ at the singularity, and the remark that the A₂ line corresponds to the spinodal line of the random-field Ising model and the A₃ point to the critical point at which it ends. Whether MCT is right above $d=6$ is left open there; see Sec. 13. For the critical end point of liquids whose overlap with a reference configuration is constrained, the random-field Ising class was derived by Biroli, Cammarota, Tarjus and Tarzia (arXiv:1309.3194).
* The driven random-field Ising model at zero temperature as a model of the A₂ transition: rare athermal droplets displace the spinodal and change its nature in every finite dimension, but do not remove it (Nandi, Biroli, Tarjus, arXiv:1507.06422). The critical end point of the spinodal line is left out there ("deserves a specific treatment").
* $\Gamma$ in MCT as an operator between the critical eigenvectors (cond-mat/0605733, arXiv:1305.4136).

I found no published counterpart of: equation (E) with gradient, frozen noise and the kernel $J$ at $\lambda=1$; the expression (2.6) for $\Delta\sigma^2$, in which the density fluctuations enter through $d\sigma/dn$; the all-order arguments of Sec. 2.5 and the results (2.15)–(2.22) on the loops in the dynamics, among them the exact spectrum (A.1) of the ladder in a moving background and the random walk (2.20′) of the field; and, in Part (b), the exact statements of Sec. 9(vi), the law of motion (9.5) for (U), and the fate of the two logarithmic laws in numbers. (That a delay at states that have just become unstable changes the velocity law of mean-field models is known from depinning, see Sec. 9(vii).) The formula for $\Gamma$ in terms of $S_k$ is an evaluation of the known MCT operator. How the frozen field is related to the diagrams of LJS is discussed in Sec. 2.4. (E) holds to leading order in the coupling $g_0$ of Sec. 5, with $\sigma$ and $\mu_1$ measured from the shifted singularity.

## 2. Fluctuations around the MCT plateau

### 2.1 The plateau as a static problem [C, D]
In MCT the plateau can be found without dynamics (Szamel, arXiv:1004.3526): take an equilibrium configuration at time 0 (the reference) and the metastable state it belongs to. In a finite region two overlaps
have to be distinguished: $p_k=C_k(t,0)$, a plateau configuration with the reference, and $q_k=C_k(t,t')$, two plateau configurations. (arXiv:1004.3526 treats $p=q$; the following is the extension to $p\ne q$.) The closure couples two configurations $a,b$ of a hard
mode by the Boltzmann factor $\exp(M_k[C_{ab}]\,\rho_a\rho_b)$, where $M_k=\mathcal F_k/S_k$ is the plateau of the memory function. Take one reference and $m\to0$ copies in its state, with coupling $M[p]$ to the reference and $M[q]$ among the copies. Decoupling the latter gives each copy the
stiffness $1/\chi_k=1/S_k+M_k[q]$ and the frozen force $M_k[p]\rho_k(0)+\zeta_k$, $\langle\zeta_k\zeta_{-k}\rangle=M_k[q]$. Therefore
$$p_k=S_k\chi_kM_k[p],\qquad q_k=\chi_k^2\{S_kM_k[p]^2+M_k[q]\}. \tag{2.1}$$
$p=q=F$ gives $\chi=S-F$ and $f_k/(1-f_k)=\mathcal F_k[f]$, the MCT equation. Linearise around it, with $M'_{kk'}=\partial M_k/\partial F_{k'}$ and with sampling noise $\eta_p,\eta_q$ of a finite region:
$$\delta p=\eta_p+\chi\,(S\,M'\delta p-F\,M'\delta q),\qquad \delta q=\eta_q+\chi\,(2F\,M'\delta p+(\chi-2F)M'\delta q). \tag{2.2}$$
Two combinations decouple (`noise_strength.py`):
$$c=2\delta p-\delta q:\quad c=2\eta_p-\eta_q+\chi^2M'c;\qquad\quad e=\delta p-\delta q:\quad e=\eta_p-\eta_q+\chi(S-2F)M'e. \tag{2.3}$$
With $c=S(1-f)y$ the operator $\chi^2M'$ is $A^{(1)}_{kp}=(1-f_k)(\partial\mathcal F_k/\partial f_p)(1-f_p)$; its largest eigenvalue $E$ is 1 at the singularity. The operator of $e$ is not critical: its largest eigenvalue is 0.589 at the
A₃ point of Sec. 6 and 0.450 for hard spheres [N: `e_operator.py`]. So $\delta p=\delta q=c$ up to non-critical terms: **the critical amplitude is a property of the metastable state**, the same for all pairs of plateau times, and it is driven by
$2\eta_p-\eta_q$. This is why $s(x)$ in (E) does not depend on time. (If all copies are given the same $S_k$ as a constraint, $\chi=S-q$ replaces $1/\chi=1/S+M[q]$. The equation for $c$ stays the same.)

### 2.2 The frozen random field [D]
**(i) Hard modes** [H3]. Shell $k$ of a region of volume $v$ has $N_k=w_kv$ modes. For Gaussian variables $\langle\eta_p^2\rangle=(SF+F^2)/N_k$ and $\langle\eta_p\eta_q\rangle=\langle\eta_q^2\rangle=2F^2/N_k$, so $\langle(2\eta_p-\eta_q)^2\rangle=2F_k(2S_k-F_k)/N_k$.
The left critical vector of (2.3) is $a^*_k/[S_k(1-f_k)]$. The projected noise has the strength
$$\Delta\sigma^2_{\rm hard}=\sum_k(a^*_k)^2\,\frac{2f_k(2-f_k)}{(1-f_k)^2\,w_k}. \tag{2.4}$$
A replica calculation ($m\to1$) for a single mode gives the same (`noise_strength.py`). If the structure factor of every region is held fixed, the factor $(1-f_k)^{-2}$ is absent; $-(m_2+m_3)$ of the replica-HNC theory
(arXiv:1206.2482, Supporting Information) has that form. The difference between the two forms, a factor 6 and 4 in the examples of Sec. 6, shows how strongly (2.4) depends on [H3].

**(ii) Soft density** [H2]. Let $\rho(x,t)$ be the coarse-grained density fluctuation. At fixed kernel arguments, write (2.1) as $p=S(0)\chi(t)M_p$, $M_p\propto v(t)v(0)$, $q=\chi(t)^2\{S(0)M_p^2+M_q\}$, $M_q\propto v(t)^2$: the structure and the vertex $v$ (including a factor $\sqrt n$) enter with the density at the times to which they belong.
Differentiating at $p=q=F$,
$$2\,dp-dq=F(2-f)\,d\ln S(0)+F(1-f)\,d\ln v(0)^2. \tag{2.5}$$
Everything that refers to the later time $t$ cancels. What remains is the full density derivative of the plateau equation, taken at the density of time 0. The critical source is therefore $\sigma'\rho(x,0)$ with $\sigma'=d\sigma/dn$, the derivative of $S_k$ and $c_k$ at fixed temperature, and has variance $\sigma'^2nS_0$.
The structure is formed at the instantaneous density. Later the density relaxes elastically to $f_0\rho(0)$ on average, the structure does not. In total
$$\Delta\sigma^2=\sigma'^2nS_0+\Delta\sigma^2_{\rm hard}. \tag{2.6}$$
This is for Brownian dynamics at fixed temperature. With Newtonian dynamics the energy is a second conserved field and adds a term $\propto(d\sigma/dT)^2$.

**(iii) A lower bound.** Let $s$ be the total source and $\bar\rho$ the plateau average of the density. If $c$ is a property of the state, its covariance with the density is the same at time 0 and at all plateau times, $\langle s\bar\rho\rangle=\langle s\rho(0)\rangle=\sigma'nS_0$. With $\langle\bar\rho\bar\rho\rangle=nF_c(0)$ the Cauchy–Schwarz inequality gives
$$\Delta\sigma^2\;\ge\;\sigma'^2\,nS_0^2/F_c(0). \tag{2.7}$$
[H3] is not used. Conditions: (a) $e=0$ and an infinitely long plateau; (b) $\sigma'$, $S_0$ and $F_c(0)$ are the true values. (Further conserved fields can only increase the left-hand side; (2.6) itself needs the density to be the only one.) For times short compared with diffusion over the region, $\bar\rho=\rho(0)$, and (2.7) becomes the bound $\chi_4\ge nS_0(\partial C/\partial n)^2$ of Berthier et al.
(cond-mat/0609656), who note that it also holds for Brownian dynamics. In a model with one hard species and one soft mode (2.6) equals the bound exactly (`noise_strength.py`), provided $F_c(0)$ is calculated with the sampling variance of (i), i.e. with a memory of the soft mode $\propto F(2S-F)$. MCT uses $\propto F^2$, which gives a smaller $F_c(0)$
and a larger right-hand side. This is why condition (b) is not met with MCT values: at the A₃ point of Sec. 6 the right-hand side is 0.0170 and (2.6) gives 0.0158; they would agree for $f_0=0.95$ instead of MCT's 0.89. For hard spheres the bound is satisfied. I use (2.6).

LJS obtain instead $\mu^2nF_c(0)$ with $\mu=\sum_ka^*_kc_kS_kf_k$: they keep one of the vertices that make up $\sigma'$ (2.4 below).

### 2.3 Power counting: which diagrams dominate
A critical ladder is $\chi_q=[\Gamma q^2+\mu_1+2\mu_2g+3\mu_3g^2]^{-1}$. The critical amplitude has two kinds of correlations,
$$\langle g_qg_{-q}\rangle=\Delta\sigma^2\chi_q^2+T_{ii'}\,\mathcal T\chi_q,\qquad \mathcal T\simeq\sum_k(a^*_k)^2/w_k, \tag{2.8}$$
frozen differences between regions (double pole) and fluctuations inside a state (single pole). The integer $T_{ii'}$ depends on which of the time arguments of the two factors coincide: $-1$, $-3$, $-4$ for both, one, none (Sec. 2.5). Its differences are the connected correlations inside a state, for example $-1-(-3)=2$ at fixed reference. $\mathcal T$ is estimated from the in-state sampling variance $(S_k-F_k)^2/N_k$ of the overlap of two configurations, projected as in (i). (An equation that derives from an action would have $1/\sum_kw_ka_k^2$ instead, 22 % less at the A₃ point of Sec. 6. The difference measures the uncertainty of $\mathcal T$.) One-loop contributions to the right-hand side of (E) for uniform $g$:

| | diagram | contribution | at A₃ |
|---|---|---|---|
| 1 | two ladders on the parallel lines of one bubble, closed by one insertion $\Delta\sigma^2$ | $-\lambda\,\Delta\sigma^2\int_q\chi_q^2$ | cancels with 2 (frozen insertion; for the causal covariance taken literally see Sec. 2.4(i)) |
| 2 | two ladders in two bubbles in series, closed by one insertion | $+\Delta\sigma^2\int_q\chi_q^2$ | cancels with 1 (frozen insertion) |
| 3 | the same two ladders attached to a third one by a vertex with four ladder legs (Sec. 4) | $+3\mu_3g\,\Delta\sigma^2\int_q\chi_q^2$ | **leading** |
| 4 | loops without insertion, two or more vertices with three ladder legs | $\propto\int_q\chi_q^2$ in the ladder's self-energy; naively as relevant as 3 | drops out of the static equation; weakens the memory term by a relative amount that vanishes with $g_0$ (Sec. 2.5) |
| 5 | loop without insertion, one vertex with three ladder legs | $-2\mathcal T\int_q\chi_q$ | after subtraction of its value at $g=0$ (a shift of $\sigma$): smaller by $g\,\mathcal T/\Delta\sigma^2$ |
| 6 | loop without insertion, one vertex with four ladder legs | $-3\mu_3g\,\mathcal T\int_q\chi_q$ | smaller by $\mathcal T/(\Delta\sigma^2\chi_q)$ |
| 6′ | the same with the background inserted in the loop, second term of (2.12) | $+12\mu_3g^2\,\mathcal T\int_q\chi_q^2$ | smaller by $g\,\mathcal T/\Delta\sigma^2$, like row 5; equivalent to $\Delta\sigma^2\to\Delta\sigma^2+4\mathcal Tg$ in row 3; for a moving $g$ see (2.20′) |
| 7 | one line of the loop carries $e$ instead of $c$ | $\propto\int_q\chi_q$ | smaller by one power of $g$ |

![Scheme 1](figures/scheme1.png)

*Scheme 1. Diagram classes (`scheme.py`). (a) Elements. (b) Vertices between critical ladders in terms of MCT bubbles; for a frozen amplitude the vertex with three ladders is $1-\lambda=0$. (c) Loops closed by a frozen insertion: rows 1 and 2 of the table cancel, row 3 and its iterations are summed by (E). (d) Loops that are dropped.*

*Several loops.* A diagram with $L$ insertions is most singular if cutting the insertions leaves a tree of ladders. These trees are what one gets by solving (E) iteratively in powers of $s$. This is the usual situation of random-field problems. For A₂ it is worked out in arXiv:1109.4759 (statics) and stated in arXiv:1405.6557 for the dynamics at all orders.

### 2.4 Relation to the diagrams of LJS
**(i) Weights.** In the process of LJS a hard line absorbs a soft mode at its late end (factor $u^+(t)$) and emits one at its early end (factor $u^-(t')$), $\delta F(t,t')\propto u^+(t)+u^-(t')$, and the causal covariance is
$\langle u^+(t)u^-(t')\rangle=F_c\,\Theta(t-t')$. With this covariance taken literally as the only contraction, two insertions on parallel lines can be contracted in two ways, two insertions on lines in series in one, and rows 1 and 2 add up to $1-2\lambda$ at one loop
(time-domain check `check_covariance.py`: 0.1062 and 0.0255 against 0.1057 and 0.0255 predicted at coupling 6 and 9; at coupling 4.5, where the available time window is short, 0.549 against 0.667; the same observation is made in an open Commons submission, #12785).
With the symmetrised form that LJS use to obtain a quenched field (their section "Asymptotic Dynamics Beyond Mean-Field") they give $1-\lambda$. (E) does not depend on this: its insertion is frozen, and rows 1 and 2 cancel at $\lambda=1$. What the literal diagrams leave out is shown in (ii).

**(ii) What is missing, in a case that can be summed exactly.** Take a strictly frozen density shift $u$ and fixed memory kernels. For one hard line $F=S-(S^{-1}+M)^{-1}$ and $dS/dn=cS^2$ at fixed $c$, so
$$\frac{dF}{dn}=x+w,\qquad x=cF(S-F),\quad w=cSF. \tag{2.9}$$
In $x$ the soft mode acts inside the line, through the relaxation rate $\propto1/S$, once at each end. $w$ is the change of the static weight $S$ of the line. For two parallel lines the exact second-order term is
$$(x_1+w_1)(x_2+w_2)=2x_1x_2+w_1w_2(1-f_1f_2)+w_1w_2. \tag{2.10}$$
The first term is LJS's diagram with its weight 2. The second has the form $w(1-f)$ of a change of relaxation rate, now for the pair of lines. I interpret it as a soft mode exchanged between the lines, a contribution of vertex V22 beyond its lowest-order form. The third is the soft-mode part of the static
four-point weight of the pair, which is zero in the lowest-order cluster expansion of arXiv:0705.3645. LJS's diagrams are correct but incomplete.

**(iii) Consequence.** The missing pieces are static weights at the ends of lines, exchange between parallel lines, the factor $n$ of the kernel, $dc_k/dn$ (three-body correlations in the vertices) and the change of $M$ through inner lines, which
builds the ladder. The density derivative $\sigma'$ sums all places where a soft mode of zero momentum can be attached. I use this conservation law instead of enumerating the corresponding diagrams of arXiv:0705.3645, which I have not done.
The missing pieces are large: for hard spheres $\sigma'^2nS_0=0.032$, the absorption vertex alone gives $6.9\times10^{-7}$ (with our reading of the formula of LJS, Sec. 6). The final equation of LJS contains one frozen field, so its form is not affected by (i); for its noise strength this text uses (2.6).

**(iv) The class without soft line of Szamel, Flenner and Hayakawa** (arXiv:1305.4136), two parallel ladders joined by V22, has a double pole too. They find it *negative* and dominant for hard spheres, $b^{(1)}=-0.1065$, $b^{(2)}=-0.0707$. In units of (2.6), i.e. multiplied by $n[2g(1-\lambda)]^2=1.606$ with their constant $g=2.42$, this is $-0.17$
($b^{(1)}$ alone, `b1_class.py`) and $-0.29$ (both), against $+0.126$ from (2.6). At the A₃ point of Sec. 6 $b^{(1)}$ gives $-0.0011$ against $+0.0158$; no formula for $b^{(2)}$ is published. A variance cannot be negative.
This class must therefore be compensated by others that are not in that paper, for example two ladders joined by two persistent hard lines, which give the $2F^2$ in $\langle\eta_q^2\rangle$. (2.4) is the value of the whole sum within [H1] and [H3]. I have not matched it diagram by diagram.

### 2.5 Loops without frozen insertion at λ = 1 [D, N] (`class4_checks.py`, `dyn_loops*.py`)
Class 4 has to be excluded at all orders, because its naive size does not contain the small parameter $g_0$. Relative to the kept terms at $|g|\sim g_0$ (Sec. 5) each loop without insertion costs only a factor $\mathcal T/(\mu_3\Delta\sigma^2)$, 0.09 at the A₃ point of Sec. 6, and each insertion of the background $g$ into such a loop
brings a factor $1/(\mu_3g_0)$. arXiv:1203.4849 found the cancellation at one loop, supported it by simulation, and noted that its general mechanism remained to be found. In the static theory the mechanism is that **at $\lambda=1$ a frozen amplitude decouples from the three-ladder vertices**.

*Setting.* Static replica field theory of arXiv:1203.4849, $n\to1$. The fields are the overlaps $\phi_i$ of pairs $i=(ab)$ of replicas; $V_{ijk}$ is the vertex of $\frac{\omega_1}6{\rm Tr}\phi^3+\frac{\omega_2}6\sum_{ab}\phi_{ab}^3$ with $\lambda=\omega_2/\omega_1=1$, $\omega_1=1$; $\mathbf 1=(1,\dots,1)$; $U_{ij}$ is the number of replicas common to $i$ and $j$.
The critical part of the propagator is $\mathcal T\,T\chi+\Delta\sigma^2\,\mathbf{11}^T\chi^2$, where $T=1-[U-\frac4n\mathbf{11}^T]/(n-2)$ projects on the critical modes, the fields whose row sums $\sum_b\phi_{ab}$ are all equal. For all $n$: $\sum_kV_{ijk}=U_{ij}$, $U\mathbf1=2(n-1)\mathbf1$, $UT=\frac4n\mathbf{11}^T$, $T\mathbf1=\mathbf1$, $\mathbf1^T\mathbf1=n(n-1)/2$. At $n=1$:
$$V\mathbf1=U,\qquad U\mathbf1=0,\qquad UT=TU=4\,\mathbf{11}^T,\qquad T\mathbf1=\mathbf1,\qquad\mathbf1^T\mathbf1=0. \tag{2.11}$$

*Frozen background.* For a given random source write $\phi_i=c(x)+\varphi_i$, where $c$ solves the static part of (E). The quadratic term does not enter this equation, since $V\mathbf{11}=U\mathbf1=0$. All trees with frozen insertions are contained in $c$. The background acts on $\varphi$ through the mass $3\mu_3c^2$ in $\chi$ and through the three-ladder vertex, as $c\,U$.
The latter gives a series that ends after one term, because $U\mathbf1=0$:
$$\langle\varphi\varphi^T\rangle=\mathcal T\,[\,T\chi+4\,\mathbf{11}^T\,\chi c\chi\,]. \tag{2.12}$$

*Rule.* Let a uniform leg $\mathbf1$ end at a three-ladder vertex. The vertex becomes $U$ between its two other lines. If one of them is also uniform, or if they are the two ends of one line, the diagram is zero. Otherwise $TUT=4\,\mathbf{11}^T$: the vertex is used up and the far ends of both lines become uniform.
In a diagram that contains only three-ladder vertices and one external leg, every step uses up one vertex and does not lower the number of uniform ends (it raises it by one, or keeps it if one of the lines is the external leg). The vertices run out first, so a zero must occur. **Every such diagram with at least one uniform line vanishes separately.** `class4_checks.py` confirms (2.11) for $n=3$–$8$ and the vanishing for
all one- and two-loop diagrams, in exact arithmetic; for $\lambda=\frac12$ they do not vanish. The two-loop diagrams without uniform lines vanish as well, so that only the one-loop term $-2\mathcal T\chi$ (row 5) is left.

*General vertices.* Integrating out the other modes generates all replica-symmetric cubic invariants, not only these two. For each of them $V\mathbf1=\alpha1+\beta U+\gamma\mathbf{11}^T$, and at $n=1$ $V\mathbf{11}=\alpha\mathbf1$. The coefficient of $g^2$ for a uniform amplitude is $\alpha/2$, so the A₃ condition $\mu_2=0$ is $\alpha=0$. Then $V\mathbf{11}=0$ and $T(V\mathbf1)T=(4\beta+\gamma)\mathbf{11}^T$. The rule
uses nothing else. In the dynamics the other invariants do not change (2.21) either; as outer vertex they give constants, i.e. a shift of $\sigma$ (App. B.5). Lines of non-critical modes carry no factor $\chi$. Contracted to points they give vertices with four or more critical legs, which are contained in the following counting.

*Counting.* Relative to the terms of (E) at $|g|\sim g_0$, a diagram for $\langle\varphi\rangle$ with $L$ loops, $n_W$ vertices $\mu_3c\,\varphi^3$, $n_4$ vertices $\mu_3\varphi^4$, any number of three-ladder vertices, and $m$ uniform lines from (2.12) is of order
$$\frac{g_0\mathcal T}{\Delta\sigma^2}\Big(\frac{\mathcal T}{\mu_3\Delta\sigma^2}\Big)^{L-1}(\mu_3g_0)^{\,n_W+2n_4-m}. \tag{2.13}$$
By the rule each of the $2m$ uniform ends leads to at least one uniform leg at a $W$ or $\varphi^4$ vertex, except at most one, which may be the external leg. A $W$ vertex can take two and a $\varphi^4$ vertex three of them; if all legs of a connected part are uniform, the part is proportional to $\mathbf1^T\mathbf1=0$. So $2m-1\le2n_W+3n_4$, and the total power of $g_0$ in (2.13) is
at least $\frac12+\frac{n_4}2$. It is an integer, hence at least 1. **Order by order, all loops beyond the trees of (E) are of relative order $g_0$**, whatever the value of $\mathcal T/(\mu_3\Delta\sigma^2)$. A reviewer checked this with independent code for all 436 one- and two-loop diagrams (`reviews/review_M2_3.md`). For $d\ge4$ the loops have parts dominated by large $q$, which shift the couplings.

*Near local instabilities.* (2.13) takes $\chi=O(1/\mu_3g_0^2)$ everywhere. For $\mu_1\ge0$ this is safe, because the static functional is convex. For $\mu_1<0$ there are places where the static solution is close to a local instability. With the lowest eigenvalue $\varepsilon$ of the static Hessian in units of $\mu_3g_0^2$ and $\tau=g_0\mathcal T/\Delta\sigma^2$, rows 5 and 6′ are there of order
$\tau/\varepsilon$ and $\tau/\varepsilon^2$, and the loop expansion fails. Taken at face value these terms move the thresholds of local instabilities by $O(\tau^{1/2})\,\sigma_G$: about $0.1\,\sigma_G$ at the A₃ point of Sec. 6, where $\tau=0.012$. This still vanishes for $g_0\to0$, but more slowly than $g_0$. I have not calculated the resummed effect; a simulation of the part that comes from the walk (2.20′) is in Sec. 13.

**The same loops in the dynamics: results** (`dyn_loops*.py`; derivations: Appendices A and B)

*Setting.* The two-time theory is the same field theory with another set of replicas: the configurations at successive times and, for every time step, copies whose total number is $-1$ (Appendix B.1). For a function of $|t-t'|$ that vanishes at $t=t'$ the sum over replicas is zero, and $(\varphi^2)_{ab}+\varphi_{ab}^2$ becomes $-J[\varphi]$. On a background $\varphi$ the three-ladder vertices act on a fluctuation $\psi$ as $W_\varphi\psi=\varphi\psi+\psi\varphi+2\,\varphi\circ\psi$ ($\circ$: element by element; diagonal removed). At $\lambda=1$ a frozen part of the background decouples, as in the statics. In the following $g$ and $\varphi$ are the exact mean, so diagrams with tadpoles are already contained in the background.
The loops depend on the speed of the motion through $y=\chi_q|\partial_\ell g|$, $\ell=\ln t$. For $|g|\sim g_0$ one has $y\sim(\mu_3g_0)^{-1/2}$. So for $g_0\to0$ the motion is *fast*, $y\gg1$, except in the last $\Delta\ln t=O(1)$ before a region comes to rest.

*(a) Which times contribute* [D, all orders; App. B.2]. Only times between the two external ones, and only chains of times with comparable distances. If all distances are hierarchically separated, every loop has its static value.

*(b) One loop, uniform $g$* [D, N]. One loop with $m$ insertions of $\varphi$ adds $-\frac{\mathcal T}{2m}\,\chi^m\,\partial\,{\rm Tr}(TW_\varphi)^m/\partial\varphi_{ab}$ to the right-hand side of (E). For $n\to1$ and any spatially uniform $\varphi$ with zero row sums I find in exact arithmetic
$${\rm Tr}(TW_\varphi)^2=0,\qquad{\rm Tr}(TW_\varphi)^3=-2\Big({\rm Tr}\,\varphi^3+\sum_{ab}\varphi_{ab}^3\Big),\qquad{\rm Tr}(TW_\varphi)^4=0, \tag{2.14}$$
up to products of traces, which vanish in the dynamics. (Zero row sums leave the derivative undetermined by a term $\xi_a+\xi_b$. For a function of $|t-t'|$ this is a constant, and it is zero.) $m=1$ is row 5. The term $m=3$ has the form of the three-ladder vertices themselves. It changes the coefficient of the memory term,
$$J[g]\;\to\;\Big(1-2\mathcal T\int_q\chi_q^3\Big)J[g],\qquad2\mathcal T\int_q\chi_q^3=\frac{2\,\mathcal T}{\mu_3\Delta\sigma^2}\int\!\frac{d^dq}{(2\pi)^d}\,\frac1{(q^2+M^2)^3}, \tag{2.15}$$
where $M^2$ is the mass of the ladder in units of $\mu_3g_0^2$. In $d=3$ the integral is $1/(32\pi M^3)$; at $\mu_1=\sigma=0$, with $M^2=0.242$ (Sec. 11), it is 0.083. On the actual static solution, whose mass varies in space, I find 0.102 (`smooth_response.py`). For the square well (2.15) is therefore a change of 1.8 %.
Each further insertion of $g$ costs a factor $y$. Since $y$ is large, all of them have to be summed. For a $g$ that is linear in $\ell$, and a $\chi_q$ that does not depend on time, the sum is $-\mathcal T\int_q\chi_qF(\chi_q|\partial_\ell g|)$ with
$$F(y)=2-\frac{\pi^2}3y^2+\frac{\pi^4}5y^4-80\,\zeta(2)\zeta(3)\,y^5+\frac{61}{63}\pi^6y^6-120\,[26\,\zeta(2)\zeta(5)+5\,\zeta(3)\zeta(4)]\,y^7+\dots \tag{2.16}$$
Two independent calculations agree: the sum of all graphs (`dyn_loops_graphs.py`, up to $y^6$) and the dynamics on a time lattice (`dyn_loops.py`; in exact arithmetic `dyn_loops_series.py`: closed forms confirmed to 15 digits or more, further coefficients up to $y^{13}$). Write $F=2-\frac{\pi^2}3\kappa(y)\,y^2$, so that $\kappa$ is the reduction of the coefficient of $J$ in units of (2.15). For an unlimited range of $\ln t$ [N] (App. A.3; the error is at most 2 %):

| $y$ | 0.1 | 0.25 | 0.5 | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|---|---|---|
| $\kappa$ | 0.966 | 0.917 | 0.852 | 0.733 | 0.548 | 0.354 | 0.206 | 0.113 | 0.059 |

For $y\to\infty$, $F\to-4\zeta(2)y$ and $\kappa\to2/y$; this is (2.21). With $M$ as above and $v'$ the slope $|\partial_\ell g|$ in the scaled units of Sec. 5, the loop then has in $d=3$ the size
$$\frac{4\,\mathcal T\int_q\chi_q^2}{|\partial_\ell g|}=\frac{\zeta(2)^{1/2}}{2\pi}\;\frac{\mathcal T}{\mu_3\Delta\sigma^2}\;\frac{(\mu_3g_0)^{1/2}}{M\,v'} \tag{2.17}$$
relative to $J$. For $4<d<6$ the power of $\mu_3g_0$ is $(6-d)/4$. **At one loop the change of the memory term thus vanishes with $g_0$**, for any fixed $\mathcal T/(\mu_3\Delta\sigma^2)$, like the term $2\zeta(3)g'g''$ of $J$.
For the square well $g_0$ is not small, and $y$ stays below 1.5 at $q=0$ during the whole motion at $\mu_1=\sigma=0$ (`reviews/review_soft_modes.md`). There (2.15) times $\kappa$ applies, which gives the 1–2 % quoted in this text. These sizes are orders of magnitude, not bounds: if the slope of a uniform $g$ changes on the scale $\ell_0$, the reduction at accessible $\ell_0$ was found up to 1.3 times larger for the profile of App. A.4, and up to 2.2 times for another one (`reviews/review_dynamic_loops.md`). The change of $\chi_q$ with time makes it smaller, see (2.21′).

*(c) Slow motion, $y\ll1$* [D, all orders; App. B.3]. **To second order in $g$ the loops can only change the coefficient of $J$, at every order and also for a $g$ that varies in space.** So they generate no other term of second order that could compete with $J$ or replace the missing $\mu_2g^2$. For uniform $g$ one and two loops give
$$J[g]\to\Big\{1-2\mathcal T\int_q\chi_q^3+\mathcal T^2\int_q\int_p\big(12\,\chi_q^3\chi_p^2\chi_{q-p}+8\,\chi_q^2\chi_p^2\chi_{q-p}^2\big)\Big\}J[g]\qquad(y\ll1), \tag{2.18}$$
and at one loop, for a $g$ that varies in space,
$$J[g_x]\;\to\;J[g_x]-2\mathcal T\sum_{s,t}\chi_{xs}\chi_{st}\chi_{tx}\,J[g_s,g_t]. \tag{2.19}$$
In $d=3$ the double integral in (2.18) is $23/(1728\pi^2M^6)$ in the units of (2.15), i.e. $0.095\,[\mathcal T/(\mu_3\Delta\sigma^2)]^2=0.0008$ for the square well (0.0013 on the actual static solution, `reviews/review_two_loops.md`). The two-loop term has the opposite sign and is 3.4 times the square of the one-loop term.

*(d) Fast motion, $y\gg1$: the random field walks* [D for any number of time steps, N for the continuum; App. A.1, App. B.4]. For any number of time steps and any two-time function $\varphi$ the spectrum of $W_\varphi$ is known exactly. For a decreasing correlator its eigenvalues are negative or zero. So the motion of the background makes the ladder more massive, except for the fields that belong to the eigenvalue 0. These are the static fluctuations inside a single time step, with a simple pole at $\chi^{-1}=0$ as in the static theory, and *one soft mode per time step*: the overlap inside the step at time $u$ is shifted by $d(u)$, and for $g\propto\ln t$ the overlap at any other pair of times by the average
$$\delta\varphi(t,t')=\frac1{t-t'}\int_{t'}^t d(u)\,du .$$
To first order in $d$ such a shift leaves $J[\varphi]$ unchanged at all pairs of times. Let $D_i$ be the shift with $d=1$ in step $i$ only. The soft modes have a double pole,
$$\langle\varphi\varphi^T\rangle\simeq\sum_{i,j}\langle\eta_i\eta_j\rangle\,\chi D_i\,\chi D_j^T,\qquad\langle\eta_i\eta_j\rangle=4\,\mathcal T\,\Phi_{ij}, \tag{2.20}$$
and no other field has one. $\Phi_{ij}$ depends linearly on an overall shift of the overlaps and is equal to $g(t_i-t_j)$ up to a constant of order $|\partial_\ell g|$.

*What this means.* $\chi D_i$ is the response of $\varphi$ to a small field $D_i$ in the equation of motion. So the ladder loops act like a Gaussian field $\eta(x,u)$ on the axis of absolute time, with the covariance $4\mathcal T\,[g(x,|u-u'|)+O(|\partial_\ell g|)]\,\delta(x-y)$, which acts on the overlap at the pair of times $(t,t')$ with its average from $t'$ to $t$. (E) is the equation for the overlap with the configuration at time 0. The field that acts there is
$$s(x)+\bar\eta(x,t),\quad\bar\eta(x,t)=\frac1t\int_0^t\eta(x,u)\,du,\qquad\langle\bar\eta(x,t)\,\bar\eta(y,t')\rangle=4\mathcal T\,\big[g(x,\max(t,t'))+O(|\partial_\ell g|)\big]\,\delta(x-y). \tag{2.20'}$$
**The random field in (E) is not strictly frozen: while $g(x,t)$ decays by $\Delta g$, the field at $x$ makes a random walk with the variance $4\mathcal T|\Delta g|$.** For $t=t'$ (2.20′) is row 6′ of the table in Sec. 2.3. Relative to $\Delta\sigma^2$ the variance of the walk is $4\tau\,|\Delta g|/g_0$, $\tau=g_0\mathcal T/\Delta\sigma^2$; for the square well and $\Delta g=g_0$ this is 5 %. The term $O(|\partial_\ell g|)$ in (2.20′) is $2.96\,|\partial_\ell g|$ for $t=t'$ (App. B.4) [N]. Relative to $g$ it vanishes with $g_0$, but slowly: in L1 it is $5.9/\ln t$. So for the square well the 5 % are an order of magnitude.
The walk does not depend on the speed: for two times $t'\ll t$ the variance of the difference between the two overlaps is exactly $\mathcal T\chi\,[4+4z-2z/(1+z)]$, $z=\chi|\Delta g|$, however slowly $g$ moves (`dyn_loops_soft.py walk`). The first term comes from the fluctuations inside a state. The walk dominates for $z\gg1$, i.e. for every finite fraction of $g_0$ when $g_0\to0$.

*The equation of motion with this field* (`two_time_field.py`). A realisation of $\eta$ is not invariant under a shift of time. So (E) has to be used in its two-time form, for the overlap $\varphi(x;t,t')$ of the configurations at the times $t'$ and $t$, with $g(x,t)=\varphi(x;t,0)$:
$$\begin{aligned}\sigma+s(x)+\frac1{t-t'}\int_{t'}^t\eta(x,u)\,du&=(-\Gamma\nabla^2+\mu_1)\,\varphi+J[\varphi]+\mu_3\varphi^3,\\J[\varphi](t,t')&=\varphi(t,t)\,\varphi(t,t')-\int_{t'}^tdu\,\frac{\partial\varphi(t,u)}{\partial u}\,\varphi(u,t')-\varphi(t,t')^2.\end{aligned} \tag{2.20''}$$
For $\varphi=g(t-t')$ this is (E). It would be wrong to put $s+\bar\eta(x,t)$ into (E) with its kernel of one time. There $g$ follows a change of the field only after the memory time $\Delta\ln t\approx2\zeta(2)y$, and (2.21) comes out with the wrong sign (found in the review of this part, `reviews/review_final_a.md`).

For slow motion the solution is simple [D, leading order in $1/\ell_0$]. Let $G(h,\ell)$ be the solution of (E) with a constant additional field $h(x)$ and $\bar\eta_{t't}$ the average of $\eta$ from $t'$ to $t$, and try $\varphi(t,t')=G(\bar\eta_{t't},\ln(t-t'))$. Write
$$J[\varphi](t,0)=-\int_0^tdu\,\partial_u\big[\varphi(t,u)-\varphi(t,0)\big]\,\big[\varphi(u,0)-\varphi(t,0)\big]$$
and expand both brackets to first order. With $H(u)=\bar\eta_{ut}-\bar\eta_{0t}$ one has $\bar\eta_{0u}-\bar\eta_{0t}=-(t-u)H(u)/u$. The terms linear in $H$ form a total derivative and cancel, and
$$J[\varphi](t,0)=-\zeta(2)\,(\partial_\ell G)^2+\tfrac12\,(\partial_hG)^2\int_0^t\frac{t\,H(u)^2}{u^2}\,du. \tag{2.21a}$$
The first term is $J$ for a frozen field; the second is smaller by a factor $1/y$. So **to leading order $g(x,t)$ is the solution of (E) for a frozen field equal to the present value $s(x)+\bar\eta(x,t)$.** I solved (2.20″) directly for one region with a field that is switched on at a late time $t_s$. For $t\ge2t_s$ the response agrees with this rule within 7 %; (E) with its kernel of one time gives only 28–81 % of it.

*Average effect on the memory term.* From (2.20), $\langle H(u)^2\rangle=-4\mathcal T|\partial_\ell g|\,a^2\big[\frac{\ln a}{1-a}+\frac{\ln(1-a)}a\big]$ with $a=u/t$, and the average of the last term of (2.21a) is
$$\langle J[\delta\varphi]\rangle=4\,\zeta(2)\,\mathcal T\int_q\chi_q^2\;|\partial_\ell g|. \tag{2.21}$$
Here $\partial_hG$ is not the static $\chi_q$. The mass in $\chi_q^{-1}$ contains $3\mu_3g^2$, which changes on the scale $\ell_0$, and this is also the scale of the memory of the ladder, $\Delta\ln t\approx2\zeta(2)y$. The derivative of (E) with respect to $h$ gives the dynamic response $\rho_q(\ell)=\partial_hG$,
$$2\zeta(2)\,|\partial_\ell g|\,\partial_\ell\rho_q+\chi_q^{-1}\rho_q=1, \tag{2.21'}$$
which is $v\,u_q$ of (10.1) in scaled units, and $\chi_q^2$ in (2.21) and (2.17) has to be replaced by $\rho_q^2$. In L1, $\rho_q/\chi_q=\frac37$ at $q=0$, and in $d=3$ $\int_q\rho_q^2=0.76\int_q\chi_q^2$ (`dyn_loops_mass.py ratio`). So (2.17) is about 1.3 times too large there. The power of $g_0$ is not changed. If $g$ varies in space, $\int_q\chi_q^2\,|\partial_\ell g|$ is replaced by $\sum_{x'}\chi_{xx'}^2\,|\partial_\ell g_{x'}|$ (App. A.6). Apps. B.4 and A.7 derive (2.21) and (2.21′) independently of (2.20″), from the exact spectrum for any number of time steps, and test them.

*(e) Further loops in fast motion* [D, for a fixed number of time steps; App. B.6]. Let the $L$-loop contribution to the right-hand side of (E) be $-\mathcal T^L\chi^{3L-2}F_L$. For $y\to\infty$ at fixed $\mathcal T\chi^3$
$$F_1=-C\,y+O(1),\qquad F_L=O(1)\quad(L\ge2). \tag{2.22}$$
Relative to $J\propto y^2$ one loop falls as $1/y\sim(\mu_3g_0)^{1/2}$ and all others as $1/y^2\sim\mu_3g_0$. This holds where all regions within the range of the response $\chi$ move fast. The directly calculated two and three loops agree with this for up to twelve steps (App. A.5). For many time steps I have numbers only: $F_2$ tends to a finite limit, about 22; $F_3$ stays between $-9.9$ and $-11.2$ from 4 to twelve steps, but whether it has a limit is open. Loops with vertices $\mu_3$ vanish with $g_0$ as well [argument, App. B.7].

*A region at rest next to a moving one* [D for two time steps, N for up to eight; `dyn_loops_rest.py`]. Here (2.22) fails: the walk of the neighbour pulls the region to and fro. With the one-loop term $R_x\propto\mathcal T\sum_{x'}\chi_{xx'}^2|\partial_\ell g_{x'}|$ in the equation at $x$, the two-loop term there is $\frac12R_x^2/(|\partial_\ell g_x|+\frac12\chi^{-1}_{xx})^2$ for two time steps (App. B.6), and up to 3.4 times larger for eight. At rest it is of the order $y^2$ of the memory term of the moving neighbour, so it does not become small for $g_0\to0$. But (E) does not leave such a region at rest. The force of the neighbours gives $\zeta(2)\,\partial_\ell(\partial_\ell g_x)^2=-\sum_{x'}\chi^{-1}_{xx'}|\partial_\ell g_{x'}|$, so that $|\partial_\ell g_x|$ grows as $(\Delta\ln t)^{1/2}$ and is large already after $\Delta\ln t\approx1$. From then on the two-loop term is less than $10^{-2}(\mathcal T\chi^3)^2$ of the memory term of the region itself, and this ratio decreases further. (Exception and argument were found in the review of this part, `reviews/review_final_a.md`; the numbers are from my own code.)

*What is neglected* [H4]. The loops without frozen insertion act through the walk (2.20′) of the field. On average it changes, to leading order, only the memory term, by a relative amount of order $[\mathcal T/(\mu_3\Delta\sigma^2)](\mu_3g_0)^{1/2}$ in $d=3$ at one loop and $[\mathcal T/(\mu_3\Delta\sigma^2)]^2(\mu_3g_0)^{1/2}$ or less at two loops; for the square well this is 1–2 % and about 0.1 %. When $g$ comes to rest the loops return to their static values.
For $\mu_1\ge0$ the static solution is unique. The final plateau then changes only by the static effect of relative order $g_0$. For $\mu_1<0$ the state in which a region comes to rest depends on its history, and the walk can change it. As long as the changes of the field are small compared with the distance from the next local instability, the region follows the solution for the present field. While it waits on a plateau, $g$ rests and the field rests with it. So the waiting time is that of (E) with a frozen field of variance $\Delta\sigma^2+4\mathcal Tg$ [argument].
While a region passes an instability the order in which the field changes matters: a region that has reached its lower state does not return when the field rises again, one that is still on its way does (`two_time_field.py`, one region). If it stops at the first state of rest on its way, the walk competes with a parabola, and the threshold in $\sigma$ of a single region without neighbours moves by about $-0.7\,(4\tau)^{2/3}\sigma_G$, i.e. $0.09\,\sigma_G$ for the square well (`reviews/review_soft_modes.md`). For coupled regions I have simulated this rule; there the walk moves the branch by about $-0.2\,\tau\,\sigma_G$ only, $-0.002$ to $-0.003\,\sigma_G$ for the square well (Sec. 13).

The gaps are:
* for $y\gg1$ the limit of many time steps: for one and two loops it is supported by numbers only, three loops I know up to twelve steps, more loops not at all;
* around $y\approx1$, a region that $g$ passes in the last $\Delta\ln t=O(1)$ before it comes to rest, three loops are calculated for up to six steps at $y=1$ and eight at $y=2$ ($F_3$ between $-7$ and $-17$), more loops not at all. (In units of $\sigma_G$, $L$ loops add $[\mathcal T/(\mu_3\Delta\sigma^2)]^L\,\mu_3g_0\,F_L$ to (E) up to a numerical factor. So as long as $F_L$ is bounded, as for uniform $g$ and all $y$ in the tables, they are small at every speed. Only the ratio to $J$ is not small there, because $J$ itself vanishes.);
* two and more loops for a $g$ that varies in space or a $\chi$ that depends on time: counted for fast motion, but calculated only for two loops, two coupled sites and up to eight time steps. Near the shifted singularity regions typically start to move next to others; there (e) covers two loops for few time steps, not more;
* loops with vertices $\mu_3$ in a moving background: counted; calculated only at one and two loops for two and three time steps (`reviews/review_final_a.md`);
* for $\mu_1<0$: the solution of (2.20″) for coupled regions while they pass an instability, and whether the walk affects the exponents (Sec. 13).

*Close to a local instability* ($\mu_1<0$) with lowest eigenvalue $\varepsilon$ the one-loop reduction of $J$ grows as $[\mathcal T/(\mu_3\Delta\sigma^2)](\mu_3g_0)^{1/2}\varepsilon^{-3}$ and the two-loop term, which has the opposite sign, as $[\mathcal T/(\mu_3\Delta\sigma^2)]^2(\mu_3g_0)^{1/2}\varepsilon^{-6}$. The expansion therefore fails for $\varepsilon\lesssim\{[\mathcal T/(\mu_3\Delta\sigma^2)](\mu_3g_0)^{1/4}\}^{1/3}$. This also vanishes with $g_0$. (These powers are for the static $\chi$. While a region approaches the instability, its response (2.21′) stays behind $\chi$, so they are upper estimates.) There the loops change the duration of single delays by an amount that I have not calculated. For their role near the shifted singularity see Sec. 13.

## 3. Hard modes in a slowly varying structure

### 3.1 Closure [H1]
For $k_{1,2}=k\pm Q/2$ the plateau matrix $F(k_1,k_2)$ obeys the inhomogeneous MCT equation
$$(S-F)^{-1}=S^{-1}+M[F],\quad M(k_1,k_2)=\frac n{2k_1k_2}\int_{p,p'}v_{k_1}(p,k_1-p)F(p,p')F(k_1-p,k_2-p')v_{k_2}(p',k_2-p'),\quad v_k(p,p')=\hat k\cdot(p\,c_p+p'c_{p'}). \tag{3.1}$$
A slow density field enters through the local $S$, $c$ and $n$ in (3.1). To first order it is a source, and its projection on the critical mode is $\sigma'\rho_Q+O(Q^2)$.
Homogeneous part: $f_k/(1-f_k)=\mathcal F_k[f]$, $\mathcal F_k[f]=\frac12\int_pV_{k;p,l}f_pf_l$. In time, with $\mathcal S[h](z)=-iz\int_0^\infty e^{izt}h(t)dt$ [C: GS],
$\mathcal S[\phi_k]/(1-\mathcal S[\phi_k])=\mathcal S[\mathcal F_k[\phi]]$. In (E) this is applied at every $x$ to a function of $t$ only. That is allowed because the frozen source does not break time-translation invariance and because $e=0$ (Sec. 2.1).

### 3.2 Gradient coefficient [D]
Linearise (3.1): $\delta F_Q(k)=\int_pM_Q(k,p)\,\delta F_Q(p)$. At fixed $l=k-p$ the kernel factorises,
$$M_Q(k,p)=nF_c(l)\,G(k+\tfrac Q2;l)\,G(k-\tfrac Q2;l),\qquad G(K;l)=\frac{S_K(1-f_K)}{K^2}\,[K\cdot(K-l)\,c_{|K-l|}+K\cdot l\,c_l]. \tag{3.2}$$
It is even in $Q$, and $\nabla_Q^2[G(k+\frac Q2)G(k-\frac Q2)]_{Q=0}=\frac12(G\nabla^2G-|\nabla G|^2)$. The eigenvalue is $E(Q)=1-\Gamma Q^2$. First-order perturbation theory with the right vector $\delta F(p)=S_p(1-f_p)a_p$ and the left vector
$a^*_k/[S_k(1-f_k)]$ gives the expression for $\Gamma$ in Sec. 1; the change of the eigenvectors contributes only at order $Q^4$.
Check [N] (`check_couplings.py gamma`): hard spheres, 0.0972 from the formula; 0.0972 ($Q=0.05$) and 0.0971 ($Q=0.1$) with explicit three-dimensional vectors. A fresh-context reviewer obtained 0.0971 ($Q=0.1$) and 0.0968 ($Q=0.2$) with independent code (`reviews/review_M2_2.md`). Two published hard-sphere values are 6–7 % below the value of this formula in their normalisation (0.0761), and the difference is unexplained (*Literature*, next).
*Literature.* Published values for the same system are 0.0708 (arXiv:1305.4136) and 0.072 (cond-mat/0605733). The first refers to the normalisation $1/(1+\epsilon^{-1/2}\Gamma q^2)$, in which mine is 0.0761. The second paper writes $\delta\lambda=-\Gamma q^2$, which is my definition (0.0972), but in the same sentence $1/(\sqrt{|\epsilon|}+\Gamma q^2)$, which is that of
the first. In the second reading both published values lie 6–7 % below mine. I cannot explain this difference.

## 4. Reduction at λ → 1 [C: GS for uniform $g$; D: gradient, noise, order of the terms]

Definitions at the singularity: $A^{(1)}$ as in 2.1; $A^{(2)}_k[u,v]=(1-f_k)\frac12\int_pV_{k;p,l}(1-f_p)u_p(1-f_l)v_l$ (symmetrised); $A^{(1)}a=a$, $a^*A^{(1)}=a^*$, $\sum a^*a=\sum a^*a^2=1$, $\lambda=\sum a^*A^{(2)}[a,a]$;
$X=R\{A^{(2)}[a,a]-a^2\}$, where $R$ inverts $1-A^{(1)}$ on the complement of $a$ ($\sum a^*X=0$). These are the definitions of GS.

Let $g\sim\delta\ll1$. All terms balance for $\nabla^2\sim\delta^2$, $d/d\ell\sim\delta^{1/2}$, $\sigma\sim s\sim\delta^3$. With $\phi=f+(1-f)y$ the MCT equation reads, for each $k$,
$$\frac{\mathcal S[y]}{1-\mathcal S[y]}=\sigma_k+s_k+(A^{(1)}+\delta A^{(1)})\,\mathcal S[y]+\mathcal S\big[A^{(2)}[y,y]\big],\qquad \sigma_k=(1-f_k)(\mathcal F_k[V;f]-\mathcal F_k[V^c;f]), \tag{4.1}$$
where $s_k$ is the source of Sec. 2.2 before projection. Expand $y=ag+y_2+y_3+\dots$
* **Kernel.** On powers $e^{\alpha\ell},e^{\beta\ell}$ the operator $J$ has the symbol
  $\frac{\Gamma(1+\alpha)\Gamma(1+\beta)}{\Gamma(1+\alpha+\beta)}-1=-\zeta(2)\alpha\beta+\zeta(3)\alpha\beta(\alpha+\beta)+\dots$ ($\Gamma$: gamma function), so
  $$J[g]=-\zeta(2)(\partial_\ell g)^2+2\zeta(3)\,\partial_\ell g\,\partial_\ell^2g+\dots=O(\delta^3),\qquad J[-B\ln t]=-\zeta(2)B^2\ \text{exactly}. \tag{4.2}$$
* **Order δ:** $(1-A^{(1)})a=0$.
* **Order δ²:** $(1-A^{(1)})y_2=(A^{(2)}[a,a]-a^2)g^2$, since $\mathcal S[g^2]-\mathcal S[g]^2=-\mathcal S[J]$ is of order $\delta^3$. Solvable because $\lambda=1$; $y_2=Xg^2$.
* **Order δ³**, projected with $a^*$. Left side of (4.1): $\sum a^*(a^3+2aX)g^3$; kernel: $2\sum a^*A^{(2)}[a,X]g^3$; the two quadratic terms leave $J[g]$; the background leaves
  $\sigma+s(x)$, $s=\sum a^*_ks_k$; the operator $1-A^{(1)}$ at $Q\neq0$ leaves $-\Gamma\nabla^2g$. The sum is (E) with
  $$\mu_3=\sum_ka^*_k\{a^3+2aX-2A^{(2)}[a,X]\}_k . \tag{4.3}$$
  This is GS's $\mu_3$ (their equation `eq:mu3` with $A^{(3)}=0$, because the MCT kernel is quadratic).
* **Linear term.** If the control parameters move so that $\sigma$ stays $O(\delta^3)$ while $\sigma_k=O(\delta^2)$, then $y_2$ contains $Y=R\{\sigma_k-\sigma a_k\}$ and order $\delta^3$ contains
  $\mu_1g$ with $\mu_1$ as given in Sec. 1. It is minus the second separation parameter $\epsilon_2$ of GS (`eq:epsilon2_A`) without their term $2\epsilon_1\sum a^*aX$, which is of higher order here. For a generic change of parameters $\mu_1=O(\delta^3)$ and the term is negligible.

**Diagram content of $\mu_3$.** At A₂ the critical ladders are joined by three-leg vertices: two bubbles in series (coefficient 1) and two insertions on the parallel lines of one bubble
($-\lambda$). At A₃ their sum vanishes and three classes with four ladder legs take over: (1) three bubbles in series, $a^3$; (2) two bubbles in series, one
carrying a critical ladder and the other a *non-critical* ladder in which two critical ones have merged, $2aX$; (3) one bubble with these two on its parallel lines, $-2A^{(2)}[a,X]$. A
"cubic term of the memory kernel" does not occur, because the MCT kernel is quadratic. Classes (2) and (3) cannot be dropped: see the numbers in Sec. 6.

**Checks [N].** (1) `check_couplings.py reduced`: solving the discretised static MCT equations at fixed $\sum a^*y=g$ gives the reduced equation without using (4.3). Its cubic coefficient is 0.10849, (4.3) gives 0.10849;
$d\mu_1/d\ln n=-2.8713$ and $d\mu_1/d\ln u=-0.7954$ agree in all printed digits.

(2) `test_critical.py`: a lattice of coupled schematic MCT equations with the full memory integral (`fpoly_lattice.py`). Its kernel is a polynomial of degree 5, chosen such that $\mu_4=0$ and the noise is strictly additive. The same noise samples are used in the full model and in the limiting equation (U) of Sec. 5.
There is no fit parameter; the time axis is fixed by the noise-free run at the singularity. At the mean-field A₃ point ($\sigma=\mu_1=0$, $12^3$ sites), $\langle g\rangle/g_0$:

| $\ln t/\ell_0$ | 1.5 | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|
| sample 0, $g_0=0.2$ | 1.779 | 0.999 | 0.416 | 0.177 | 0.068 | 0.049 | 0.049 |
| sample 0, $g_0=0.05$ | 1.778 | 0.999 | 0.424 | 0.189 | 0.074 | 0.048 | 0.048 |
| sample 0, (U) | 1.796 | 1.012 | 0.436 | 0.202 | 0.081 | 0.048 | 0.048 |
| sample 1, $g_0=0.2$ | 1.779 | 0.998 | 0.411 | 0.162 | 0.039 | 0.010 | 0.010 |
| sample 1, $g_0=0.05$ | 1.778 | 0.999 | 0.421 | 0.176 | 0.047 | 0.009 | 0.009 |
| sample 1, (U) | 1.796 | 1.011 | 0.433 | 0.190 | 0.056 | 0.009 | 0.009 |

Near the shifted singularity of Part (b) ($\mu_1=-0.65\,\mu_3g_0^2$, $16^3$ sites) the correlator stays at a plateau and later drops by $1.4\,g_0$. Time $\ln t/\ell_0$ at which $\langle g\rangle=0$:

| $\sigma/\sigma_G$, sample | $g_0=0.1$ | 0.05 | 0.025 | 0.0125 | 0.00625 | extrapolated to $g_0=0$ | (U) |
|---|---|---|---|---|---|---|---|
| −0.05, 1 | 13.91 | 13.42 | 13.38 | – | – | – | 13.63 |
| −0.05, 2 | 22.73 | 21.20 | 20.97 | – | – | – | 21.22 |
| −0.07, 0 | 12.65 | 12.23 | 12.20 | 12.25 | 12.30 | 12.47 | 12.45 |
| −0.07, 1 | 9.10 | 9.08 | 9.13 | 9.18 | 9.23 | 9.35 | 9.35 |
| −0.07, 2 | 11.48 | 11.38 | 11.42 | 11.48 | 11.54 | 11.70 | 11.68 |
| −0.07, 3 | 14.50 | 13.97 | 13.92 | 13.97 | 14.02 | 14.20 | 14.18 |

The other six runs with $\sigma/\sigma_G\ge-0.05$ never drop, in the full model and in (U). The extrapolation uses the full model alone: a parabola in $1/\ell_0\sim(\mu_3g_0)^{1/2}$, the expected order of the leading correction, through the last three values of $g_0$ (`extrapolate_g0.py`). For six levels of $\langle g\rangle/g_0$ between $1$ and $-0.7$ and all four samples
at $\sigma=-0.07\,\sigma_G$ it agrees with (U) within 0.027 (rms 0.016). The reduction is therefore verified in time and amplitude, also at late times and close to the singularity. In a model with $\mu_4/\mu_3=3$ and with noise that also changes $\mu_1$ (`test_reduction.py`, F₁₃ kernel) the terms of relative order $g_0$ of Sec. 5 are visible: at $\sigma=-0.3\,\sigma_G$ the final $\langle g\rangle/g_0$ is $0.079,-0.508,-0.590,-0.615$ for $g_0=0.4,0.2,0.1,0.05$,
limit $-0.634$; at $\sigma=0$ it is $0.468,0.391,0.273,0.145$, limit $-0.092$. Gradient and noise are put into these lattice models by hand; they test neither $\Gamma$ nor $\Delta\sigma^2$.

## 5. Dimension counting, $d_c=6$, Ginzburg criterion

**Scaling form [D].** With $x=\xi_0x'$, $g=g_0g'$, $\ell=\ell_0\ell'$ and
$$g_0^{6-d}=\Delta\sigma^2\mu_3^{(d-4)/2}\Gamma^{-d/2},\quad \xi_0^2=\frac{\Gamma}{\mu_3g_0^2},\quad \ell_0^2=\frac{\zeta(2)}{\mu_3g_0},\quad \sigma_G=\mu_3g_0^3, \tag{5.1}$$
(E) becomes, up to terms that vanish with $g_0$ (primes dropped, $h=\sigma/\sigma_G$, $r=\mu_1/(\mu_3g_0^2)$),
$$(\partial_\ell g)^2=\max\{0,\,R\},\quad R=-\nabla^2g+rg+g^3-h-s(x),\quad \partial_\ell g\le0,\quad\langle s(x)s(y)\rangle=\delta(x-y). \tag{U}$$
*Sign and start.* The correlator decreases, so $\partial_\ell g\le0$. Early on $g$ is large, uniform, and solves $(\partial_\ell g)^2=g^3$: $g=4/(\ell+\ell_c)^2$ with $\ell_c=O(1)/\ell_0\to0$. (U) starts from $g\to4/\ell^2$ for $\ell\to0$.
*Stop.* On a lattice of spacing $a$, when $R_i=0$ at site $i$ then $\partial_\ell g_i=0$ and $dR_i/d\ell=-\sum_{j}\partial_\ell g_j/a^2\ge0$ (sum over neighbours). So $R$ never becomes negative; the maximum only expresses that the site rests until a neighbour moves. Near a
static value $G$ the solution is $g-G\propto(\ell_*-\ell)^2$; the last step, where (4.2) cannot be truncated, takes a time $\ln t=O(1)\ll\ell_0$.

**$d_c$ [D].** Around a uniform $g$, $\delta g_q=s_q/(\Gamma q^2+3\mu_3g^2)$. The one-loop term is row 3 of the table in 2.3,
$$3\mu_3g\,\Delta\sigma^2\int_q\frac1{(\Gamma q^2+3\mu_3g^2)^2}\;\overset{\text{singular part}}\sim\;3\mu_3g\,\Delta\sigma^2\,\Gamma^{-d/2}(\mu_3g^2)^{(d-4)/2},$$
relative to $\mu_3g^3$ it is $(g_0/|g|)^{6-d}$. By the scaling form a tree with $L$ insertions contributes $(g_0/|g|)^{(6-d)L}$ relative to mean field. For $d<6$ all orders become equally important at $|g|\sim g_0$, i.e. $|\sigma|\sim\sigma_G$; for $d>6$ none does. All other loops are smaller by a power of $g_0$ in the static equation.
In the dynamics they weaken the memory term. At one loop the relative change is of order $(\mu_3g_0)^{(6-d)/4}$ for $4<d<6$, (2.17), so that these loops too become relevant only below $d=6$. At two loops (uniform $g$) it is of order $(\mu_3g_0)^{(6-d)/2}$ for $4<d<6$ and $\mu_3g_0$ for $d<4$, because $F_2$ stays finite for $y\to\infty$ (Appendix A.5). At the values of $\ell_0$ that I can reach, $F_2$ still grows $\propto\chi$, which would give the power $\frac12$ for $d<5$. In no case is it larger than at one loop. Hence $d_c=6$.
*Comparison with LJS's counting.* In (E) the terms with $L$ insertions scale as $|\sigma|^{1-L(6-d)/3}$, against $|\sigma|$ in mean field. The same counting at A₂ gives $|\sigma|^{1-L(8-d)/4}$. LJS write $A^{(2n)}\sim|\epsilon|^{n(d-4)/4}$ at A₂ for their class $A^{(2n)}$; this agrees with the counting here for $n=1$, and for $n\ge2$ the counting here also contains ladders that merge. Both give $d_c=8$ at A₂.
The factor $g$ that remains after the cancellation of rows 1 and 2 is what gives $d_c=6$, the value that LJS give for A₃ from a Ginzburg-type argument; without this cancellation the counting would give 7. For $4\le d<6$ the large-$q$ part of the integral shifts $\mu_1$ and $\sigma$.

**Ginzburg criterion recovered.** $\langle\delta g^2\rangle/g^2\sim(\sigma_G/|\sigma|)^{(6-d)/3}$ with $\xi\sim|\sigma|^{-1/3}$: the exponents of the four-point estimate of arXiv:1401.3253.
At the critical point of mean field $g=4\zeta(2)/(\mu_3\ell^2)$, so $\xi\sim\ln^2t$, as they find.

**What is dropped, and its size at $|g|\sim g_0$** relative to the terms kept (last column: the square-well A₃ of Sec. 6 in $d=3$):

| term | order | value |
|---|---|---|
| $2\zeta(3)g'g''$ and higher orders of $J$ (effect on the results: Sec. 14) | $2\zeta(3)/(\zeta(2)\ell_0)\sim(\mu_3g_0)^{1/2}$ | 0.4 |
| $\mu_4g^4$ | $(\mu_4/\mu_3)\,g_0$ | 2.3 |
| random mass $(d\mu_1/dn)\rho\,g$; random $\mu_2$, $(d\mu_2/dn)\rho\,g^2$ | $\lvert d\mu_1/d\sigma\rvert\,g_0$; $\lvert d\mu_2/d\sigma\rvert\,g_0^2$ | 3.6; 5.0 |
| non-critical combination $e$ (row 7) | $g_0$ | not computed |
| $g\nabla^2g$, $(\nabla g)^2$ | $g_0$ | not computed |
| $\nabla^4g$, $q$-dependence of the noise; third cumulant of $\rho$ | $\xi_0^{-2}$; $\xi_0^{-d/2}$ | 1.9; 1.6 |
| one loop without insertion, rows 5 and 6′ | $\tau=g_0\,\mathcal T/\Delta\sigma^2$; close to local instabilities ($\mu_1<0$) up to $\tau^{1/2}$ (Sec. 2.5) | 0.012; 0.11 |
| loops without insertion in the dynamics, one loop: relative change of $J$ (Sec. 2.5) | $[\mathcal T/(\mu_3\Delta\sigma^2)](\mu_3g_0)^{1/2}$ | 0.01–0.02 |
| the same, two loops, uniform $g$ (Sec. 2.5) | $[\mathcal T/(\mu_3\Delta\sigma^2)]^2(\mu_3g_0)^{1/2}$ or less | 0.0005–0.002 |
| random walk of the field: its variance while $g$ decays by $g_0$, (2.20′) | $4\tau$ | 0.05 |
| one loop without insertion, row 6 | $\mu_3g_0^2\,\mathcal T/\Delta\sigma^2$ | 0.0016 |

*Control parameter (formal).* If $\Gamma^{1/2}$ (the range of a single ladder rung, in particle diameters) is large at fixed $\mu_3,\Delta\sigma^2,\mathcal T$, then $g_0^{6-d}\sim\Gamma^{-d/2}\to0$ and all entries of the table vanish (the loops in the dynamics as far as they are calculated). In this limit (E) is the leading order within [H1], [H2] and [H4], **after** $\sigma$ and $\mu_1$ (for $d\ge5$ also $\mu_2$) have been measured from the shifted position of the singularity. I know of no liquid parameter that realises this limit. The shift itself does not vanish in units of $\sigma_G$, because the averages of the dropped terms are dominated by large $q$: with a cutoff $\Lambda$ the random mass shifts $\sigma$ in $d=3$ by
$c\,(\Lambda/2\pi^2)(\Gamma/\mu_3)^{1/2}\sigma_G$, $c=(d\mu_1/dn)/(d\sigma/dn)$, which for the square well is $-0.13\,\sigma_G$ at $\Lambda=1$ and $-0.44\,\sigma_G$ at $\Lambda=\Gamma^{-1/2}$. These shifts are not computed here.

*Close to the shifted singularity* the dropped terms, except the loops without insertion in the dynamics (Sec. 13), carry extra powers of $g$ or $q$ and are irrelevant near $d=6$. In $d=3$ the order parameter of the random-field problem hardly decreases with scale ($\beta/\nu\approx0.03$, Part (b)), so this argument is weak there. That exponents in $d=3$
are not changed by these terms is an assumption of universality, not a result.

## 6. Numbers (`run_hs.py`, `find_a3.py`, `a3_scales.py`, `noise_strength.py`)

| | hard spheres, PY, A₂ | square well, width 0.03, MSA, A₃ |
|---|---|---|
| singularity | $\varphi=0.515867$ | $\varphi=0.544841$, $u_0/k_BT=5.52043$ |
| $\lambda$ | 0.7361 | 1.000000 |
| $\mu_3$: classes (1) + (2) + (3) | – | $1.2831-0.9695-0.2051=0.1085$ (published: 0.109, cond-mat/0307562) |
| $\zeta=\sum a^*(aX+a^3/2)$ | – | 0.1568 (published 0.157) |
| $\Gamma$ | 0.0972 | 0.0860 |
| $d\sigma/d\ln n$, $d\sigma/d\ln u$ | 1.544, – | 0.9993, 0.1738 |
| $d\mu_1/d\ln n$, $d\mu_1/d\ln u$ | – | −2.871, −0.795 |
| $S_0$, $F_c(0)=S_0f_0$ | 0.01331, 0.00576 | 0.01569, 0.01391 |
| $\Delta\sigma^2$: density part $\sigma'^2nS_0$ | 0.0322 | 0.0151 |
| $\Delta\sigma^2$: hard modes (2.4) (with fixed structure factor of each region) | 0.094 (0.022) | 0.0007 (0.0001) |
| **$\Delta\sigma^2$, sum (2.6)** | **0.126** | **0.0158** |
| right-hand side of the bound (2.7), with $f_0$ from MCT | 0.074 | 0.0170 |
| for comparison: density part if $c_k$ is not varied with $n$ ($\sigma'^2nF_c(0)$) | 0.0020 | 0.0009 |
| for comparison: formula of LJS, $\mu^2nF_c(0)$ | 6.9e-7 (with our reading of their formula; we could not reproduce the quoted 0.0045) | 9.2e-9 |
| $\mathcal T$ (2.8) | 0.0189 | 0.00015 |

At A₃ the density part dominates. With our reading of their formula for $\mu^2nF_c(0)$ (their section "Asymptotic Dynamics Beyond Mean-Field") we obtain $6.9\times10^{-7}$ and could not reproduce the quoted 0.0045. In the same way, with our reading of the sum that defines $a^2F(0)$ in arXiv:1305.4136 we obtain $4.3\times10^{-7}$ and could not reproduce the published $1.02\times10^{-6}$; the sum cancels to 5 %.

Crossover scales of the square-well A₃ in $d=3$ from (5.1): $g_0=1.24$, $\sigma_G=0.21$, $\xi_0=0.72$, $\ell_0=3.5$ (1.27, 0.22, 0.70, 3.5 with the bound). **The leading-order theory does not apply quantitatively to this fluid in $d=3$:** at $|g|=g_0$ the expansion variable $a_kg$ reaches 3, and most dropped terms are as large as those kept (table in Sec. 5).
A quantitative range would need $g_0\ll\mu_3/\mu_4=0.54$. The scales are diagnostic: they say that fluctuations are not confined to a narrow region around this A₃ point.

## 7. Level of control of part (a)

*Resummed:* all trees of critical ladders with frozen insertions $\Delta\sigma^2$ (Sec. 2.3, rows 1–3 and their iterations), i.e. the double poles of highest order at every number of loops, by re-expansion of the closure [H1] in the frozen source. The soft density enters with the vertex fixed by density conservation, the hard modes with their sampling noise.

*Dropped, and why:*
1. Loops without insertion (rows 4–6′). In the static theory each of them is of relative order $g_0$ or smaller, at every number of loops. Close to local instabilities of the static solution, which exist for $\mu_1<0$, the loop expansion fails and the effect is larger, but still vanishes for $g_0\to0$ (Sec. 2.5, *Near local instabilities*). In the dynamics their leading effect is a slow random walk of the random field, (2.20′). It weakens the memory term by a relative amount that vanishes with $g_0$, (2.17), for the square well 1–2 % at one loop and about 0.1 % at two loops (two loops: uniform $g$). For $\mu_1<0$ it also changes the final states somewhat (Sec. 13). That further loops are smaller is derived for a fixed number of time steps and for regions that all move fast. For a region that begins to move next to others there is an argument, with numbers, at two loops (Sec. 2.5(e)). The limit of many time steps is not proved.
   These loops act like a temperature. In random-field problems temperature is *dangerously* irrelevant: it allows activated jumps between static solutions, which (E) does not contain (Part (b)).
2. The non-critical combination $e$ (row 7).
3. Hard-mode diagrams beyond MCT. They change $f,a,\mu_3,\Gamma,\sigma'$. For A₂ and a uniform $g$, Andreanov, Biroli and Bouchaud (arXiv:0903.4619) show that loop corrections of any order, also non-local in time, produce at second
   order only combinations of $\mathcal S[g^2]$ and $\mathcal S[g]^2$. At A₃ the static sum of the two coefficients vanishes, which leaves a multiple of $J[g]$, and the cubic term is needed only in its static limit; a change of normalisation restores (E).
   They set higher-order singularities aside and leave the case of a $g$ that varies in space to be done, so this extension is my argument, not a theorem.
4. The other terms of the last table in Sec. 5.

*Not derived:* the frozen field as a sum of explicitly enumerated diagrams of arXiv:0705.3645 (Sec. 2.4), non-Gaussian static correlations of hard modes in $\Delta\sigma^2$ (Sec. 2.2), the shift of the singularity (Sec. 5), and the loops without insertion in the dynamics as far as listed under *What is neglected* in Sec. 2.5 [H4]. The first three do not change the form of (E) or $d_c=6$, as long as the insertion is frozen, has a finite strength at $q\to0$ and acts as a shift of $\sigma$, so that rows 1 and 2 of Sec. 2.3 cancel at $\lambda=1$. Under [H1] and [H2] it does.

---
# Part (b). Fate of the logarithmic laws

Mean field, i.e. (U) without $s$ and gradient, has at $\mu_1=\mu_2=0$ two logarithmic laws [C: cond-mat/0205289, cond-mat/0403278]:

* **L1**, approach to the plateau at the singularity: $g=4\zeta(2)/(\mu_3\ln^2t)$, in scaled units $4/\ell^2$.
* **L2**, departure from it for $\sigma<0$: $g=-B\ln(t/t_\sigma)$, $B=\sqrt{|\sigma|/\zeta(2)}=\sqrt{6|\sigma|}/\pi$, for $|g|\ll(|\sigma|/\mu_3)^{1/3}$. Its window in $\ln t$ grows as $|\sigma|^{-1/6}$ when the singularity is approached.

Both are parts of one scaling function, $g=|\sigma|^{1/3}\mathcal G(|\sigma|^{1/6}\ln t)$: L1 is $\mathcal G$ at small argument, L2 is its straight part around the inflection point at $g=0$.

## 8. Answer
**In $d=3$ neither mean-field law, $1/\ln^2t$ or $-B\ln t$, survives close to the singularity; $\ln t$ remains the scaling variable, with effective exponents of random-field hysteresis. For $d=4$ and 5 simulations with noise that is strong on the scale of the lattice constant show the same, with the exponents in the table below. For weak noise this is expected there by universality; what has been seen is the end of L1 in $d=4$. Both laws hold at a distance $|\sigma|\gg\sigma_G$ from the singularity. Close to it only the first stage of the decay follows mean field: within 20 % up to $\ln t\approx3.7\,\ell_0$ at $\mu_1=0$ and up to $2.2\,\ell_0$ at the new position of the singularity.** This is the result of simulations of (U) (Secs. 11–13), of a one-loop expansion (Sec. 10) and of exact statements (Sec. 9).

**What replaces them.** The singularity moves from $\mu_1=0$ to a negative $\mu_1$. Let $\delta\sigma=\sigma-\sigma_c$ be the distance from it at its new value of $\mu_1$. I expect the correlator to be again a function of a power of $\delta\sigma$ times $\ln t$, but with other exponents. This is the scaling hypothesis for the critical point of random-field hysteresis (Sec. 15). It is tested by simulations of (U) for $\sigma\le\sigma_c$: in $d=3$, where $1/\delta$ is too small to be distinguished from 0, and in $d=4$ and 5, where the three exponents were measured separately and differ clearly from those of mean field. For $\sigma>\sigma_c$ the final states fulfil it with the same $1/\delta$, and the relaxation, studied in $d=4$ and 5, with the same $\varphi$ if $\sigma_c$ is lower than the extrapolated value by nearly twice ($d=4$) or about once ($d=5$) its error (Sec. 13):
$$\langle g\rangle-g_c=|\delta\sigma|^{1/\delta}\,\mathcal G_\pm\big(|\delta\sigma|^{\varphi}\ln t\big),\qquad \theta:=\frac1{\delta\varphi}. \tag{8.1}$$
* *In place of L1*, for $|\delta\sigma|^\varphi\ln t\ll1$: $\langle g\rangle-g_c\propto(\ln t)^{-\theta}$.
* *In place of L2*, for $\delta\sigma<0$ around the inflection point: a nearly straight part in $\ln t$ with slope $\propto|\delta\sigma|^{1/\delta+\varphi}$, height $\propto|\delta\sigma|^{1/\delta}$, width $\propto|\delta\sigma|^{-\varphi}$.

| | $\theta$ | $1/\delta$ | $\varphi$ | basis |
|---|---|---|---|---|
| mean field: L1, L2 | 2 | 1/3 | 1/6 | |
| $d=3$ | 0.015(12) | 0.02(2) | 1.33(23) | published exponents of random-field hysteresis. Simulation of (U): compatible with this $\theta$, $1/\delta=0.015(15)$ from the final states, $\varphi=1.2$–$1.45$, depending on the time scale (Sec. 12) |
| $d=4$ | 0.10(3) | 0.10(3) | 1.04(16) | published exponents. Simulation of (U) with strong noise ($a\gg\xi_0$): 0.11(2), 0.10(2), 0.95(7) (effective exponents, $L\le32$; errors without finite-size effects). With $a=2\xi_0$ L1 ends at $\ell\approx3$–5, and the final decay is not yet asymptotic (Sec. 13) |
| $d=5$ | 0.20(5) | 0.16(5) | 0.81(14) | published exponents. Simulation of (U) with strong noise ($a\gg\xi_0$): 0.20(3), 0.17(2), 0.90(5) (effective exponents, $L\le16$–32; errors without finite-size effects; Sec. 13) |
| $d$ near and above 6, late times | $\frac12-\frac\epsilon4$ | $\frac13-\frac\epsilon9$ | $\frac23+\frac\epsilon9$ | argument of Secs. 9(vii) and 13; $\epsilon=6-d$ below 6, $\epsilon=0$ above. The values for $\epsilon=0$ are seen in a simulation with mean-field statics and a response of finite range (Test 2 of Sec. 9(vii)) |

In $d=3$ the exponents $\theta$ and $1/\delta$ are so small that nothing of L1 and L2 is left except the variable $\ln t$ (Fig. 4). At the singularity the correlator stays on a plateau that sinks by only about $0.014\,g_0$ per unit of $\ln\ln t$. Below it, the correlator leaves this plateau in a final decay of fixed height $\approx1.4\,g_0$, at $\ln t_*\propto|\delta\sigma|^{-\varphi}$. The middle of this decay is nearly straight in $\ln t$, but its height does not vanish and its slope is $\propto|\delta\sigma|^{\varphi}$ instead of $|\sigma|^{1/2}$.

In $d=4$ and 5 the behaviour lies between this and mean field (Fig. 6). At the singularity $\langle g\rangle-g_c$ falls as a small power of $\ln t$. Below it a large part of the decay is nearly straight in $\ln t$; its slope is $\propto|\delta\sigma|^{1/\delta+\varphi}$ with $1/\delta+\varphi\approx1.1$, and its height shrinks only slowly.

In detail, for $d=3$, with $\ell=\ln t/\ell_0$ and $\langle g\rangle$ in units of $g_0$, in the limit $g_0\to0$ at fixed $\ell$ (L1 and L2 "hold" where $\langle g\rangle$ or the slope deviates by less than 20 %):

| region | behaviour of $\langle g\rangle$ | time window | basis |
|---|---|---|---|
| $\lvert\sigma\rvert\gg\sigma_G$, $\mu_1=0$ | L1, then L2, with corrections of relative order $(\sigma_G/\lvert\sigma\rvert)^{(6-d)/3}$ | L2: width $1.9\,\mu_3^{-1/3}\lvert\sigma\rvert^{-1/6}$ in $\ln t$, as in mean field, so it is *shorter* at larger distance, below $1.5\,\ell_0$ | one-loop expansion and simulation (Sec. 10) |
| $\mu_1=0$, $\lvert\sigma\rvert\lesssim\sigma_G$: the path through the mean-field A₃ point | L1, then arrest on a plateau that is *linear* in $\sigma$ | L1 until $\ell\approx3.7$, arrest at $\ell\approx6$. Window of L2: at most 1.5 (near $\lvert\sigma\rvert\approx0.3$–$0.5\,\sigma_G$), and it *closes* for $\sigma\to0$ | **proved** for (U) that both laws are cut off (Sec. 9(vi)). Numbers from simulation and from a self-consistent one-loop theory (Sec. 11) |
| the singularity itself, now at $\mu_1=-0.66(3)\,\mu_3g_0^2$, $\sigma=-0.017(4)\,\sigma_G$ | L1, then a plateau with a very slow drift, about $-0.014\ln\ln t$; expected $(\ln t)^{-\theta}$, $\theta=0.015(12)$ | L1 until $\ell\approx2.2$, drift from $\ell\approx4$ on | simulation (Sec. 12): L1 is excluded, the drift is measured for $\ell\le300$; its asymptotic form rests on universality with random-field hysteresis |
| just below it, $\sigma<\sigma_c$ | the same plateau, then the final decay, $\langle g\rangle=\mathcal G(\ln t/\ln t_*)$ | $\ln t_*\propto\lvert\delta\sigma\rvert^{-\varphi}$. Straight part: about half the height, width 0.3–0.5 $\ln t_*$ | as above |

**Why.** The frozen random field has three effects.

1. *The singularity moves* to $\mu_1<0$. At the old position the relaxation ends on a finite plateau.
2. *The static exponents change.* In $d=3$ the plateau hardly varies before it is lost ($1/\delta\approx\beta/\nu\approx0.02$). This alone removes both laws: with a smooth motion $\theta$ would be 0.04 and the height exponent 0.02.
3. *At the new position the correlator relaxes by local jumps.* L1 rests on $\partial_\ell g\propto(\text{force})^{1/2}$. Jumps make the mean velocity roughly proportional to the mean force [argument with numerical tests, Sec. 9(vii)]. In $d=3$ this increases $\varphi$ from 0.5 to about 1, and to 1.33(23) with the published $z$, which includes the growth of the avalanches near the singularity. Near and above $d=6$ it should replace L1 by $(\ln t)^{-1/2}$, for weak noise only after an exponentially large $\ln t$ [argument; the law itself is seen on a random graph, Test 2 of Sec. 9(vii)]. It does not remove L2 there: where the force is constant, the decay is straight in $\ln t$ whatever the relation between velocity and force. Only the slope and the width of the straight part change their exponents. Between $d=3$ and 6 the exponents change gradually from the one case to the other (first table).

**Comparison with LJS.** They write about A₃: "In such a scenario, the characteristic logarithmic decay of correlation functions should persist, much like the von-Schweidler law is preserved by the current calculations" (arXiv:2512.13092, last section), without giving a range. For $|\sigma|\gg\sigma_G$ or $|g|\gg g_0$, where the von Schweidler law lives too, this is right. But L2, and L1 at late times, live at small $|g|$, where gradient and noise dominate.

In a real fluid thermal activation cuts off the last two rows of the second table close to $\sigma_c$ (Sec. 15). What is proved, computed, and conjectured is listed there.

## 9. Exact statements about (U) [D] (`exact_checks.py`)

On a lattice, $\partial_\ell g_i=-\sqrt{R_i}$ where $R_i>0$, and $R_i$ decreases when a neighbour increases. Solutions therefore keep their order. (Where $R_i=0$ the right-hand side is not Lipschitz; there the largest solution is meant. For $r\ge0$ it is the only one: at the site where the difference $g-g'$ of two solutions is largest, $R(g)\ge R(g')$, so the largest difference never grows.)

**(i) Final state.** Let $G$ be any static solution. $g\ge G$ holds at all times: if $g_i=G_i$ is reached first at site $i$, then $R_i(g)\le R_i(G)=0$ and $g_i$ stops. Since $g$ decreases, it converges to a static solution above all others, the *maximal* one.
This is also the state reached when $h$ is lowered quasi-statically from $+\infty$. **The final plateau of the correlator is the descending branch of the hysteresis loop of a zero-temperature random-field problem**, $H=\int\{\frac12(\nabla g)^2+\frac r2g^2+\frac14g^4-(h+s)g\}$. (That the loss of the glass state at A₂ corresponds to the spinodal of such a problem, and A₃ to the end point of the spinodal line, was noted before [C: arXiv:1105.5230, arXiv:1401.3253, arXiv:1507.06422].)

**(ii) No singularity for $\mu_1\ge0$.** For $r\ge0$ $H$ is strictly convex and has one stationary point, and by (vi) its response to $h$ is finite at every $h$. The mean-field A₃ point $r=h=0$ is then not singular in the presence of $s$. A singularity can exist only at $r_c<0$. There it can survive, because $H$ is bounded below, and in $d=3$ it does (Sec. 12). (At A₂ $H$ is cubic
and unbounded, every region decays in the end, and the equation has no singularity left [C: arXiv:1405.6557]. Where $H$ is bounded below, as in the random-field Ising model, the A₂ transition is displaced, not removed [C: arXiv:1507.06422].)

**(iii) Noise strength.** With $g=|h|^{1/3}\hat g$, $x=|h|^{-1/3}\hat x$, $\ell=|h|^{-1/6}\hat\ell$, (U) at $r=0$, $h=\mp|h|$ becomes (U) at $\mp1$ with noise strength $\hat\Delta=|h|^{(d-6)/3}=(\sigma_G/|\sigma|)^{(6-d)/3}$. (In general $r$ becomes $r|h|^{-2/3}$, and a lattice constant $a$ becomes $a|h|^{1/3}$.)

**(iv) Upper bound on the relaxation time.** Let $f$ solve $\partial_\ell f=-R(f)$ (zero-temperature relaxation of $H$) from the same state at $\ell_1$, or from one above it, and let $M$ bound all forces after $\ell_1$. Then $g(\ell_1+\ell)\le f(\ell_1+\ell/\sqrt M)$ at every site, because $\sqrt{\max(0,R)}\ge R/\sqrt M$ and order is kept. (U) and zero-temperature
relaxation have the same final states, and (U) is not slower. For $r\ge0$ the largest force never grows, because at its site $\partial_\ell R_i=\sum_jA_{ij}\,\partial_\ell g_j\le0$ with $A=-\nabla^2+r+3g^2$. So $M$ is the largest force at $\ell_1$. This also holds for $f$, and if the force is negative at some sites.
*Changed local speed.* Let instead $(\partial_\ell g)^2=m(x,\ell)\max\{0,R\}$ with $0<c_1\le m\le c_2$, where $m$ may depend on the history, and let $g_U$ solve (U) from the same state at $\ell_1$. Then, for the same reason, $g_U(\ell_1+\sqrt{c_2}\,(\ell-\ell_1))\le g(\ell)\le g_U(\ell_1+\sqrt{c_1}\,(\ell-\ell_1))$ at every site, and the final states are the same. Such a factor changes none of the exponents in (8.1) (`bounded_factor.py`).

**(v) Moment identity.** $R_i\ge0$ at all times (Sec. 5), so $\langle(\partial_\ell g)^2\rangle=r\langle g\rangle+\langle g^3\rangle-h$. The gradient drops out.

**(vi) At $\mu_1\ge0$ both laws are cut off.** Let $r\ge0$. $\langle g\rangle(\ell)$ and $\langle g\rangle_\infty(h)$ are the averages of the solution and of its final state for periodic boxes whose side goes to infinity.

* **(A) Final state on a lattice, any $d$.** Let the $s_i$ be independent with a common density bounded by $p$ (Gaussian: $p=(a^d/2\pi)^{1/2}$, $a$ lattice constant). There is a finite $K(a,d,p)$ with $|\langle g\rangle_\infty(h)-\langle g\rangle_\infty(h')|\le K|h-h'|$.
* **(B) Final state in the continuum limit, $d\le3$.** For Gaussian white noise the same holds, with a constant $K$ that depends on $d$ only (for $|h|,|h'|\le1$).
* **(C) Approach to it.** Let the noise be Gaussian and let (U) start as $4/\ell^2$ for $\ell\to0$. Then for every $h$
$$0\le\langle g\rangle(\ell)-\langle g\rangle_\infty(h)\le C\exp(-k\,\ell^{4/15}),\qquad\ell\ge1, \tag{C}$$
on a lattice of any dimension, and for $d\le3$ also in the continuum limit. $C,k>0$ depend on $r,h,d$, and for the lattice result on $a$.

*Consequences at $\mu_1=0$.* For symmetric noise $\langle g\rangle_\infty(0)=0$. Hence $|\langle g\rangle_\infty(h)|\le K|h|$, where mean field has $|h|^{1/3}$.
**L1:** (C) decays faster than any power of $\ln t$; mean field has $4/\ell^2$. So L1 is not the asymptotic law at the mean-field A₃ point.
**L2** needs a decay of $\langle g\rangle$ from $+\delta|h|^{1/3}$ to $-\delta|h|^{1/3}$ with fixed $\delta$, at $\ell\propto|h|^{-1/6}$. But $\langle g\rangle$ never falls below $-K|h|$, so for $|h|<(\delta/K)^{3/2}$ the lower half of this window does not exist. The upper half does not exist either: the solution at $h<0$ lies below the one at $h=0$, and by (C) the latter is far below $\delta|h|^{1/3}$ at $\ell\propto|h|^{-1/6}$ when $h\to0$.
None of this needs weak noise or $d<6$. It describes the shift of the singularity, not its nature; for that one has to look at the new position (Secs. 12, 13).

*Proof of (A).*

1. *Comparison.* Let $h'=h-\delta<h$, let $g,g'$ be the final states at $h$ and $h'$, and $w=g-g'\ge0$. Subtracting the static equations gives $-\nabla^2w+Vw=\delta$ with $V=r+g^2+gg'+g'^2$. This $V$ is at least $r+\frac34g^2$ and at least $\frac14w^2$. The second bound, used at the maximum of $w$,
   gives $w\le(4\delta)^{1/3}$ everywhere. If $r\ge1$, then $w\le\delta$ and nothing is left to prove; so let $r<1$.
2. *Sites with small $g$ are rare.* Fix the noise outside a set $S$ of sites. The map from $s_S$ to $g_S$ is one-to-one. Its inverse has the Jacobian matrix $A_{SS}-A_{SS'}A_{S'S'}^{-1}A_{S'S}\le A_{SS}$, where $A=-\nabla^2+r+3g^2$ and $S'$ is the complement of $S$. By Hadamard's inequality its determinant is at most
   $\prod_{i\in S}(2d/a^2+r+3g_i^2)$. Hence, for every $h$ and also in a finite box with any boundary values,
   $$P(|g_i|<c\ \text{for all}\ i\in S)\le\varepsilon^{|S|},\qquad\varepsilon=2cp\,(2d/a^2+r+3c^2).\tag{9.1}$$
   Choose $c$ such that $\varepsilon\le\frac12$ and put $\kappa=\frac34c^2$.
3. *Random walk among traps.* Let $x(t)$ be the walk with generator $\nabla^2$, $\mathrm E$ the average over walks started at $i$, and $\tau_j(t)$ the time spent at site $j$. Step 1 gives $w_i\le\delta\int_0^tdu\,\mathrm E\,e^{-\kappa T(u)}+(4\delta)^{1/3}\,\mathrm E\,e^{-\kappa T(t)}$, where $T$ is the time spent at sites with $|g|\ge c$.
   Write $e^{-\kappa T}=\prod_j[e^{-\kappa\tau_j}+(1-e^{-\kappa\tau_j})1_{|g_j|<c}]$, expand the product, and average over the noise with (9.1):
   $$\langle w\rangle\le\delta\int_0^tdu\,S(u)+(4\delta)^{1/3}S(t),\qquad S(t)=\mathrm E\prod_j\big[\varepsilon+(1-\varepsilon)e^{-\kappa\tau_j(t)}\big].\tag{9.2}$$
   Here the system is made infinite first, at fixed $t$; then $t\to\infty$.
4. *$S(t)\le Ce^{-k't^{1/3}}$.* Let $\omega=2d/a^2$ be the jump rate and $\rho=\varepsilon+(1-\varepsilon)e^{-\kappa/\omega}<1$. A site whose first visit lasts at least $1/\omega$ contributes a factor $\le\rho$. Up to time $t$ the walk makes $n\ge\omega t/2$ steps, except with a probability exponentially small in $t$. If it visits fewer than $m$ distinct sites
   in $n$ steps, its displacement in each block of $qm^2$ steps is below $2m$. For large $q$ this has probability at most $\frac12$ per block, so altogether at most $2^{-\lfloor n/(qm^2)\rfloor}$. The first visits last at least $1/\omega$ independently with probability $1/e$. With $m=n^{1/3}$ the bound follows.
   Let $t\to\infty$ in (9.2): $\langle w\rangle\le K\delta$ with $K=\int_0^\infty S<\infty$. ∎

*Proof of (B).* Step 1 is unchanged; the walk becomes Brownian motion with generator $\nabla^2$. Unit cells $Q_j$ replace the sites.

5. *Cells with small $g$ are rare.* Let $\eta_j=2^{d/2}\prod_i\sin\pi x_i$ in $Q_j$ ($x_i$ measured from a corner), so that $\int\eta_j^2=1$ and $\int|\nabla\eta_j|^2=\pi^2d$. The components $\sigma_j=\int\eta_js$, $j\in S$, are independent standard normal variables; fix all other components of $s$. The map from $\sigma_S$ to $F_j=\int\eta_jg$ has the Jacobian matrix $\int\eta_iA^{-1}\eta_j$, whose inverse is at most the matrix $\int\eta_iA\eta_j$. Where $\int\eta_j^2g^2<c^2$, one has $|F_j|<c$ and $\int\eta_jA\eta_j<\pi^2d+r+3c^2$. As in step 2,
   $$P\Big(\int\eta_j^2g^2<c^2\ \text{for all}\ j\in S\Big)\le\varepsilon_1^{|S|},\qquad\varepsilon_1=\frac{2c}{\sqrt{2\pi}}\,(\pi^2d+r+3c^2).\tag{9.3}$$
6. *No spikes.* Let $Q_j^*$ be the cube of side 3 around $Q_j$, let $-\nabla^2Z=s$ in $Q_j^*$ with $Z=0$ on its boundary, and $z_j=\max|Z|$. For $d\le3$ $Z$ is continuous and $z_j$ is finite. In $Q_j$, $|g|\le3z_j+2|h|^{1/3}+6d$: where $u=g-Z$ exceeds $2z_j$, $g\ge u/2$ and so $-\nabla^2u\le|h|-u^3/8$; the function
   $\Psi=2z_j+2|h|^{1/3}+\sum_i[4/(\frac32+y_i)+4/(\frac32-y_i)]$ ($y$ measured from the centre) satisfies $-\nabla^2\Psi\ge|h|-\Psi^3/8$ and is infinite on the boundary, hence $u\le\Psi$; the same holds for $-g$. The $z_j$ of cells whose cubes $Q^*$ do not overlap are independent.
7. *Good cells.* Call $Q_j$ good if $\int\eta_j^2g^2\ge c^2$ and $z_j\le z_0$. Then $V=\frac34g^2$ is bounded in $Q_j$, by a number that depends on $z_0$ and $d$, and $\int_{Q_j}V\ge\frac34\,2^{-d}c^2$. A walk that is in $Q_j$ at some time is therefore killed by the potential in $Q_j$ within the following unit of time with a probability of at least $\delta_0(c,z_0,d)>0$. (Let $I$ be the integral of $V$ over the time spent in $Q_j$. Its mean is at least $\frac34\,2^{-d}c^2\int_0^1(4\pi u)^{-d/2}e^{-d/4u}du$, and $1-e^{-I}\ge I(1-e^{-V_m})/V_m$, where $V_m$ is the bound on $V$.) The probability that no cell of a set $S$ is good is at most $\varepsilon^{|S|}$ with $\varepsilon=2\max\{\varepsilon_1^{1/2},P(z_j>z_0)^{1/(2\cdot3^d)}\}$, because at least half of the cells violate the same condition, and among cells that violate the second one a fraction $3^{-d}$ have disjoint $Q^*$. Choose $c$ small and $z_0$ large, so that $\varepsilon<1$.
8. *Survival.* Let $T_1=0$, let $j_1$ be the cell in which the walk starts, and let $T_{k+1}$ be the first time after $T_k+1$ at which it is in a cell $j_{k+1}\notin\{j_1,\dots,j_k\}$. Let $F_k$ be the survival factor from the potential in $j_k$ during $[T_k,T_k+1]$, and $b_k=1-\delta_0$ if $j_k$ is good, $b_k=1$ if not. By the strong Markov property $\mathrm E\prod_{k\le N}F_k/b_k\le1$. Since $F_k\le1$, the Cauchy–Schwarz inequality gives
   $\mathrm E\prod F_k\le\mathrm E\prod F_k^{1/2}\le(\mathrm E\prod F_k/b_k)^{1/2}(\mathrm E\prod b_k)^{1/2}$. The path of the walk does not depend on the noise, so $\langle\mathrm E\prod_{k\le N}b_k\rangle\le(1-\delta_0+\delta_0\varepsilon)^N$.
   Fewer than $N$ cells are found up to time $t$ only with probability $\le e^{-N}$, if $t\ge8N^3$: look at the walk at the $n\ge8N$ times $mN^2\le t$. With at most $2N$ exceptions it is then in one of the fewer than $N$ cells that were known at time $(m-1)N^2$. Each of these events has conditional probability at most $N(4\pi N^2)^{-1/2}<\frac12$, and a binomial variable with parameters $n,\frac12$ exceeds $\frac34n$ with probability at most $e^{-n/8}$. With $N=\lfloor(t/8)^{1/3}\rfloor$ the averaged survival probability is again at most $Ce^{-k't^{1/3}}$, now with constants that depend on $d$ only, and $K$ is its integral. ∎

*Proof of (C).* Consider the origin at time $\ell=T$ in a periodic box of side at least $2T$. $C,c,k$ stand for positive constants that do not depend on $T$ or on the size of the box, so (C) holds for every such box and for every limit of the averages as the box grows. (For $\langle g\rangle_\infty$ the limit exists: by step 11 the influence of everything outside $B$ vanishes for $T\to\infty$.) For $d\le3$ and $a\le1$ those in steps 9 and 12, $G$ and $M$ do not depend on $a$ either. The constants in the survival probability $S$ do on the lattice; how the limit $a\to0$ is taken is said at the end. Let $T\ge T_0$, where $T_0$ depends on $d$ only and is chosen such that $T^2\ge d\mathcal N$ and $T-1\ge T/2$ for the $\mathcal N$ used below; for $1\le T<T_0$ (C) follows from step 12 and from the fact that $g$ decreases, with a larger $C$.

9. *A solution from above.* Let $-\nabla^2Z+Z=s$ in the whole system. $Z$ is a Gaussian field of finite variance. For $d\le3$ this holds uniformly in $a$, and $\langle[Z(x)-Z(y)]^2\rangle\le C|x-y|^{1/2}$, so the maximum of $|Z|$ over a unit cell has a Gaussian tail uniformly in $a$ (dyadic chaining).
   For $\mathcal N\ge1$ let $b(x)=2+|h|^{1/3}+\mathcal N(1+x^2/T^2)^{1/2}$, and let $\mathcal A$ be the event that $|Z(x)|\le\mathcal N(1+x^2/T^2)^{1/2}$ everywhere. Then $P(\mathcal A^c)\le CT^de^{-c\mathcal N^2}$. Since $T^2\ge d\mathcal N$, $0\le\nabla^2b\le1$. (In the periodic box $b$ is continued periodically; the edge at the cell boundary has the right sign for the inequality needed here, $-\nabla^2b\ge-1$.) On $\mathcal A$ one has $b+Z\ge2+|h|^{1/3}+|Z|+Z$, and the function $U=4/\ell^2+b+Z$ has the force
$$R(U)=-\nabla^2b-Z+rU+U^3-h\ \ge\ \frac{64}{\ell^6}+\big[(b+Z)^3-Z-1-|h|\big]\ \ge\ \frac{64}{\ell^6}=(\partial_\ell U)^2 .$$
   The white noise has cancelled. So $U$ never falls faster than (U) allows, and it lies above every solution of (U) that starts at $\ell_1$ with the uniform value $4/\ell_1^2$. For $\ell_1\to0$: $g\le U$. In the same way $R(-4-b+Z)\le0$, hence $g_\infty\ge-4-b+Z$.
10. *Relaxation in a box.* Let $B$ be the cube $|x_i|\le T$ and $g_0=4+b+Z$. On $\mathcal A$, $g(\cdot,1)\le g_0$, and in $B$ all of $g_0$, $|Z|$, $b$ are at most $G=C\mathcal N$. Since $g$ decreases, $g\le G$ on the boundary of $B$ at all later times. With this boundary value the force of $g_0$ in $B$ is at most $M=C\mathcal N^3$. By (iv), $g(1+\ell)\le f(1+\ell/\sqrt M)$ in $B$, where $f$ is the relaxation of (iv) in $B$ with start $g_0$ and boundary value $G$.
   Let $g^\pm$ be the static solutions in $B$ with boundary values $\pm G$. They depend on the noise in $B$ only, so (9.1) and steps 5–8 apply to them. $D=f-g^+$ obeys $\partial_\ell D=-(-\nabla^2+V)D$ with $V\ge r+\frac34(g^+)^2$ and vanishes on the boundary, and $D\le g_0+4+b-Z\le C\mathcal N$ at the start. As in steps 3, 4 and 8
$$\langle D(0)\,1_{\mathcal A}\rangle\le C\mathcal N\,\big[S(t)+e^{-cT}\big],\qquad t=(T-1)/\sqrt M\ \ge\ cT\mathcal N^{-3/2},\qquad S(t)\le Ce^{-k't^{1/3}}.$$
   The term $e^{-cT}$ covers walks that come within a distance 2 of the boundary before the time $t$; there the cubes $Q^*$ of step 6 do not fit into $B$.
11. *Static part.* On $\mathcal A$, $g_\infty\ge-G$ in $B$, so $g_\infty\ge g^-$. The difference $w=g^+-g^-\ge0$ solves $-\nabla^2w+Vw=0$ with $V\ge r+\frac34(g^+)^2$ and $w=2G$ on the boundary. A walk leaves $B$ before the time $T$ with probability $\le Ce^{-cT}$, so $\langle(g^+-g_\infty)1_{\mathcal A}\rangle\le\langle w(0)\rangle\le C\mathcal N\,[S(T)+e^{-cT}]$.
12. *Rare noise.* Let $\mathcal N_*$ be the smallest $\mathcal N\ge1$ with $|Z(x)|\le(\mathcal N^2+\mathcal Nx^2/d)^{1/2}$ everywhere. It has a Gaussian tail. Step 9 with $\mathcal N=\mathcal N_*$ and $T^2$ replaced by $d\mathcal N_*$ gives $0\le g(0,1)-g_\infty(0)\le8+2b(0)\le C\mathcal N_*$. By the Cauchy–Schwarz inequality $\langle(g-g_\infty)1_{\mathcal A^c}\rangle\le CP(\mathcal A^c)^{1/2}$.

Steps 10–12 together: $\langle g\rangle(T)-\langle g\rangle_\infty\le C\mathcal N[S(t)+S(T)+e^{-cT}]+CT^{d/2}e^{-c\mathcal N^2/2}$. With $\mathcal N=T^{2/15}$ both $t^{1/3}$ and $\mathcal N^2$ are of order $T^{4/15}$. This is (C) on a lattice.
*Continuum limit, $d\le3$.* Let $a\to0$ at fixed noise and fixed $T$. $f-Z$ obeys a heat equation with a smooth nonlinearity and bounded data. (At the start they do not match the value at the boundary of $B$; the heat flow removes this at once.) So $f$ and $g^\pm$ converge to their continuum versions, for which steps 5–8 give $S$ with constants that depend on $d$ only. (C) then holds for the upper limit of $\langle g\rangle(T)-\langle g\rangle_\infty$ as $a\to0$. ∎

`trap_bound.py` checks (9.1), $w\le\delta W$ with the trap potential, and $\langle W\rangle\le K$ on six $32^3$ samples; `cell_bound.py` checks (9.3) in $d=1$ ($1.3\cdot10^5$ cells) and $d=2$; `decay_check.py` runs (U) at $r=h=0$ in $d=1$: at every site $g\le4+b+Z$ at $\ell=1$ (with constant $b$), at every site and time $g(1+\ell)\le f(1+\ell/\sqrt M)$, $-d\ln\langle g\rangle/d\ln\ell$ grows from 2.0 at $\ell=2$ to 7.6 at $\ell=4$ and 16–18 at $\ell=5$, and the curves for $a=\frac12,\frac14,\frac18$ agree. `steps_9_11.py`, written by the reviewer of this section, tests all inequalities of steps 9–11 with the box $B$ in $d=2,3,4$, also for $r>0$ and $h\neq0$; they hold. The constants are far from sharp: $K\approx200$ for $a=1$, $d=3$, while the measured response is 4.3 (Sec. 11).

**(vii) Jumps make the velocity proportional to the force.** The equation $(\partial_\ell g)^2=R$ does not change under $\ell\to-\ell$. If all regions move smoothly, the mean force is therefore $\propto v^2$, $v=-\partial_\ell\langle g\rangle$. This is the square-root law of mean field. But when the lowest eigenvalue of $A=-\nabla^2+r+3g^2$ in some region reaches zero, the static state that this region follows disappears. The region then moves by a finite amount, however slowly $\langle g\rangle$ changes, and it can make its neighbours unstable in turn (an avalanche). Let $\varrho$ be the number of such jumps per unit volume and unit change of $\langle g\rangle$. They have two effects.

* *Dissipation.* Each jump contributes $W=\int d^dx\int dg\,\sqrt R$ to the time integral of $(\partial_\ell g)^2$. With (v)
$$c_1v^2+\kappa_0v=r\langle g\rangle+\langle g^3\rangle-h,\qquad\kappa_0=\varrho\langle W\rangle,\quad c_1>0 \tag{9.4}$$
  (states close to a threshold may add a factor $\ln(1/v)$ to $c_1$).
* *Delay.* A region leaves a state that has just become unstable only after some time. So at any moment a density $\propto\varrho\,v$ of regions is still in a state that no longer exists. Let $F_s$ be the static force, i.e. the field at which the static branch has the present value of $\langle g\rangle$, minus $h$. Let $\tau_1$ be the mean time by which a region lags behind the state of rest that belongs to the present state of its surroundings, weighted with the size of its motion. If $v$ changes little during a single jump, $\langle g\rangle$ is larger by $\tau_1v$ than it would be without this lag. With $\chi_1$, the static response at fixed surroundings,
$$F_s=\Lambda\,v,\qquad\Lambda=\frac{\tau_1}{\chi_1}=\frac{\langle S\tau\rangle}{\chi\,\langle S\rangle}\qquad\text{[argument]}. \tag{9.5}$$
  The first form treats the surroundings as a mean field. In the second one $S$ is the change of $\int g\,d^dx$ in a whole avalanche, $S\tau$ the time integral of the part of it that is still to come, and $\chi$ the static response including jumps. If each jump causes $n<1$ further ones on average, $\langle S\tau\rangle/\langle S\rangle=\tau_1/(1-n)$ and $\chi=\chi_1/(1-n)$, so the two forms agree. In general the second one is the first-order coefficient of the inverse response $1/\chi(\omega)$ at low frequency. Whole avalanches can last much longer than a single jump. For mean-field avalanches only the single jump matters for the condition on $v$; otherwise $v$ has to change little while a whole avalanche lasts.
  $F_s$ is not the right-hand side of (9.4): the delayed regions change $\langle g^3\rangle$ by an amount that is also linear in $v$.

*Is $\Lambda$ a constant?* [argument] Two things can make it grow for $v\to0$.
* *A logarithm.* A region that is pushed past its threshold by a force $\delta$ leaves its lost state with the velocity $\delta^{1/2}$, which then grows exponentially. So its delay contains $\ln(1/\delta)$. If the force on it changes smoothly, at a rate $\propto v$, then $\delta\propto v$, and $\Lambda$ grows like $\ln(1/v)$. This is the case in an infinite-range model. In (U) the static response between jumps has a finite range, and every smooth motion ends after a finite time, because $\partial_\ell u=-(\lambda u)^{1/2}$ reaches $u=0$. For $v\to0$ a region is therefore driven by single jumps in its neighbourhood. Let $N(a)$ be the number of regions on which one jump acts with a force larger than $a$. If the jumps are independent, $\delta$ has the density $N(\delta)/\int_0^\infty N\,da$ for $v\to0$ (the law of the overshoot in renewal theory). The mean of $\ln(1/\delta)$ is then finite whenever the total response $\int N\,da$ converges like a power, $N(a)\lesssim a^{-\psi}$ with $\psi<1$. For a response that decays exponentially with the distance $N\sim\ln^d(1/a)$, so the mean delay stays finite. The same is known for the depinning of interfaces: the delay changes the mean-field velocity exponent, but "with short range interactions, these should not play a role due to the jerky nature of $\varphi(\vec r,t)$ caused by jumps" [C: D. S. Fisher, arXiv:cond-mat/9711179, note on the velocity exponent].
* *Growing avalanches.* Away from the singularity the avalanches are finite, and so is $\Lambda$. At the singularity $\Lambda\sim\xi^{z-\gamma/\nu}$, $\gamma=\beta\delta-\beta$. With mean-field avalanches, $d>6$, duration and response grow alike, $z=\gamma/\nu=2$, and $\Lambda$ stays finite. For $d<6$ the two exponents can differ. With the published values $\Lambda$ grows in $d=3$ as $\xi^{0.44(23)}$; in $d=4$ and 5 $z-\gamma/\nu=0.26(31)$ and $-0.06(40)$ leave it open. This is contained in (8.1).

(9.5) turns the static law $F_s(\langle g\rangle)$ into a law of motion. For $v\gg\Lambda$ the square-root law of mean field holds, for $v\ll\Lambda$ the velocity is proportional to the force. Suppose the static law is that of mean field, $F_s=C(\langle g\rangle-g_c)^3-\delta\sigma$, and $\Lambda$ is constant. Then

* L1 is followed by $\langle g\rangle-g_c\propto(\ln t)^{-1/2}$ (in an infinite-range model $(\ln t/\ln\ln t)^{-1/2}$);
* L2 keeps its form. For $|\langle g\rangle-g_c|\ll|\delta\sigma|^{1/3}$ the force is constant and the decay straight in $\ln t$, as before. But its slope is $\propto|\delta\sigma|$ instead of $|\delta\sigma|^{1/2}$, and its width $\propto|\delta\sigma|^{-2/3}$ instead of $|\delta\sigma|^{-1/6}$.

For $r\ge0$ there are no jumps. For $r<0$ I expect $\varrho>0$ in every dimension, because a region of radius well above $|r|^{-1/2}$ in which the noise happens to be weak has two stable states. (That is an estimate, not a proof.)

*Test 1: infinite range* (`mf_jumps.py`). The gradient term of (U) is replaced by $K_i(m-g_i)$, $m=\sum_iK_ig_i/\sum_iK_i$. This model obeys (v) exactly, and its static laws at the critical point are those of mean field. A fraction $P$ of the sites has a coupling so weak that they have two stable states; the others have one.

At the critical point, between $\ell$ and $2\ell$ ($F_s/v$ at $\sqrt2\,\ell$):

| $P$ | quantity | $\ell=8$ | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|
| 0 | $-d\ln(\langle g\rangle-g_c)/d\ln\ell$ | 1.83 | 1.92 | 1.96 | 1.98 | 2.00 | – |
| 0.1 | the same | 1.20 | 0.81 | 0.62 | 0.53 | 0.49 | 0.47 |
| | $F_s/v$, measured | 0.060 | 0.046 | 0.046 | 0.049 | 0.0526 | 0.0566 |
| | $F_s/v$, predicted from the delay | 0.029 | 0.036 | 0.042 | 0.048 | 0.0523 | 0.0569 |
| 0.3 | $-d\ln(\langle g\rangle-g_c)/d\ln\ell$ | 0.93 | 0.69 | 0.57 | 0.51 | 0.48 | 0.46 |
| | $F_s/v$, measured | 0.191 | 0.178 | 0.186 | 0.199 | 0.214 | 0.230 |
| | $F_s/v$, predicted from the delay | 0.129 | 0.153 | 0.175 | 0.195 | 0.214 | 0.232 |

The prediction contains no fitted number: it is the density of jumps per unit change of $m$ times the time integral of $g_i-g_i^{\rm static}$ for one jumping site, evaluated at the measured $v$ and $m$ (formula in the script). At early times the smooth part of the motion adds to it. (For $P=0$, $\ell=256$ the force is below the numerical accuracy. Halving the time step raises $F_s/v$ by about 1 % at late times.) $F_s/v$ grows like $\ln(1/v)$, as it must in this model, and is ten times larger than $\kappa_0$; $\langle(\partial_\ell g)^2\rangle/v$ tends to 0.0048 and 0.0245, predicted $\kappa_0=0.0047$ and 0.0240. Without jumps the law is $\ell^{-2}$ (L1), with them it crosses over to $(\ell/\ln\ell)^{-1/2}$.
Below the critical point, for the part of the decay in which the slope stays within 20 % of its value at $g_c$:

| $\delta\sigma$ | slope, $P=0$ | width | height | slope, $P=0.3$ | width | height |
|---|---|---|---|---|---|---|
| $-10^{-2}$ | 0.0875 | 4.8 | 0.42 | 0.050 | 6.8 | 0.34 |
| $-10^{-3}$ | 0.0276 | 7.0 | 0.19 | 0.0067 | 20 | 0.14 |
| $-10^{-4}$ | 0.0087 | 10.5 | 0.092 | 0.00057 | 110 | 0.062 |
| $-10^{-5}$ | 0.0027 | 15.2 | 0.042 | 0.000046 | 607 | 0.028 |

So the straight part in $\ln t$ exists in both cases, with height $\propto|\delta\sigma|^{1/3}$. Without jumps slope and width follow $|\delta\sigma|^{1/2}$ and $|\delta\sigma|^{-1/6}$, with jumps they approach $|\delta\sigma|$ and $|\delta\sigma|^{-2/3}$.

*Test 2: finite range and mean-field statics* (`graph_delay.py`, `graph_jumps.py`). (U) on a random graph with six neighbours per site: $-\nabla^2g$ is replaced by $J\sum_j(g_i-g_j)$ over the neighbours, $J=0.2$, and the noise has variance 1 per site. Locally the graph is a tree, so the statics are those of mean field, but the response has a finite range, as I expect for $d>6$. I use $r$ between $-2.24$ and $-2.1$, where each site has two stable states in a range of fields and about 60 % of the change of $\langle g\rangle$ is made by jumps; most of the rest is the smooth response to jumps of neighbours. The graph differs from a lattice with $d>6$ in two ways. The number of sites at the distance $n$ grows as $5^n$, and $N(a)\sim a^{-\psi}$ with $\psi\approx0.55$ instead of $\ln^d(1/a)$, which is less favourable for the argument about the logarithm. And the noise is strong, so there is no first stage that follows L1: the graph shows the late law, but not how it replaces L1. (That crossover is seen in Test 1.)

(a) *Mean delay.* I lower the field at a constant rate $c$ and measure $\tau_1=\int\langle g_i-R_i\rangle\,d\ell$, divided by the decrease of $\langle g\rangle$, for $-0.4<\langle g\rangle<0.4$. $R_i$ is the state of rest of site $i$ at the present field and the present state of its neighbours. For comparison I do the same with infinite range, $J\sum_j(g_i-g_j)\to6J(g_i-\langle g\rangle)$, with the same $r$ and $J$, so that each site has the same double well, and with a noise of standard deviation 1.38, so that the static branch has a similar slope. $r=-2.1$, one graph of $2\cdot10^5$ sites and one sample of $10^5$ sites for all rates; errors from the scatter of ten parts of each run (two other graphs, calculated by the reviewer, agree within them):

| $c$ | $10^{-3}$ | $3\cdot10^{-4}$ | $10^{-4}$ | $3\cdot10^{-5}$ | $10^{-5}$ | $3\cdot10^{-6}$ |
|---|---|---|---|---|---|---|
| finite range: mean $v$ | 0.017 | 0.0069 | 0.0028 | $9.4\cdot10^{-4}$ | $3.2\cdot10^{-4}$ | $1.0\cdot10^{-4}$ |
| $\tau_1$ | 1.398(8) | 1.415(5) | 1.426(3) | 1.432(2) | 1.434(1) | 1.425(3) |
| infinite range: mean $v$ | 0.014 | 0.0056 | 0.0023 | $7.4\cdot10^{-4}$ | $2.5\cdot10^{-4}$ | $0.8\cdot10^{-4}$ |
| $\tau_1$ | 1.66 | 1.84 | 2.03 | 2.27 | 2.51 | 2.77 |

With infinite range $\tau_1$ grows by 0.19, 0.21, 0.22, 0.22, 0.22 per unit of $\ln(1/v)$ from one rate to the next. For $v\to0$ the delay at a smoothly driven threshold gives 0.224, without a fitted number: it is the share of the change of $\langle g\rangle$ that is made by jumps (0.57), divided by $2\sqrt{3g_c}$, $g_c=[-(r+6J)/3]^{1/2}$. With finite range $\tau_1$ tends to a constant. So the logarithm is absent where most jumps are caused by other jumps. At a constant rate a small one remains, because the field itself is a smooth drive: it starts the first jump of every avalanche, and the slow start of this jump delays the whole avalanche. ($\tau_1$ misses this part, because the neighbours take part in the slow start.) It adds to $\Lambda$ about $0.4/\chi$ per unit of $\ln(1/v)$. This is less than 1 % of $\Lambda$ here, but visible where $1/\chi$ is large (`reviews/review_final_d.md`). At a fixed field, the case that matters for the decay laws, it is absent, and (b) tests $\Lambda$ there directly.

(b) *Force.* Relaxations from $g=+\infty$ at a fixed field, $r=-2.2$, 9 graphs of $10^6$ sites. $F_s$ is taken from the static branch of the same graph, calculated at 87 fields. It is cubic near its steepest point $(h_i,m_i)$, $h=h_i+b\,(\langle g\rangle-m_i)+C(\langle g\rangle-m_i)^3$ with $b=0.005$, $C=0.044$, as in mean field slightly above the critical point. Averages over the times $\ell/1.25$ to $1.25\,\ell$:

| $\ell$ | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|
| $v$ at $h=h_i$ | 0.049 | 0.022 | 0.0094 | 0.0039 | 0.0016 | $7\cdot10^{-4}$ |
| $F_s/v$, $h=h_i$ | 1.878(3) | 1.751(3) | 1.728(9) | 1.701(9) | 1.703(20) | 1.655(27) |
| $F_s/v$, $h=h_i-0.003$ | 1.866(3) | 1.737(3) | 1.707(6) | 1.681(4) | 1.679(14) | 1.653(17) |

From $\ell=32$ to 256 $F_s/v$ changes by less than 5 %, while $F_s/v^2$ grows by a factor of 13. At a fixed place on the branch, $\langle g\rangle=m_i$, $F_s/v$ is 1.556(4), 1.650(10), 1.663(20), 1.64(7) for $v=0.019$, 0.0060, 0.0018, $7\cdot10^{-4}$. (9.5) with the delay at constant rate, measured at this $r$ as in (a), and with $1/\chi_1=6J+dh_s/d\langle g\rangle$, as in the infinite-range model, gives 1.81, 1.79, 1.77, 1.76 for $\ell=32$ to 256, 4–6 % above the measured values. (With the delay measured in such a relaxation itself the reviewer found agreement within 3 % up to $\ell=128$ and 7 % at 256, `reviews/review_final_d.md`. The time step of 0.1 makes $\tau_1$ about 1.7 % and $F_s/v$ 2–3 % too large, at all $v$.) I end the table where the finite size begins to matter: beyond it, and at the smallest $v$ near $m_i$, $F_s/v$ scatters and falls, to 1.44(10) at $\ell=512$ for $h=h_i-0.001$.

(c) *The laws themselves.* At $r=-2.24$ the static branch is vertical at its steepest point within the scatter of the graphs, $b=0.0002(6)$, $C=0.049(2)$ (8 graphs of $10^6$ sites). At $h=h_i$:

| $\ell$ | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|
| $\langle g\rangle-m_i$ | 0.97(2) | 0.74(2) | 0.56(2) | 0.41(1) | 0.29(1) | 0.19(2) |
| local exponent, $\ell$ to $2\ell$ | 0.38(1) | 0.41(1) | 0.45(1) | 0.52(2) | 0.6(1) | |
| solution of $v=F_s/1.7$ | 0.966 | 0.741 | 0.559 | 0.410 | 0.288 | 0.192 |
| its local exponent | 0.38 | 0.41 | 0.44 | 0.51 | 0.59 | |

The third row is the solution of (9.5) with $\Lambda=1.7$ and with $F_s$ from the static branch of the same graph. It starts on the measured curve at $\ell=16$. Up to $\ell=256$ it differs from the measured mean by less than 0.004 (the larger errors in the first row come from the scatter of $m_i$). The exponent rises through $\theta=\frac12$, the value of 9(vii) in place of L1, and not to 2. It has no plateau there, because beyond $\ell\approx200$ two things are felt, in the measured curve as in the solution: the distances of the fields from the critical point, up to $4\cdot10^{-4}$, and the finite size. (At its steepest point the static branch of a graph of $10^6$ sites has a jump of 0.25–0.5, as expected at a critical point.) So the evidence for (9.5) is the agreement of the two curves, not the value of the exponent alone. Below the critical field ($\delta\sigma=h-h_i$; the straight part is the one in which the slope stays within 20 % of its value at $m_i$):

| $\delta\sigma$ | $-0.03$ | $-0.01$ | $-0.003$ | (9.5), $\Lambda=1.7$ |
|---|---|---|---|---|
| slope$\,/\lvert\delta\sigma\rvert$ | 0.639(2) | 0.614(5) | 0.64(2) | 0.59 |
| width$\,\cdot\lvert\delta\sigma\rvert^{2/3}$ | 4.45(5) | 4.83(13) | 4.6(5) | 5.5 |
| height$\,/\lvert\delta\sigma\rvert^{1/3}$ | 2.86(3) | 2.97(8) | 3.0(3) | 3.2 |

So slope, width and height follow $|\delta\sigma|$, $|\delta\sigma|^{-2/3}$ and $|\delta\sigma|^{1/3}$ within 8 %, as 9(vii) requires. With the exponents of mean-field L2, $\frac12$, $-\frac16$ and $\frac13$, slope and width would differ by a factor of 3 over this decade. Where jumps are rare, as for weak noise near $d=6$, the same must happen much later, because the driving becomes discrete only at a much smaller $v$.

*Test 3: (U) in $d=3$.* (a) *Constant rate* (`friction_rate.py`). As in Test 2 (a) the field falls at a constant rate $c$. $v$ is the measured speed, the width of an interval of $\langle g\rangle$ divided by the mean time spent in it, averaged over eight intervals of width 0.1. $F_s$ is taken from the static branch of the same noise sample. $F_s/v$, averaged over $-0.4<\langle g\rangle<0.4$:

| $r$ | $L$, samples | $c=10^{-2}$ | $3\cdot10^{-3}$ | $10^{-3}$ | $3\cdot10^{-4}$ | $10^{-4}$ | $3\cdot10^{-5}$ | $10^{-5}$ | $\Lambda$ | $c_1$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 (no jumps) | 64, 4 | 0.042 | 0.0127 | 0.0043 | 0.0015 | – | – | – | 0.0000 | 1.24 |
| −0.4 | 64, 8 | – | 0.231(2) | 0.195(1) | 0.169(3) | 0.163(7) | 0.17(2) | 0.17(8) | 0.160(4) | 1.1(1) |
| −0.4 | 128, 6 | – | 0.233(1) | 0.201(1) | 0.177(1) | 0.171(3) | – | – | 0.172(2) | 0.97(2) |
| −0.5 | 64, 8 | – | 0.328(7) | 0.320(10) | 0.315(16) | 0.30(3) | 0.28(5) | – | 0.316(14) | 0.15(13) |
| −0.5 | 128, 7 | – | 0.329(2) | 0.326(3) | 0.335(4) | 0.355(7) | 0.381(11) | – | 0.329(6) | −0.05(5) |

The errors within a row are strongly correlated. All rates use the same static branch, known at fields 0.002 apart (0.01 for $r=0$), and its error is an offset $F_0$ of $F_s$ that is the same for all rates, at most $4\cdot10^{-4}$. It cancels in the last two columns, which belong to the fit $F_s=F_0+\Lambda v+c_1v^2$. (Most of the rise in the last row is such an offset.)

Without jumps $\Lambda=0$ and $F_s=1.24\,v^2$, the square-root law. With jumps there is a linear term, and for small $v$ it dominates. The slopes of $F_s(v)$ between successive rates, which do not contain $F_0$ either, tend to a constant: at $r=-0.4$, $L=64$ they are 0.172(1), 0.162(5), 0.163(6) for $v$ from 0.009 to $3\cdot10^{-4}$, and at $r=-0.5$, $L=128$ 0.318(3), 0.319(5), 0.339(6) for $v$ from 0.05 to 0.003. (The last value is 2.5 standard errors above the one before. The smooth drive by the field, see Test 2 (a), should add 0.004 per unit of $\ln(1/v)$ here.) $\Lambda$ does not depend much on the size: from $L=64$ to 128 it grows by 8(3) % at $r=-0.4$ and agrees within the errors at $r=-0.5$.
It depends on the place on the branch. At $r=-0.4$ it lies between 0.14 and 0.25 in intervals of $\langle g\rangle$ of width 0.1. At $r=-0.5$ it is 0.29 to 0.37 for $|\langle g\rangle|<0.35$, 0.54(2) at $\langle g\rangle=0.5$ and 0.63(2) at $-0.5$ ($L=128$). Further down $F_s/v$ rises to about 1.2 at $-0.59$ and vanishes at $-0.65$, where the jumps end. At the ends of the steep part it still grows slowly when $v$ falls; the smooth drive by the field, see Test 2 (a), contributes to this, because $1/\chi$ is larger there. (Time step and tolerance change $F_s/v$ by at most 1 %, `reviews/review_final_d.md`.)

(b) *Relaxations at fixed $h$* (`friction_law.py`). $F_s/v$, with $F_s$ from the static branch of the same sample as in (a):

| $r$, $h$ | $L$, samples | $v=0.1$ | 0.032 | 0.01 | 0.0032 | 0.001 | $3.2\cdot10^{-4}$ | $10^{-4}$ |
|---|---|---|---|---|---|---|---|---|
| 0, −0.1 (no jumps) | 64, 8 | 0.129 | 0.062 | 0.032 | 0.018 | 0.010 | – | – |
| −0.4, 0.01 | 128, 8 | 0.309(1) | 0.413(5) | 0.294(7) | 0.281(11) | 0.286(22) | 0.237(28) | – |
| −0.5, −0.02 | 64, 12 | 0.365(5) | 0.374(11) | 0.71(4) | 0.81(12) | 0.72(13) | 0.43(9) | – |
| −0.5, −0.02 | 128, 8 | 0.369(2) | 0.385(5) | 0.75(3) | 1.23(5) | 1.34(17) | 1.25(23) | – |
| −0.5, 0.05 | 256, 4 | 0.240 | 0.223(2) | 0.268(4) | 0.354(9) | 0.474(12) | 0.599(3) | 0.74(5) |
| −0.65, −0.014 | 128, 8 | 0.267(1) | 0.376(6) | 0.84(2) | 2.23(6) | 3.4(3) | – | – |

(For each sample $F_s/v$ is taken when $v$ passes the given value for the last time. The table ends where $F_s/v$ begins to fall again. This fall is an effect of the finite size; it moves to smaller $v$ when $L$ grows.) Here the condition for (9.5) is met only marginally, because $v$ changes while avalanches last: near the final state (9.5) gives an exponential decay with the time constant $\chi\Lambda=\langle S\tau\rangle/\langle S\rangle$, which is the mean lag in a whole avalanche. When the durations of the avalanches are spread, the slowest ones determine the last stage, and $F_s/v$ can lie above $\Lambda$.

* *Without jumps* (first row) $F_s/v$ keeps falling, as $v^{0.55}$ for $v<0.1$. (It is not $\propto v$ as in (a), presumably because at fixed $h$ the softest regions come to rest last.)
* *With jumps, away from the singularity,* $F_s/v$ changes much less where $v$ falls slowly: by less than 10 % from $v=10^{-2}$ to $10^{-3}$ at $r=-0.4$, and not beyond the errors of 5–19 % from $3\cdot10^{-3}$ to $3\cdot10^{-4}$ at $r=-0.5$, $h=-0.02$, $L=128$, while $F_s/v^2$ grows tenfold. For a comparison with (a), $\langle g\rangle$ and $v$ have to be the same, because $\Lambda$ depends on the place on the branch (mode `match` of `friction_rate.py`, $L=128$):

  | $r$, $h$ | $v=$ | $10^{-2}$ | $5.6\cdot10^{-3}$ | $3.2\cdot10^{-3}$ | $1.8\cdot10^{-3}$ | $10^{-3}$ |
  |---|---|---|---|---|---|---|
  | −0.5, −0.02 | fixed $h$ | 0.75(3) | 0.99(4) | 1.23(5) | 1.29(9) | 1.34(17) |
  | | constant rate | 0.78(1) | 0.93(4) | 1.02(4) | 1.03(11) | 0.93(12) |
  | −0.4, 0.01 | fixed $h$ | 0.294(7) | 0.278(7) | 0.281(11) | 0.305(13) | 0.286(22) |
  | | constant rate | 0.196(3) | 0.185(6) | 0.196(12) | – | – |

  (Constant rate: average over $\langle g\rangle\pm0.006$.) At $r=-0.5$ the two agree within 6 % at $v=10^{-2}$ and $5.6\cdot10^{-3}$, $\langle g\rangle=-0.55$ and $-0.57$ (11 % at $v=0.018$). In the last stage of the relaxation $F_s/v$ is higher, by 20–40 % in the table and by more at still smaller $v$. (For $L=64$ the two agree within the errors of 15–25 % at all $v$.) At $r=-0.4$ $F_s/v$ is as constant as in (a), but 1.5 times larger. To see why, I let the field fall at a constant rate and then hold it (mode `stop`, $L=128$, 6 samples). At $r=-0.4$, held at $h=0.01$, $F_s/v$ is 0.196(2) and 0.172(8) before the stop ($c=10^{-3}$ and $3\cdot10^{-4}$), as in (a). Within 1–2 $\ell_0$ it rises to 0.30(1) and 0.34(2), about the value at fixed field, and stays there for about $15\,\ell_0$, while $v$ decays exponentially with a time constant of 5.8(4) and 6.7(1.1). So 44(3) and 51(5) % of the motion follow the field within about one $\ell_0$ (smooth response and short jumps), the rest with a lag of about $6\,\ell_0$. $\Lambda$ contains the mean lag of both parts; at fixed field the first part is missing. (With a single lag for the rest, $F_s/v$ would rise by the factors 1.8 and 2.0; measured are 1.5 and 2.0.) At $r=-0.5$ such a part is not seen. When the field is stopped in the middle of the steep part ($c=10^{-3}$, $h=-0.02$), $F_s/v$ is 0.316(5) before and 0.30–0.31 for $4\,\ell_0$ after it, while $\langle g\rangle$ falls from $-0.02$ to $-0.21$. Compared with the same samples at constant rate, at the same $\langle g\rangle$ and $v$ (mode `matchstop`), it is 0.92 to 1.04 times as large from $\langle g\rangle=-0.05$ to $-0.57$, while it grows from 0.30 to 0.90. So $F_s$ depends on $\langle g\rangle$ and $v$ in the same way as for a falling field, and the linear law found in (a) holds at fixed field too: $F_s/v$ after the stop agrees within 18 % with the value at constant rate at the same $\langle g\rangle$ and a speed *four times smaller* (a square-root law would give a factor of 4). This is the direct confirmation of (9.5) at fixed field. In the last stage, $\langle g\rangle<-0.585$, the ratio at equal $v$ rises, to 1.1 at $v=3\cdot10^{-3}$ and about 1.5 at $7\cdot10^{-4}$, and it is still growing there: the slow avalanches dominate, as at $r=-0.4$.
* *Where $v$ falls fast* (9.5) fails. At $r=-0.5$, $h=0.05$ $v$ falls by a factor $e$ within 0.3–0.7 $\ell_0$ for $\ell=4$ to 6 and then, until $\ell=12$, as $\ell^{-7}$ to $\ell^{-8}$ (`velocity_time.py`), faster than a single region can follow. Then $\langle g\rangle$ is ahead of its final value by the integral of $v$ over the remaining time, and $F_s/v$ grows. (Part of this growth may be that of $\Lambda$ itself: $\langle g\rangle\to0.67$ lies at the upper end of the steep part.)
* *At the shifted singularity* (last row) $F_s/v$ is ten times larger than at $r=-0.4$ and grows while $v$ falls, as (8.1) requires. A cleaner measure of $\Lambda$ there comes from the final decay in Sec. 12: in its middle the static branch is vertical, so $F_s=h_c-h$ and $\Lambda=(h_c-h)/v_m$. In the table there this grows from 0.37 to 0.78 while $v_m$ falls from 0.28 to 0.0026. (8.1) gives $\Lambda\propto|\delta\sigma|^{-(\varphi+1/\delta-1)}$, so $\varphi=1.2$–$1.45$ with $1/\delta\approx0.02$ means an exponent between $-0.2$ and $-0.5$. (A test with a constant rate is not possible at $L=64$: there a single avalanche crosses the whole range of $\langle g\rangle$.)

![Fig. 5](figures/fig5.png)

**Fig. 5.** Tests of the law of motion (9.5). (a) Mean delay of a region behind the state of rest that belongs to its surroundings, for a field that falls at a constant rate (Test 2 (a)). With a finite range of the response it tends to a constant, with an infinite range it grows like $\ln(1/v)$. (b) Relaxation at the critical point of the random graph, mean of 8 graphs, $g_c=m_i$ (Test 2 (c)). (c) Slope of $F_s(v)$ for (U) in $d=3$, from successive rates (Test 3 (a)). With jumps, $r<0$, it tends to the constant $\Lambda$; without them it vanishes like $v$.

## 10. $|\sigma|\gg\sigma_G$: the laws hold; one-loop correction [D, N]
Write $\langle g\rangle=|h|^{1/3}[\hat g_0(\hat\ell)+\hat\Delta\,\hat g_1(\hat\ell)+O(\hat\Delta^2)]$, $v=-\hat g_0'$, $v^2=\hat g_0^3+1$. Linear response $\delta g_q=s_q\,v\,u_q$ with $u_q'=-\frac{q^2}{2v}u_q+\frac1{2v^2}$ gives
$$\hat g_1=v\int_0^{\hat\ell}\frac{d\hat\ell'}{2v^2}\int_q\Big[(\partial_{\ell'}(vu_q))^2-3\hat g_0\,v^2u_q^2\Big]. \tag{10.1}$$
$d=3$ (`oneloop.py`):

| $\hat\ell$ | 1.0 | 1.4 | 1.8 | 2.2 | 2.6 | 3.0 | 3.4 | 3.8 |
|---|---|---|---|---|---|---|---|---|
| $\hat g_0$ | 3.991 | 2.007 | 1.141 | 0.621 | 0.205 | −0.195 | −0.580 | −0.881 |
| $\hat g_1$, continuum | −0.0004 | −0.0015 | −0.0038 | −0.0074 | −0.0106 | −0.0091 | 0.0016 | 0.0195 |
| $\hat g_1$ for the simulated box ($48^3$ sites, lattice constant 0.25, no uniform mode) | 0.0000 | −0.0009 | −0.0035 | −0.0076 | −0.0112 | −0.0097 | 0.0015 | 0.0204 |
| simulation of this box, $\hat\Delta=0.4$: $(\langle\hat g\rangle-\hat g_0)/\hat\Delta$ (±0.0005) | 0.0000 | −0.0009 | −0.0035 | −0.0075 | −0.0111 | −0.0096 | 0.0017 | 0.0204 |

The coefficient is small. In $d=3$ strong fluctuations set in only well below $\sigma_G$.

**End of L1 for general $d$.** At one loop the cubic coefficient is reduced by the factor $1-18\int_q(q^2+m^2)^{-3}$ with $m^2=3g^2$. The correction reaches 1 at $m=\{9\,\Gamma(3-\frac d2)/(4\pi)^{d/2}\}^{1/(6-d)}$. As an estimate, L1 ends there, at
$$\ln t\approx3.5\,\ell_0\ (d=3),\quad5.4\,\ell_0\ (d=4),\quad16\,\ell_0\ (d=5),\quad85\,\ell_0\ (d=5.5) \tag{10.2}$$
(`hartree.py`). For $d\ge4$ $r$ must be measured from the shifted singularity here.

## 11. The path through the mean-field A₃ point ($\mu_1=0$), $d=3$ [D, N]
**Theory.** Close (v) with Gaussian fluctuations and static response, $\delta g_q=s_q/(q^2+m^2)$:
$$(\partial_\ell\langle g\rangle)^2=r\langle g\rangle+\langle g\rangle^3+3\langle g\rangle\langle\delta g^2\rangle-h,\qquad m^2=r+3\langle g\rangle^2+3\langle\delta g^2\rangle,\qquad\langle\delta g^2\rangle=\int_q\frac1{(q^2+m^2)^2}=\frac1{8\pi m}. \tag{11.1}$$
At $r=h=0$ and $\langle g\rangle=0$: $m^2=(3/8\pi)^{2/3}=0.242$. The random field generates a linear restoring term, $\mu_1^{\rm eff}=0.24\,\mu_3g_0^2$, and the cubic law ends when $\langle g\rangle^2$ falls below it.

**Lattice.** (U), $r=0$, $L=64$, lattice constant 0.5, 6 antithetic pairs of noise samples per field (`relax.py`, `log_window.py`, `hartree.py`). $B$: slope $-d\langle g\rangle/d\ell$ at $\langle g\rangle=0$. Window: interval of $\ell$ in which the slope stays within 20 % of $B$. Units $g_0,\ell_0,\sigma_G$.
In brackets: theory (11.1).

| $h=\sigma/\sigma_G$ | $B/\sqrt{\lvert h\rvert}$ | window of L2 | same in mean field | end of relaxation | same in mean field | final $\langle g\rangle$ |
|---|---|---|---|---|---|---|
| −3 | 0.998 (1.000) | 1.21 (1.21) | 1.23 | 3.7 (3.6) | 3.6 | −1.4324 (−1.431) |
| −1 | 0.996 (1.000) | 1.40 (1.39) | 1.48 | 4.5 (4.2) | 4.3 | −0.9766(1) (−0.977) |
| −0.5 | 0.992 (1.000) | 1.49 (1.46) | 1.66 | 5.1 (4.7) | 4.8 | −0.7545(2) (−0.757) |
| −0.2 | 0.983 (0.999) | 1.46 (1.34) | 1.93 | 5.9 (5.4) | 5.5 | −0.5081(8) (−0.514) |
| −0.1 | 0.972 (0.999) | 1.25 (1.04) | 2.17 | 6.3 (5.9) | 6.2 | −0.3417(15) (−0.350) |
| −0.05 | 0.956 (0.999) | 0.90 (0.74) | 2.43 | 6.4 (6.0) | 7.0 | −0.2007(16) (−0.201) |
| −0.02 | 0.927 (0.999) | 0.54 (0.47) | 2.84 | 6.3 (5.8) | 8.1 | −0.0858(9) (−0.082) |
| −0.01 | 0.899 (1.000) | 0.37 (0.33) | 3.18 | 6.2 (5.7) | 9.1 | −0.0435(5) (−0.041) |
| 0 | – | 0 | ∞ | 6.1 (5.5) | ∞ | 0.000 (0) |

* The slope keeps its mean-field value within 10 %, but **the window closes**. Its width has a maximum of $1.5\,\ell_0$ near $|\sigma|\approx0.3$–$0.5\,\sigma_G$ and goes to zero for $\sigma\to0$, where mean field predicts divergence as $|\sigma|^{-1/6}$.
* L1 holds within 20 % up to $\ln t=3.7\,\ell_0$ (within 8 % up to $3\,\ell_0$): at $h=0$ and $\ell=2,3,4,5,6$, $\langle g\rangle=1.00,0.41,0.17,0.04,0.00$ against $4/\ell^2=1.00,0.44,0.25,0.16,0.11$ (extrapolated to zero time step, `early_times.py`; the step used for the table shifts $\ell$ by up to 0.05). At $\ln t\approx6\ell_0$ relaxation stops.
* The final plateau is linear in $\sigma$, $\langle g\rangle_\infty\simeq4.3\,h$ (theory $h/m^2=4.1\,h$; mean field $h^{1/3}$), and the correlation length stays finite, $1/m=2.0\,\xi_0$ in (11.1). No singularity is left at the mean-field A₃ point, in accordance with 9(ii).

![Fig. 1](figures/fig1.png)

**Fig. 1.** $\mu_1=0$, $d=3$. (a) Relaxation for four values of $\sigma/\sigma_G$. (b) Width of the interval of $\ln t$ in which the decay is straight within 20 %.

## 12. The shifted singularity, $d=3$ [N, C]
**Position.** By 9(i) the final plateau is the descending branch of the hysteresis loop of a random-field problem. In $d=3$ this branch has a critical point $(r_c,h_c)$. For $r<r_c$ it contains a jump of finite size, for $r>r_c$ it does not. I lowered $h$ quasi-statically (`branch_sor.py`) and recorded the largest jump $J$ of $\langle g\rangle$
(lattice constant 1; 256, 128, 64, 32 samples; field steps 0.004, 0.002, 0.001, 0.0005; with lattice constant $\frac12$ the values at equal physical size agree within the errors, the largest deviation being 2.2 standard errors):

| $r$ | $J$, $L=16$ | $L=32$ | $L=64$ | $L=128$ |
|---|---|---|---|---|
| −0.55 | 1.172(7) | 1.064(16) | 0.799(31) | – |
| −0.60 | 1.277(5) | 1.223(11) | 1.133(19) | 0.892(42) |
| −0.65 | 1.365(5) | 1.352(9) | 1.347(8) | 1.290(20) |
| −0.70 | 1.447(4) | 1.463(6) | 1.449(8) | 1.486(6) |
| −0.75 | 1.528(3) | 1.547(5) | 1.556(5) | – |

At $r_c$ $J\propto L^{-\beta/\nu}$ with $\beta/\nu=0.025(20)$ [C: cond-mat/9807336]. $J(2L)/J(L)$ has this value at $r=-0.638(12)$, $-0.641(14)$, $-0.669(9)$ for $L=16,32,64$ (`fss.py`). A scaling fit for $L\ge32$ with all exponents free is consistent with this but not sharp: $r_c=-0.64(3)$, $1/\nu=0.67(17)$, $\beta/\nu=0.05(5)$ ($\chi^2=17$ for 6 degrees of freedom). The field of the jump extrapolates to $-0.011(1)$ at $r=-0.6$ and $-0.015(2)$ at $r=-0.65$ if the exponent of its size dependence is fitted, and to $-0.0108(2)$, $-0.0158(3)$, $-0.0229(4)$ at $r=-0.6$, $-0.65$, $-0.7$ if the published value $\beta\delta/\nu=1.285$ is used ($\chi^2=3.7$, 0.2, 6.9 for 2 degrees of freedom, `phi_shift.py`; with 1.15 or 1.40 instead of 1.285 the second value becomes $-0.0147$ or $-0.0166$). The drift of the plateau and the growth of the relaxation time (both below) give $h_c=-0.0158(2)$ and $-0.0155(2)$ at $r=-0.65$. I conclude
$$r_c=-0.66(3),\quad h_c=-0.017(4),\qquad\text{i.e.}\quad\mu_1=-0.66\,\mu_3g_0^2,\ \ \sigma=-0.017\,\sigma_G. \tag{12.1}$$
The two errors go together: $dh_c/dr\approx0.12$, and at the fixed value $r=-0.65$ of the runs below $h_c=-0.0158(3)$ is known much better. The error of $r_c$ is mostly systematic. The three pairs of sizes move to more negative values. The error of $\beta/\nu$ changes the last one by $\pm0.01$. In the other direction, the lattice constant 1 adds $3\langle\delta g^2\rangle_{\rm lattice}-3\langle\delta g^2\rangle_{\rm continuum}\approx0.01$–0.02 to the effective $r$ at one loop (for the small masses near the critical point), so $r_c$ of the continuum should be less negative by this amount.
At this $\mu_1$ the mean-field correlator stays on its upper plateau down to $h=-\frac2{3\sqrt3}|r|^{3/2}=-0.21$. With fluctuations the plateau is lost already at $-0.017$.

**At the singularity.** Relaxation at $r=-0.65$, which is $r_c$ within the errors, at five fields around $h_c$ (`relax.py`, `critical_relaxation.py`; $L=512$: 10 samples, $L=256$: 16 samples):

| $\ell$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|---|
| $\langle g\rangle$, $h=-0.016$, $L=512$ | 1.13 | 0.707 | 0.697 | 0.688 | 0.678 | 0.668 | 0.658(1) | 0.648(2) |
| $D=-d\langle g\rangle/d\ln\ell$, $h=-0.014$, $L=256$ | 1.66 | 0.051 | 0.010 | 0.010 | 0.010 | 0.007 | 0.003 | 0.001 |
| $D$, $h=-0.0155$, $L=512$ | 1.66 | 0.053 | 0.011 | 0.012 | 0.013 | 0.011 | 0.010(1) | 0.009(2) |
| $D$, $h=-0.016$, $L=512$ | 1.67 | 0.054 | 0.012 | 0.013 | 0.015 | 0.014 | 0.014(1) | 0.015(3) |
| $D$, $h=-0.016$, $L=256$ | 1.67 | 0.054 | 0.012 | 0.014 | 0.017 | 0.015 | 0.012(3) | 0.010(5) |
| $D$, $h=-0.0165$, $L=512$ | 1.67 | 0.055 | 0.012 | 0.014 | 0.017 | 0.018 | 0.020(1) | 0.030(4) |
| $D$, $h=-0.018$, $L=256$ | 1.67 | 0.057 | 0.014 | 0.018 | 0.027 | 0.035 | 0.057 | 0.158 |
| $D$ for L1, $8/\ell^2$ | 2.000 | 0.500 | 0.125 | 0.031 | 0.008 | 0.002 | 0.0005 | 0.0001 |

(The value 1.13 at $\ell=2$ is extrapolated to zero time step, `early_times.py`; the runs of this table have 1.153 there. The other entries are not extrapolated.)

* *L1 ends early.* $\langle g\rangle$ stays within 20 % of $4/\ell^2$ only up to $\ell\approx2.2$. From $\ell\approx4$ on the correlator is on a plateau $\langle g\rangle\approx0.7$, and there $D$ falls below that of L1.
* *Then the plateau sinks very slowly.* At $h=-0.016$ and $L=512$ $D$ stays between 0.012 and 0.015 from $\ell=8$ to 256, while that of L1 falls by a factor of 1000. At $h=-0.0155$ the drift becomes weaker after $\ell\approx30$, at $h=-0.0165$ it grows. The field at which $D$ is the same at two times with the ratio 4 is $-0.0157(1)$ to $-0.0160(2)$ for the six pairs with $13\le\ell\le280$ (`drift_hc.py`). (With $L=256$ at $h=-0.016$ the boxes come to rest one after the other between $\ell=110$ and 650; the last entries of this row are therefore too small. With $L=512$ all samples but one still move at the end of the runs, $\ell=400$.)
* *Comparison with scaling.* After the time $\ell$ regions of size $\ell^{1/z}$ have reached their final state, so
$$\langle g\rangle-g_c=A\,\ell^{-\theta},\qquad\theta=\frac\beta{\nu z}. \tag{12.2}$$
  The published hysteresis values $\beta/\nu=0.025(20)$, $z=1.68(26)$ (Sec. 13) give $\theta=0.015(12)$. With $g_c\approx-0.09$, the centre of the jump at $L=128$, the amplitude is $A\approx0.8$, and (12.2) predicts $D=\theta A\,\ell^{-\theta}=0.012(10)$, almost constant. This agrees with the simulation.
* *What is established and what is not* (`drift_fit.py`). For $13\le\ell\le300$ at $h=-0.016$, $c-b\ln\ell$ fits with $b=0.0140$ for $L=512$ ($\chi^2=10.6$ for 8 degrees of freedom) and $b=0.0148$ for $L=256$ (10.2). (The decrements in neighbouring windows of $\ell$ are correlated, so these $\chi^2$ are not clean tests.) The mean-field law plus a free constant, $c+A/\ell^2$, is excluded ($\chi^2=4426$ and 929), and so is $c+A/\ell^{1/2}$ (1003 and 202). Not excluded, and even a better fit, is a very slow approach to a finite plateau: $c+A\exp[-(\ell/\ell_1)^b]$ has $\chi^2=1.6$ for 6 degrees of freedom with $b=0.28$ and $c=0.62$, which is only 0.03 below the value at $\ell=300$. The exponent of the drift depends on $h_c$: a fit $D\propto\ell^{-p}$ gives $p=0.07(1)$, $0.01(1)$, $-0.04(1)$, $-0.10(2)$, $-0.15(2)$ for $h_c=-0.0155$, $-0.01575$, $-0.0160$, $-0.01625$, $-0.0165$ with $L=512$, and $0.20(6)$, $0.05(5)$, $-0.07(5)$ for $h_c=-0.0140$, $-0.0150$, $-0.0160$ with $L=256$ (expected $p=\theta=0.015(12)$). So the end of L1 is established. The form $-b\ln\ln t$ is what scaling predicts, and for $h_c=-0.0158(2)$ it agrees with the data up to $\ell\approx300$.

**Below the singularity.** For $h<h_c$ the correlator finally drops from $\approx0.7$ to $\approx-0.75$:

| $h$ | $\ell_*$ | largest slope $v_m$ | $(h_c-h)/v_m$ | part with slope within 20 % of $v_m$ | its width$/\ell_*$ | its height |
|---|---|---|---|---|---|---|
| −0.2 | 5.0 | 0.4500(3) | 0.41 | $\ell=4.6$–6.3 | 0.34 | 0.74 |
| −0.12 | 6.8 | 0.2839(6) | 0.37 | 6.0–8.5 | 0.36 | 0.66 |
| −0.08 | 10.0 | 0.1660(8) | 0.39 | 8.3–12.9 | 0.46 | 0.72 |
| −0.055 | 16.7(1) | 0.0901(9) | 0.43 | 13.4–21.7 | 0.50 | 0.71 |
| −0.04 | 29.6(5) | 0.0492(9) | 0.49 | 24.0–38.7 | 0.50 | 0.69 |
| −0.03 | 57.3(1.5) | 0.0246(9) | 0.57 | 47–75 | 0.48 | 0.64 |
| −0.024 | 115(6) | 0.0112(8) | 0.71 | 92–151 | 0.51 | 0.64 |
| −0.02, $L=256$ | 280(7) | 0.0053(2) | 0.76 | 239–371 | 0.47 | 0.65 |
| −0.018, $L=256$ | 639(26) | 0.0026(2) | 0.78 | 565–778 | 0.33 | 0.52 |

($r=-0.65$, 16 samples, $L=128$ unless stated, slopes $-d\langle g\rangle/d\ell$ of the averaged curve, $h_c=-0.0160$; `phi_fit.py`, `window_rc.py`. Close to $h_c$ the samples decay at different times, with a scatter of 9–22 % of $\ell_*$ in the last three rows. This flattens the averaged curve: aligned at their own $\ell_*$, the samples give a $v_m$ that is 5–17 % larger. In the last row the finite size may change $\ell_*$ by about 15 %: there $|h-h_c|L^{\beta\delta/\nu}=2.7$, and at $h=-0.02$, where $L=128$ has 2.1, $L=128$ gives $\ell_*=323(38)$ instead of 280(7).)

* *Time scale.* The times grow as $|h-h_c|^{-\varphi}$. Scaling gives $\varphi=\nu z/(\beta\delta)$ $=\sigma\nu z/(\sigma\beta\delta)=0.57(3)/0.43(7)=1.33(23)$ with the published exponents. (Their authors warn that $\beta\delta$ and $\sigma\beta\delta$ may have larger systematic errors. $z=1.68(26)$ and $\beta\delta/\nu$ give 1.30(35).) $\ell_*$, the time of $\langle g\rangle=0$, contains the time in which the plateau is reached, which does not grow near $h_c$ and has to be allowed for in a fit:
$$\ell_*=\ell_p+A\,(h_c-h)^{-\varphi}. \tag{12.3}$$
  Two other time scales have no such offset: $W$, the time from $\langle g\rangle=0.4$ to $-0.4$ of each sample, averaged over the samples, and $1/v_m$. ($W$ is not used at $h=-0.018$, where 3 of the 16 samples have not finished at the end of the runs, $\ell=1000$.) Fits for $r=-0.65$ (`phi_shift.py`; the field of the jump gives $h_c=-0.0158(3)$):

| time scale, fields | $h_c$ free: $\varphi$, $h_c$, $\chi^2$/degrees of freedom | $h_c=-0.0158$: $\varphi$, $\chi^2$ |
|---|---|---|
| $\ell_*$, $-0.12$ to $-0.018$, with $\ell_p$ | 1.40(4), −0.0155(2), 0.9/4; $\ell_p=3.3(2)$ | 1.34(1), 3.3/5 |
| $W$, $-0.08$ to $-0.02$ | 1.24(2), −0.0162(2), 1.0/3 | 1.27(1), 4.0/4 |
| $1/v_m$, $-0.08$ to $-0.018$ | 1.26(2), −0.0158(2), 3.4/4 | 1.26(1), 3.4/5 |
| $\ell_*$ without $\ell_p$, $-0.12$ to $-0.018$ | 1.04(1), −0.0169(1), 169/5 | – |
| $\ell_*$ without $\ell_p$, last six fields | 1.22(2), −0.0161(1), 3.6/3 | – |

  With $h_c$ fixed by the field of the jump, $r=-0.64$ and $-0.68$ ($L=128$) give 1.35(3) and 1.34(3) for $\ell_*$ with $\ell_p$, 1.24(1) and 1.19(1) for $W$, 1.24(2) and 1.25(2) for $1/v_m$. (At $r=-0.68$ two of these fits are poor, $\chi^2=5.9/3$ for $\ell_*$ and $21.5/3$ for $W$. With $h_c$ free the two values of $r$ give 1.49(16) and 1.57(12) for $\ell_*$, 1.17(4) and 1.36(5) for $W$. An error of 0.0003 in $h_c$ changes $\varphi$ from $\ell_*$ by 0.05.) So no systematic dependence on the assumed $\mu_1$ is seen, and the values with small errors lie between 1.2 and 1.4. I quote $\varphi=1.2$–$1.45$, depending on the time scale (table above), an effective exponent for $h_c-h$ between 0.1 and 0.002. In mean field it is $\frac16$.
* *Height.* The drop does not become smaller for $h\to h_c$. From the point where $D$ is smallest before the drop to the end it is 1.42, 1.43, 1.44, 1.44, 1.44 for $h=-0.055$, $-0.04$, $-0.03$, $-0.024$, $-0.02$ (`phi_shift.py`; 1.32 at $h=-0.018$, where three samples have not finished; expected exponent $1/\delta\approx0.02$; mean field $\frac13$). The final states say the same without an assumption on $g_c$. At $r=-0.65$, $h_c=-0.0158$, the difference $\langle g\rangle(h_c+x)-\langle g\rangle(h_c-x)\propto x^{1/\delta}$ is 1.461, 1.480, 1.505, 1.538 for $x=0.0082$, 0.0142, 0.0242, 0.0392 (`final_states.py`; $L=64$ and 128 agree within 0.002). It grows by 5 %; with $1/\delta=\frac13$ it would grow by 68 %. The local exponent falls from 0.045 to 0.025 towards the singularity, so one power alone does not fit well (0.033, rms deviation 0.004). A regular part $2cx$ has to be included, the response that a uniform state has as well ($c=1/(r+3g^2)\approx1$ for $|g|=0.75$). With free $c$ the fit gives $c=0.8$ and $1/\delta=0.012$ (rms 0.0002), with $c=0.5$ to 1 $1/\delta=0.020$ to 0.007. ($c$ cannot be larger than 1.1, half the slope of the difference at the largest $x$, because the singular part grows with $x$.) So $1/\delta=0.015(15)$.
* *Shape.* The curves approach a master curve $\langle g\rangle=\mathcal G(\ln t/\ln t_*)$ (Fig. 2), as (8.1) with $1/\delta\approx0$ says. Its steepest part is straight within 20 % over a height of $0.5$–$0.7\,g_0$ and a width of 0.3–0.5 $\ln t_*$. In a plot against $\ln t$ this part looks like a logarithmic law. It is what is left of L2; its slope, height and width follow (8.1) with the exponents for $d=3$, not those of mean field.

![Fig. 2](figures/fig2.png)

**Fig. 2.** $\mu_1=-0.65\,\mu_3g_0^2$, $d=3$. (a) Relaxation for four values of $\sigma/\sigma_G$. (b) Drift at the singularity ($L=512$), compared with L1 and with (12.2). (c) Final decay below the singularity against $\ln t/\ln t_*$.

**Mechanism.** The motion consists of avalanches. $\kappa=\langle(\partial_\ell g)^2\rangle/v$, $v=-\partial_\ell\langle g\rangle$, stays between 0.07 and 0.12 from $\ell=4$ until most of the motion is over at $h=-0.014$ to $-0.02$, while $v$ falls by almost three decades. (Halving the time step twice and tightening the tolerance by a factor of 5 change $\kappa$ by at most 0.001; $L=64$, $h=-0.03$, `kappa_steps.out`.) So at late times a small and decreasing fraction of space moves, at a fixed local velocity. In a smooth motion $\kappa$ would vanish with $v$.
The largest mean velocity is roughly proportional to the force $h_c-h$, not to its square root: in the table above $(h_c-h)/v_m$ changes by a factor of 2 while $v_m$ changes by a factor of 180. (A square-root law would change $v_m$ by a factor of 10 only. The exponent of $v_m$ in a fit is 1.1–1.4, depending on $h_c$. (9.5) with a constant $\Lambda$ gives 1; (8.1) with the published exponents gives $1/\delta+\varphi=1.35(23)$, which means that $\Lambda$ grows near the singularity, as the avalanches do.) (At $h=-0.055$, farther from the singularity, $\kappa$ grows from 0.12 to 0.24 during the decay.) The duration of the largest avalanche ($t_{90}-t_{10}$, `avalanche.py`, `avalanche_z.py`, $r=-0.65$) is
9.7(4), 31(2), 92(5) for (U) and 62(7), 264(29), 814(60) for the zero-temperature relaxation of 9(iv) at $L=16,32,64$ (Fig. 3b). The exponents between $L=32$ and 64 are $z=1.57(12)$ and $1.63(20)$, compatible with each other and with the published $1.68(26)$. (Between 16 and 32 they are 1.69(10) and 2.1(2).) Proved is only that (U) is not slower (9(iv)).

![Fig. 3](figures/fig3.png)

**Fig. 3.** $d=3$. (a) Largest jump of the quasi-static branch; gray: $r_c$ of (12.1). (b) Duration of the largest avalanche for (U) and for the zero-temperature relaxation of 9(iv), $r=-0.65$.

**Away from the singularity.** ($L\le512$ cannot tell on which side of $r_c$ the value $r=-0.65$ lies.) For $r>r_c$ the correlation length is finite, the relaxation of a finite system ends at a finite $\ell$, and for $r\ge0$ Sec. 11 applies. In an infinite system rare regions relax later. For $r\ge0$ their contribution is bounded by (C). For $r_c<r<0$ I expect a power law with a large exponent: a region whose instability is close to a cusp (the point where two states of rest and the unstable state between them merge) relaxes on the scale $\ell$ if the two parameters of the cusp are within $\ell^{-6}$ and $\ell^{-4}$ and then contributes $\ell^{-2}$, which gives a remainder $\propto\ell^{-12}$ (an estimate from counting; in Sec. 9(vii) $v$ falls as $\ell^{-7}$ to $\ell^{-8}$ up to $\ell=12$, less steeply than the $\ell^{-13}$ that belongs to this remainder). For $r<r_c$ the plateau is lost in one system-wide avalanche. In an infinite system this happens where rare droplets can expand without limit, not where a typical region becomes unstable, and the approach to it is not a power law [C: arXiv:1507.06422].

## 13. Other dimensions [D, C]
**Smooth motion close to $d=6$.** To first order in $\epsilon=6-d$ the static exponents of the random-field problem are those of the pure Ising model in $d-2$ dimensions [C: cond-mat/9310038]: $1/\nu=2-\epsilon/3$, $\beta/\nu=1-\epsilon/2$, $\beta\delta/\nu=3-\epsilon/2$. The coefficient of $(\partial_\ell g)^2$ is not renormalised
at this order: for large $q$, $\partial_\ell(vu_q)\sim q^{-4}$ in (10.1), so the dynamic one-loop term converges at $d=6$ (`cas_checks.py`). Therefore $(\partial_\ell g)^2$ scales like $h$. With $\ln t\sim\xi^z$ this gives
$$z=\frac{\beta\delta-2\beta}{2\nu}=\frac12+\frac\epsilon4,\qquad\theta=\frac{\beta}{\nu z}=2-2\epsilon,\qquad\frac1\delta=\frac13-\frac\epsilon9,\qquad\varphi=\frac{\nu z}{\beta\delta}=\frac16+\frac\epsilon9\qquad(+O(\epsilon^2)). \tag{13.1}$$
($z=\frac12$, $\xi\propto\ln^2t$, is the mean-field result of arXiv:1401.3253.) So already in perturbation theory L1 becomes another power of $\ln t$, and the window of L2 grows a little faster. All this holds for (U) and needs $v\gg\Lambda$ in (9.5). In $d=3$ this never holds near the singularity: with the static exponents of Sec. 12 the first relation in (13.1) gives $z=0.62$, the avalanches have $z\approx1.6$.

**Loops without frozen insertion near $d=6$.** For $g_0>0$ they change (13.1) at very large $\xi$. Their coupling, $\mathcal T/\Gamma^3$ times the square of the coefficient of $J$, is dimensionless at $d=6$, like $\mu_3\Delta\sigma^2/\Gamma^3$, and grows as $\xi^\epsilon$, because at one loop the random field does not change it. In L1 the variable of (2.16) is $y=\ln t/6\zeta(2)$ at $q=0$.
Modes with $\Gamma q^2<|\partial_\ell g|$ have $y>1$ and give only the linear law (2.21) (with the response (2.21′), which changes numerical factors only), so the reduction of the coefficient of $J$ stops at the length $\xi_1=(\Gamma/|\partial_\ell g|)^{1/2}\sim\xi_0(\mu_3g_0)^{1/4}(\xi/\xi_0)^{3/4}$. The argument above then gives $z=\frac12+\frac\epsilon{16}$, $\theta=2-\frac{5\epsilon}4$ and $\varphi=\frac16+\frac{7\epsilon}{144}$ for $(\xi_1/\xi_0)^\epsilon\gg\epsilon\,\mu_3\Delta\sigma^2/\mathcal T$, up to a numerical factor. This is a one-loop estimate. (13.1) is the behaviour of (U), i.e. of (E) for $g_0\to0$.

**The same loops in $d=3$.** Here their size is set by the ladder on the actual static solution $G$, $\chi=(-\nabla^2+r+3G^2)^{-1}$. This is the response of $G$ to a change of $\sigma+s$ between two jumps. At $r=-0.65$ (`smooth_response.py`, $L=128$, 8 samples; $L=64$ agrees):

| $h$ | 0 | −0.008 | −0.012 | −0.014 | −0.016 |
|---|---|---|---|---|---|
| response at $q=0$ without jumps | 1.49(3) | 1.81(3) | 2.14(4) | 2.5(1) | 3.0(2) |
| response with jumps, between the previous field and this one | – | 2.3 | 3.0 | 11 | 24 |
| $\frac{2\mathcal T}{\mu_3\Delta\sigma^2}(\chi^3)(x,x)$, square well, median | 0.003 | 0.003 | 0.003 | 0.004 | 0.004 |
| share of the volume in which it exceeds 0.1 | 1.3 % | 2.8 % | 4.7 % | 6.3 % | 8.8 % |

The range of the response without jumps stays below $3.1\,\xi_0$. So the ladder is not critical at the shifted singularity: what diverges there comes from the jumps, and the typical correction of the memory term does not grow with $\xi$. It is large only close to local instabilities. There the loop expansion fails. At one loop the loops make the motion faster and so shorten the delays; the two-loop term has the opposite sign, so the net effect there is open. By 9(iv) this changes neither $\theta$ nor $\varphi$ as long as the local speed is changed by a factor between positive bounds. I expect this, and hence no change of the exponents in $d=3$, but I have not shown it.

**The walk of the random field for $\mu_1<0$.** 9(iv) covers a changed local speed, but not the walk (2.20′). To leading order each region follows the solution for the present value of its field (Sec. 2.5(d)). While it waits on a plateau, $g$ rests and the field with it. So the waiting times, which determine $\ln t_*$, are those of (U) with a frozen field, whose variance is $1+4\tau g$ with $g$ on the plateau [argument]. But while a region passes an instability, the walk can decide where it comes to rest.
To estimate this effect I followed the descending branch of (U) quasi-statically (`walking_field.py`): $h$ is lowered in small steps, and each site moves to the first state of rest below its present one. This rule is a simplification of (2.20″), which I have not solved for coupled regions. The random field depends on the $g$ of the site itself in three ways: (1) frozen, variance 1; (2) variance $1+4\tau g$, otherwise frozen (row 6′ of Sec. 2.3); (3) a Gaussian process in $g$ with the covariance $1+4\tau\min(g,g')$, i.e. (2.20′) with $g$ of the realisation in place of the background. (2) and (3) have the same noise at $g=(-r/3)^{1/2}$, where a uniform region becomes unstable; (1) is the field of (2) at $g=0$. Every walk is used together with its mirror image. For each sample I determine the field $h_0$ at which the plateau is lost, i.e. $\langle g\rangle$ falls through 0. $d=3$, $r=-0.65$, lattice constant 1 [N]:

| $\tau$ | $L$ | samples | $h_0$, (2) minus (1): changed variance | $h_0$, (3) minus (2): walk | jump of $\langle g\rangle$ at $h_0$ for (1), (2), (3) |
|---|---|---|---|---|---|
| 0.012 (square well) | 16 | 64 | −0.0037(1) | −0.0022(2) | 1.350(9), 1.351(9), 1.342(8) |
| 0.012 | 32 | 32 | −0.0039(1) | −0.0022(3) | 1.354(15), 1.354(15), 1.354(13) |
| 0.012 | 64 | 12 | −0.0040(2) | −0.0017(5) | 1.360(14), 1.360(14), 1.365(12) |
| 0.048 | 16 | 64 | −0.0155(2) | −0.0089(5) | 1.350(9), 1.339(10), 1.326(8) |
| 0.048 | 32 | 32 | −0.0159(2) | −0.0087(5) | 1.354(15), 1.346(13), 1.342(14) |
| 0.048 | 64 | 12 | −0.0152(5) | −0.0092(6) | 1.360(14), 1.355(13), 1.343(10) |

Both shifts are proportional to $\tau$ and do not depend on $L$ (while $h_0$ itself does: $-0.056$, $-0.035$, $-0.024$ for $L=16$, 32, 64): about $-0.32\,\tau\,\sigma_G$ from the changed variance and $-0.18\,\tau\,\sigma_G$ from the walk with the step used here. They vanish with $g_0$. So under this rule the walk lets the regions stop earlier, as for a single region, but the effect is about 30–40 times smaller, presumably because the walks of neighbouring regions average out. For the square well both together move the branch by $-0.006$ to $-0.007\,\sigma_G$. This is more than a third of $h_c=-0.0158(3)$ at this $r$, so the position of the singularity for the square well has a correction of this size. The jump changes by at most 2 %; a shift of the critical $\mu_1$ is not visible, but I have not measured it separately. (The walk is simulated with steps $|\Delta g|=0.02$. For steps of 0.04, 0.02 and 0.01 its shift is $-0.0016(2)$, $-0.0022(2)$ and $-0.0025(2)$ at $L=16$, $\tau=0.012$; for vanishing step this extrapolates to about $-0.0028$, i.e. $-0.23\,\tau$. Row 5 of Sec. 2.3, which is of the same order in $\tau$ but less singular near an instability, is not included.)
In the functional renormalisation group for random-field hysteresis the walk is a linear cusp in the covariance of the field, $1+4\tau\min(g,g')=1+2\tau(g+g'-|g-g'|)$. The flow has been calculated from initial conditions with such a cusp [C: arXiv:1710.04032]. For $d>5.1$ its amplitude goes to zero. For $d<5.1$ the fixed point has a cusp in any case, because avalanches generate one. So I expect that the walk shifts the singularity and leaves the exponents as they are.

**Late times near and above $d=6$** [argument]. As $v\to0$ the linear law (9.5) takes over, if $\varrho>0$. For $d>6$ the static force at the singularity is $\propto(\langle g\rangle-g_c)^3$, $\Lambda$ stays finite, and the two laws of 9(vii) follow: $\theta=\frac12$, $1/\delta=\frac13$, $\varphi=\frac23$. These are the mean-field exponents of random-field hysteresis with $z=2$ [C: cond-mat/9807336]. All three are seen at late times on the random graph of Test 2, Sec. 9(vii), which has mean-field statics and a response of finite range, but so strong a noise that L1 does not appear at early times [N]. Just below $d=6$, $z=2+O(\epsilon^2)$ [C: cond-mat/9507118], hence $\theta=\frac12-\frac\epsilon4$ and $\varphi=\frac23+\frac\epsilon9$. If regions with two stable states are rare, $\Lambda$ is exponentially small, and the crossover value of $\ln t$ is exponentially large.

So, if $\varrho>0$, L1 is not the asymptotic law in any dimension in which the singularity exists. L2 keeps its form for $d>6$ and close to 6: a straight line in $\ln t$ whose height vanishes and whose width grows as the singularity is approached. Only the exponents of slope and width change.
Whether MCT is right above $d=6$ was left open in arXiv:1401.3253. For (U) it is, up to a value of $\ln t$ that is exponentially large for weak noise. What is special to $d<6$: (U) has no free parameter, so the window of the mean-field laws at the singularity is limited by a number that depends on $d$ only, (10.2). For $d>6$ this window grows without bound when the noise becomes weak.

**Exponents for $d=3,4,5$.** Perturbation theory for the statics of random-field hysteresis is expected to hold down to $d\approx5.1$ and to fail below, where avalanches become relevant [C: arXiv:1710.04032, arXiv:1209.3161]. (Above 5.1 they are irrelevant for the static exponents, but they still produce the friction (9.5).) The values in the first table of Sec. 8 are $\theta=\beta/(\nu z)$, $1/\delta=\beta/(\beta\delta)$ and $\varphi=\nu z/(\beta\delta)$ with the exponents of the simulations in cond-mat/9807336: $\beta/\nu=0.025(20)$, 0.19(5), 0.37(8) and $z=1.7(3)$, 2.0(3), 1.9(3) for $d=3,4,5$ ($z$ from $\sigma\nu z$ and $\sigma\nu$ of that paper, with the errors of both; a direct estimate there for $d=3$ is 1.68(7)). For (U) they are predictions: they combine published exponents of a spin model with the universality argument of Sec. 15. Within the errors they agree with what I find for (U) in $d=3$ (Sec. 12) and in $d=4$ and 5 (below). The authors of cond-mat/9507118 warn that $z$, unlike the static exponents, may depend on details of the dynamics. For (U) and the relaxation of 9(iv) I find the same $z$ within errors in $d=3$ (Sec. 12). For $d=2$ it is debated whether the hysteresis loop has a critical point at all [C: arXiv:1710.04032].

**$d=4$, weak noise: the end of L1** [N] (`branch_nd.py`, `d4_fss.py`, `lattice_nd.py`, `d4_analysis.py`). In $d\ge4$ the shift depends on the lattice constant, because $\langle\delta g^2\rangle$ diverges for $a\to0$; I use $a=2$. *Position.* The largest jump of the quasi-static branch falls as $L^{-0.14}$ at $r=-0.13$ and as $L^{-0.4}$ at $r=-0.12$ for $L=16$ to 32; with $\beta/\nu=0.19(5)$ this gives $r_c=-0.128(3)$. (For $a=4$, $L=12$ to 32, the same analysis gives $r_c=-0.097(2)$.) The systems are too small for a fit with free exponents. At $r=-0.13$ the drift of the relaxation dies out at $h=0$ and grows at $h=-0.0006$, so $h_c=-0.0003(2)$.
*At the singularity* ($r=-0.13$, $h=-0.0003$, 8 samples each):

| $\ell$ | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 16 | 20 | 25 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\langle g\rangle$, $L=64$ | 0.512 | 0.340 | 0.268 | 0.234 | 0.206 | 0.195 | 0.187 | 0.178 | 0.170 | 0.161 | 0.148(6) |
| $\theta_{\rm loc}$, $L=64$ | 1.54 | 1.16 | 0.82 | 0.56 | 0.29 | 0.20 | 0.17 | 0.16(2) | 0.19(3) | 0.24(4) | 0.34(8) |
| $\theta_{\rm loc}$, $L=48$ | 1.54 | 1.16 | 0.82 | 0.56 | 0.29 | 0.20 | 0.16 | 0.14(2) | 0.13(2) | 0.14(3) | 0.17(5) |

($\theta_{\rm loc}=-d\ln(\langle g\rangle-g_c)/d\ln\ell$ with $g_c=-0.03$.) $\langle g\rangle$ is within 20 % of L1 only up to $\ell\approx3$, and the local exponent falls below 1 at $\ell\approx4.5$; (10.2) estimates 5.4 for the end of L1. Then the exponent reaches 0.13–0.2 instead of 2. Within the error of $h_c$ its value is not determined: interpolated between the fields for $L=48$, it falls to 0.05 at $\ell=20$ if $h_c=-0.0001$, and rises from 0.27 at $\ell=12$ to 0.54 at $\ell=20$ if $h_c=-0.0005$ ($g_c=0$ or $-0.06$ instead of $-0.03$ changes it by $+0.03$ or $-0.02$). So the end of L1 is established, since at $\ell=8$ the exponent is below 0.4 for every field from 0 to $-0.0006$, but the published value 0.10(3) of (8.1) is only compatible with these data, not supported by them (with stronger noise it is, see below). Its later growth for $L=64$ means that $h=-0.0003$ is already slightly below $h_c$.
*Below it* the final decay is at first that of mean field: for $|\delta\sigma|\ge0.004\,\sigma_G$ its slope at $g_c$ is $|\delta\sigma|^{1/2}$ within 5 %, as in L2. At $|\delta\sigma|=0.0017$, 0.0007 and 0.0003 it is smaller by 11, 19 and 25 %, and the local exponent of $\ln t_*$ rises from 0.25 to 0.5–0.7 (mean field $\frac16$, expected 1.04(16)). In $d=3$ the slope is already 12 % below $|\delta\sigma|^{1/2}$ at $|\delta\sigma|=0.1\,\sigma_G$. So in $d=4$ the picture is the one of Sec. 12, but it sets in only about 50 times closer to the singularity, and the asymptotic exponents of the final decay are not reached with this lattice constant.

![Fig. 4](figures/fig4.png)

**Fig. 4.** What replaces L1 and L2. (a) Local exponent at the singularity; L1 is the dashed line. $d=3$: $L=512$, $\sigma=-0.016\,\sigma_G$, $g_c=-0.09$. $d=4$: $L=64$, $\sigma=-0.0003\,\sigma_G$, $g_c=-0.03$; this field is slightly below $\sigma_c$, therefore the curve rises at the end. Infinite range: model of Sec. 9(vii), $P=0$ and $P=0.3$. (b) Time at which $\langle g\rangle$ passes $g_c$ ($0$ in $d=3$) against the distance from the singularity. Mean field has the slope $-\frac16$ (black).

**$d=4$ and $5$: the exponents that replace those of L1 and L2** [N] (`lattice_jumps.py`). The critical region is reached at once if the lattice constant $a$ is much larger than $\xi_0$. With $g=a^{-d/6}g'$ (U) becomes the same equation with noise of variance 1 per site, the coupling $J=a^{-(6-d)/3}$ between neighbours, $r'=a^{d/3}r$, $h'=a^{d/2}h$ and $\ell'=a^{-d/12}\ell$. I take $2dJ=1.2$ as in Test 2 of Sec. 9(vii), i.e. $J=0.15$ in $d=4$ ($a=17$) and $J=0.12$ in $d=5$ ($a=580$). On such a lattice L1 ends at once, at $\ell'\approx1$–1.5, and it does not tell where the critical region begins for $a\lesssim\xi_0$ (for $d=4$ see above). The late laws belong to the critical point and should not depend on $a$ [universality]. All numbers of this paragraph are in the primed units.
*Position.* The size dependence of the largest drop of the static branch ($L=16$, 24, 32 in $d=4$; 8, 12, 16 in $d=5$) gives $r_c=-2.74(3)$ and $-2.03(3)$ with the published $\beta/\nu$. This input is not decisive: values of $\beta/\nu$ between 0.05 and 0.5 in $d=4$ would give $r_c$ between $-2.77$ and $-2.70$. The field of the drop moves with $L$. Extrapolated with $L^{-\beta\delta/\nu}$ it gives the field $h_c$ of the singularity. It is higher by 0.001–0.002 than the field of the drop for $L=32$ in $d=4$ and $L=16$ in $d=5$, with an error of 0.001.
*Final states.* On both sides of $h_c$ the final state of the relaxation follows one power law, $\langle g\rangle-g_c=\pm A_\pm|h-h_c|^{1/\delta}$, for $0.01\le|h-h_c|\le0.1$ (Fig. 6a; 8 samples, 4 for $r=-2.00$ and $-2.08$):

| | $r$ | $g_c$ | $1/\delta$ | rms deviation | the same for $1/\delta=\frac13$ | local exponent at $x\approx0.1$, 0.03, 0.014, 0.007 |
|---|---|---|---|---|---|---|
| $d=4$, $L=32$ | −2.65 | −0.73 | 0.131 | 0.005 | 0.16 | 0.110, 0.133, 0.151, 0.172 |
| | −2.70 | −0.77 | 0.114 | 0.002 | 0.18 | 0.103, 0.116, 0.121, 0.129 |
| | −2.75 | −0.82 | 0.099 | 0.001 | 0.20 | 0.096, 0.100, 0.097, 0.083 |
| $d=5$, $L=16$ | −2.00 | −0.27 | 0.193 | 0.003 | 0.09 | 0.175, 0.196, 0.201, 0.184 |
| | −2.04 | −0.33 | 0.172 | 0.001 | 0.10 | 0.164, 0.175, 0.168, 0.151 |
| | −2.08 | −0.39 | 0.150 | 0.003 | 0.12 | 0.153, 0.151, 0.135, 0.119 |

The last column belongs to the difference $\langle g\rangle(h_c+x)-\langle g\rangle(h_c-x)\propto x^{1/\delta}$, which does not contain $g_c$ (`final_states.py`; errors up to 0.008, in the last of the four values 0.013). It tests the position. Without a jump, $r>r_c$, the local exponent must grow for $x\to0$; with a jump, $r<r_c$, it must fall to zero. In $d=4$ it grows at $r=-2.65$ and $-2.70$; at $-2.75$ it is constant and falls a little at the smallest $x$. (At $r=-2.80$ it falls from 0.092 to 0.067, runs of the reviewer with $L=24$, `reviews/review_final_f.md`.) In $d=5$ it grows at $-2.00$, except at the smallest $x$, where the finite size is felt, and falls at $-2.08$. So $r_c$ lies near $-2.75$ and near $-2.04$, in agreement with the values above. Published exponents enter here only through the small shift of $h_c$. (A regular part $2cx$ in the difference, which is needed in $d=3$, see Sec. 12, is not seen here: a fit gives $c=0.01$ and $-0.07$ at $r=-2.75$ and $-2.04$, against 0.8 in $d=3$.)

*At the singularity* $\langle g\rangle-g_c$ is a small power of $\ln t$ over more than a decade in $\ln t$ (Fig. 6b; field of the largest drop of each sample, 8 samples):

| | $\ell$ | 5.5 | 12 | 26 | 57 | 124 |
|---|---|---|---|---|---|---|
| $d=4$, $L=32$, $r=-2.75$ | $\langle g\rangle$ | 1.283 | 1.095 | 0.929 | 0.778 | 0.642 |
| | $\theta_{\rm loc}$ | 0.128 | 0.118 | 0.115 | 0.115 | 0.119 |
| $d=5$, $L=16$, $r=-2.04$ | $\langle g\rangle$ | 1.078 | 0.860 | 0.679 | 0.525 | 0.396 |
| | $\theta_{\rm loc}$ | 0.228 | 0.213 | 0.211 | 0.211 | 0.212 |

L1 would give 2. At the extrapolated field $\theta_{\rm loc}$ falls slowly, from 0.115 to 0.085 in $d=4$ and from 0.21 to 0.15 in $d=5$ between $\ell=13$ and 150, so $h_c$ lies between the two fields. One sample with $L=32$ in $d=5$ at a field in between gives 0.20–0.22 from $\ell=12$ to 260. A change of $g_c$ by 0.1 changes $\theta_{\rm loc}$ by less than 0.01 in $d=4$ and by 0.02–0.03 in $d=5$. On the two sides of $r_c$ it behaves as it must. At $r=-2.70$ in $d=4$ it grows from 0.13 at $\ell=11$ to 0.15 at $\ell=92$ and 0.24 at $\ell=380$. In $d=5$ it is 0.235 to 0.25 at $r=-2.00$ and falls from 0.19 to 0.16 at $r=-2.08$, between $\ell=11$ and 85 (4 samples each).
*Below it*, at $|\delta\sigma|=|h-h_c|\approx0.1$, 0.03 and 0.01, the decays fall on one curve of the form (8.1) (Fig. 6c, d). The exponents are those for which the curves differ least in $\ln\ell$ at equal height, for $-0.8<y<1$ with $y=(\langle g\rangle-g_c)/|\delta\sigma|^{1/\delta}$ and with $g_c$ from the final states:

| | $r$ | $1/\delta$ | $\varphi$ | $\theta=1/(\delta\varphi)$ | standard deviation in $\ln\ell$ |
|---|---|---|---|---|---|
| $d=4$, $L=32$, 8 samples | −2.65 | 0.186 | 0.936 | 0.198 | 0.6 % |
| | −2.70 | 0.144 | 0.972 | 0.148 | 0.2 % |
| | −2.75 | 0.105 | 1.019 | 0.103 | 1.1 % |
| | −2.75, $h_c$ lower by 0.001 | 0.102 | 0.983 | 0.104 | 0.4 % |
| $d=5$, $L=24$, one sample | −2.00 | 0.229 | 0.891 | 0.257 | 0.2 % |
| $d=5$, $L=16$ and 24, 8 and 3 samples | −2.04 | 0.173 | 0.900 | 0.192 | 0.7 % |
| $d=5$, $L=24$, one sample | −2.08 | 0.128 | 0.919 | 0.139 | 1.1 % |
| exponents of mean field, L1 and L2 | all | $\frac13$ | $\frac16$ | 2 | 84–92 % |
| mean-field statics with jumps, Sec. 9(vii) | all | $\frac13$ | $\frac23$ | $\frac12$ | 26–39 % |

This determines $\varphi$: an error of 0.001 in $h_c$ changes it by 0.035, one of 0.05 in $g_c$ by at most 0.01, and it does not depend on the window. In $d=4$ I quote 0.95(7): at the extrapolated $h_c$ the decays give 1.018 below $h_c$ and 0.89 above it (next paragraph), and the two sides agree, at 0.95, only for an $h_c$ lower than the extrapolated one by nearly twice its error. The decays do not determine $1/\delta$ and $\theta$ well. If the window ends at $y=2$, 1 or 0.5, $1/\delta$ is 0.125, 0.105, 0.092 at $r=-2.75$ and 0.197, 0.173, 0.156 at $r=-2.04$, which lies around the values of the final states. (Above $y=1$ the curve with the largest distance lies a little higher. There it is still at short times, $\ell=12$–25 in $d=4$ and 5–14 in $d=5$.) With $1/\delta=\frac13$ and a fitted $\varphi$ the deviation is only 2–3 %. What excludes $1/\delta=\frac13$ are the final states. At $r=-2.70$ a fourth distance, 0.0044, falls on the same curve ($1/\delta=0.131$, $\varphi=0.978$, deviation 0.9 %).
*Above it* (`above_critical.py`; the same 8 samples, $r=-2.75$, $L=32$ in $d=4$ and $r=-2.04$, $L=16$ in $d=5$, at $h-h_c=0.1$, 0.03 and 0.01) the relaxation has the form (8.1) as well, with the same $\varphi$ if $h_c$ is lower than the extrapolated field by about its error in $d=5$ and by nearly twice its error in $d=4$. The next table gives $y$ for the three distances, with $h_c$, $g_c$, $1/\delta$ and $\varphi$ (1.02 and 0.90) as below $h_c$; nothing is fitted to these runs, and the statistical errors are at most 0.01:

| $\lvert\delta\sigma\rvert^\varphi\ell$ | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|
| $d=4$ | 2.75, 2.72, 2.70 | 2.64, 2.63, 2.62 | 2.59, 2.59, 2.59 | 2.58, 2.58, 2.59 |
| $d=5$ | 2.35, 2.33, 2.30 | 2.15, 2.15, 2.13 | 2.06, 2.06, 2.05 | 2.03, 2.04, 2.04 |

(For the largest distance the first three columns are at short times, $\ell=4$–21. For the smallest distance the last entry lies beyond the end of all runs in $d=4$ and of half of them in $d=5$, $\ell=215$–300; there it contains the last value of these runs.) Only the approach to the final state is a test. The limit of $y$ is the same for all distances because $g_c$ and $1/\delta$ come from the same final states, and $y$ varies by only 7 % ($d=4$) and 16 % ($d=5$) in the table. The times at equal $y$, the measure used below $h_c$, are sharper. With the $\varphi$ from below the values of $|\delta\sigma|^\varphi\ell$ at equal $y$ differ by factors of up to 1.43 in $d=4$ and 1.14 in $d=5$ between the largest and the smallest distance. Both sides treated alike, with $g_c$ and $1/\delta$ fitted again for each assumed $h_c$, they give

| | $h_c$ | $\varphi$ above | $\varphi$ below |
|---|---|---|---|
| $d=4$ | extrapolated | 0.89(3) | 1.018(5) |
| | lower by its error, 0.001 | 0.92(3) | 0.985(5) |
| | field of the largest drop, lower by 0.0019 | 0.95(3) | 0.954(4) |
| $d=5$ | extrapolated | 0.85(1) | 0.901(3) |
| | lower by its error, 0.001 | 0.87(1) | 0.872(4) |

With the $\varphi$ found above $h_c$ the times at equal $y$ fall together within about 2 % (standard deviation in $\ln\ell$). The two sides have the same $\varphi$, as (8.1) requires, if $h_c$ lies near the field of the largest drop for these sizes. The common values, 0.95 and 0.87, are within the errors quoted below. $\varphi=\frac16$ and $\frac23$ are excluded on this side too.

The sets of runs together. These are effective exponents, $L\le32$ ($d=4$), $L\le16$–32 ($d=5$); the errors contain the statistics and the changes due to $r$, $h_c$ and $g_c$, not finite-size effects:

| | $\theta$ at the singularity | $1/\delta$ from the final states | $\varphi$ from the decays | $\theta\varphi$ | published: $\theta$, $1/\delta$, $\varphi$ |
|---|---|---|---|---|---|
| $d=4$ | 0.11(2) | 0.10(2) | 0.95(7) | 0.10(2) | 0.10(3), 0.10(3), 1.04(16) |
| $d=5$ | 0.20(3) | 0.17(2) | 0.90(5) | 0.18(3) | 0.20(5), 0.16(5), 0.81(14) |

They fulfil the relation $\theta\varphi=1/\delta$ that follows from (8.1); this is a weak test, because $\theta$, $1/\delta$ and $\varphi$ use the same $h_c$ and $g_c$. At the same field the times of the decays agree within 3 % for all sizes ($L=32$ and, one sample, 64 in $d=4$; $L=16$, 24 and, one sample, 32 in $d=5$).
*What is left of the straight line in $\ln t$.* A large part of the decay is still nearly straight: the slope stays within 15 % of one value over a height of 2.3, 2.0 and 1.9 in $d=4$ and 1.6, 1.3 and 1.2 in $d=5$ for the three distances, during which $\ln t$ grows by a factor of 8 and 5. But this slope is $\propto|\delta\sigma|^{1/\delta+\varphi}$, $1/\delta+\varphi\approx1.1$, instead of $|\sigma|^{1/2}$, and the height shrinks only slowly.
*Another lattice constant.* For $a=8$ in $d=4$ ($J=0.25$, $L=24$, 4 samples each at $r=-1.15$, $-1.19$ and $-1.23$; interpolation between the values of $r_c$ for $a=2$, 4 and 17 gives $-1.22(3)$) $\theta_{\rm loc}$ at the critical field of each sample is 0.13, 0.10 and 0.08 for $\ell=10$ to 50 ($g_c=-0.25$; 0.02 more or less for $g_c=-0.1$ or $-0.4$). This is the same kind of small power. The decays below the singularity do not collapse there for $|\delta\sigma|\ge0.003$: with weaker noise the critical region begins closer to the singularity, as for $a=2$.
*What this does not show.* These are effective exponents. In units of $\sigma_G$ the distances are $3\cdot10^{-5}$ to $3\cdot10^{-4}$ in $d=4$ and $10^{-9}$ to $10^{-8}$ in $d=5$. That the same laws hold for weak noise at late times rests on universality. (9.5) was not tested separately.

![Fig. 6](figures/fig6.png)

**Fig. 6.** (U) in $d=4$ ($r=-2.75$) and $d=5$ ($r=-2.04$) with a large lattice constant. (a) Final state above and below the critical field; lines: one exponent for both sides, 0.099 and 0.172. (b) Relaxation at the critical field; grey lines: powers $-0.11$ and $-0.20$ of $\ell$. (c), (d) Decays below it in the variables of (8.1), with $1/\delta$ of the final states, 0.099 and 0.172, and $\varphi=1.02$ and 0.90. At the upper end the curve with the largest distance is still at short times. $L=32$ in $d=4$; in $d=5$ $L=16$, and $L=24$ for the two smaller distances in (d).

## 14. What this means for a fluid
$\ln t=\ell_0\ell$ is counted from the microscopic time. For the square-well A₃ point $\ell_0\approx3.5$ (Sec. 6; an order of magnitude, since $g_0=1.24$ is not small). The times are those of (E) with its full memory kernel at this coupling (see below); those of (U) are given for comparison.

| event | $\ell$, (E) | $\ln t$ | decades | $\ell$, (U) |
|---|---|---|---|---|
| $\mu_1=0$: L1 ends ($\langle g\rangle$ is 20 % below mean field) | 4.7 | 16 | 7 | 3.7 |
| $\mu_1=0$: widest window of L2 (at $\sigma\approx-0.5\,\sigma_G$) | 1.8 | 6 | 2.7 | 1.5 |
| $\mu_1=0$, $\sigma=0$: relaxation ends (within $0.01\,g_0$) | 7.0 | 25 | 11 | 5.6 |
| $\mu_1=-0.65\,\mu_3g_0^2$, $\sigma=-0.2$ and $-0.12\,\sigma_G$: $\langle g\rangle=0$ is reached | 6.0; 7.8 | 21; 27 | 9; 12 | 5.0; 6.8 |
| the same: width of the straight part of the decay | 1.9; 2.7 | 7; 9 | 2.9; 4.1 | 2.1; 2.9 |

**(E) with its full memory kernel at this coupling** (`full_e.py`). (U) keeps only the leading term of $J$. For the square well the next term is not small (0.4 in the table of Sec. 5). I therefore solved (E) itself at $\mu_3g_0=0.1345$, $\ell_0=3.50$, with the complete memory integral, and (U) with the same noise ($L=32$; $r=0$: lattice constant 0.5, 12 samples; $r=-0.65$: lattice constant 1, 8 samples). The unit of time $t_0$ of (E) is fixed by the first two terms of the critical decay in mean field, $\mu_3g=4\zeta(2)/x^2+24\zeta(3)\ln x/x^3$, $x=\ln(t/t_0)$. Each entry gives (E) / (U):

| $r$ | $h$ | $\ell$ at $\langle g\rangle=0$ | slope there | interval of $\ell$ in which the slope stays within 20 % of it | final $\langle g\rangle$ |
|---|---|---|---|---|---|
| 0 | −1 | 3.67 / 2.81 | 0.987 / 0.996 | 1.73 / 1.41 | −0.977 / −0.977 |
| 0 | −0.5 | 4.07 / 3.14 | 0.691 / 0.702 | 1.79 / 1.49 | −0.755 / −0.755 |
| 0 | −0.2 | 4.65 / 3.62 | 0.427 / 0.440 | 1.69 / 1.47 | −0.508 / −0.508 |
| 0 | −0.05 | 5.53 / 4.38 | 0.199 / 0.213 | 0.89 / 0.89 | −0.197 / −0.197 |
| 0 | −0.01 | 6.41 / 5.12 | 0.075 / 0.088 | 0.38 / 0.36 | −0.042 / −0.042 |
| −0.65 | −0.2 | 6.00 / 4.98 | 0.452 / 0.420 | 1.89 / 2.07 | −0.892 / −0.892 |
| −0.65 | −0.12 | 7.77 / 6.77 | 0.289 / 0.272 | 2.68 / 2.85 | −0.839 / −0.839 |
| −0.65 | −0.08 | 10.86 / 9.97 | 0.159 / 0.150 | 4.66 / 5.00 | −0.807 / −0.807 |
| −0.65 | −0.055 | 16.33 / 15.61 | 0.085 / 0.082 | 7.09 / 7.51 | −0.769 / −0.769 |

(The 20 % refer to the slope at $\langle g\rangle=0$ here and in the first table, but to the largest slope in Sec. 12, which gives smaller widths for the same runs.) At $r=h=0$ $\langle g\rangle$ falls 20 % below the mean-field solution of the same equation at $\ell=4.7$ / 3.7 and reaches its final value 0 within 0.01 at $\ell=7.0$ / 5.6. At $r=-0.65$, $h=-0.016$ both run along the same slowly sinking plateau from $\ell=6$ to the end at $\ell=40$, with a difference of at most 0.004.
So at this coupling the picture found from (U) holds for (E): the same final states, a window of L2 that closes for $\sigma\to0$ at $\mu_1=0$, the same plateau and the same final decay at the shifted singularity. The main effect of the full kernel is a delay of 0.7 to 1.3 $\ell_0$, one to two decades. It exists already in mean field.

* A decay that is logarithmic over 2.5 to 4 decades has been seen in simulations of a square-well fluid (arXiv:cond-mat/0304192). It cannot be compared directly with these numbers: the state point lies near an A₄ singularity, where $\mu_3=0$ and (E) needs a further term.
* The drift at the singularity is too small to be seen, and the strong growth of $\ln t_*$ sets in beyond $\ell\approx10$, i.e. 15 decades, which no experiment reaches.
* A test must first locate the singularity. With the derivatives of Sec. 6, extrapolated linearly, $\mu_1=-0.65\,\mu_3g_0^2$, $\sigma\approx\sigma_c$ is reached at a density 7 % lower and an attraction $u_0/k_BT$ 40 % stronger than at the A₃ point of MCT, the row with $\sigma=-0.12\,\sigma_G$ at $-13$ % and $+61$ % (`a3_scales.py`). In addition there is the shift of $\sigma$ from the terms that are dropped in (E); the one estimated in Sec. 5 is between $-0.13$ and $-0.44\,\sigma_G$ for two choices of the cutoff.
* On the path $\mu_1=0$, $|\sigma|=0.1\,\sigma_G$ corresponds to a density change of about 5 % together with a change of the attraction by 20 % in the opposite direction. Closer to the singularity than this, the final plateau varies linearly with $\sigma$ instead of as $\sigma^{1/3}$, and the logarithmic window becomes *narrower* on approaching the point where mean field has its singularity.

## 15. Level of control of part (b)
* **Proved for (U):** Sec. 9(i)–(vi). For $\mu_1\ge0$ the final plateau is Lipschitz continuous in $\sigma$, and the approach to it is faster than any power of $\ln t$; on a lattice of any dimension, and for $d\le3$ also in the continuum limit. So both logarithmic laws are cut off at $\mu_1=0$, for any strength of the noise. These statements concern the old position of the singularity.
* **Controlled expansions of (U):** Sec. 10, to first order in $(\sigma_G/|\sigma|)^{(6-d)/3}$; (13.1), to first order in $6-d$ and for $v\gg\Lambda$.
* **Argument, not proof:** the linear law (9.5) and its consequences for $d$ near and above 6. The law follows from the delay of the jumping regions. It is confirmed, with no fitted number, for the infinite-range model, including the logarithm that it has there. In a simulation of (U) on random graphs, which have mean-field statics and a response of finite range, the mean delay tends to a constant for $v\to0$, $F_s/v$ is constant within 5 % while $v$ falls by a factor of 13, and the decay laws with $\theta=\frac12$, $1/\delta=\frac13$, $\varphi=\frac23$ are seen. In $d=3$ a simulation of (U) with a slowly falling field confirms it away from the singularity: at $r=-0.4$ and $-0.5$ $F_s=\Lambda v+c_1v^2$, with a $\Lambda$ that is nearly the same for $L=64$ and 128, while $\Lambda=0$ without jumps. At fixed $h$ it is confirmed at $r=-0.5$, $h=-0.02$ ($L=128$): after the falling field has been stopped, $F_s/v$ is the same as at constant rate at the same $\langle g\rangle$ and $v$, within 8 %, and within 18 % the same as at a speed four times smaller, until the last stage of the relaxation, where it becomes larger, by about 50 % at $v=7\cdot10^{-4}$. At $r=-0.4$ $F_s/v$ is 1.5 times larger at fixed $h$, because about half of the motion follows a falling field within about one $\ell_0$, and this part is missing when the field is held. At the shifted singularity $\Lambda$ grows, as (8.1) requires (Sec. 9(vii)). In $d=4$ and 5 the law (9.5) was not tested separately, and (U) itself was not simulated in $d\ge6$. That the density of jumps is positive in every dimension is an estimate, and so is the end of L1 in (10.2).
* **Approximation, confirmed by simulation:** (11.1).
* **Numerical, $d=3$:** the table of Sec. 11; $r_c$, $h_c$, relaxation curves and effective exponents of Sec. 12, for systems up to $L=512$. The scaling function of (8.1) is tested only for $\sigma<\sigma_c$, with $1/\delta$ set to 0 (the final states on both sides of $\sigma_c$ give 0.015(15)), and the finite size may change $\ell_*$ by about 15 % at the field closest to $h_c$. $d=4$, lattice constant $2\,\xi_0$: end of L1 and the slow drift that follows it, for $L\le64$.
* **Numerical, $d=4$ and 5, lattice constant $\gg\xi_0$:** the exponents $\theta$, $1/\delta$ and $\varphi$ in place of those of L1 and L2, each from a separate set of runs at or below $\sigma_c$ (and $1/\delta$ from the final states on both sides), for distances from the singularity between 0.1 and 0.01 of the noise per site, with $L=32$ in $d=4$ and $L=16$ to 32 in $d=5$ (Sec. 13). Above $\sigma_c$, with $L=32$ and 16, the time scale has the same exponent if $\sigma_c$ is lower than the extrapolated value by nearly twice ($d=4$) or about once ($d=5$) its error. The position $r_c$ was found with the published $\beta/\nu$; the local exponent of the final states gives the same position without it. For $a\lesssim\xi_0$ the exponents are expected, by universality, at late times.
* **Conjectured:** the scaling form (8.1) and its asymptotic exponents, first table of Sec. 8. What is measured are effective exponents over one or two decades of $|\delta\sigma|$. The final states of (U) are exactly those of the random-field hysteresis problem (9(i)). That the published exponents of the spin model apply is an assumption of universality. In $d=3$ it is consistent with the size dependence of $J$, the constant height of the final decay and the final states on both sides of the singularity, the durations of avalanches and the growth of $\ln t_*$; the drift at the singularity is compatible with it, but depends on the exact value of $h_c$. In $d=4$ and 5 the exponents (two of the three are independent) agree with the published ones within the errors. For the dynamic exponent only the bound 9(iv) is proved.
* **Relation of (U) to (E):** leading order for $g_0\to0$ at fixed $r,h,\ell$. The full-memory model extrapolated to $g_0=0$ agrees with (U) at $r=0$ and near the shifted singularity (Sec. 4). (E) with its full memory kernel, solved at the value of $\mu_3g_0$ of the square well, shows the same picture as (U), at times that are later by about one $\ell_0$ (Sec. 14) [N].
* **Loops without insertion**: in the static equation they are of relative order $g_0$ for $\mu_1\ge0$. For $\mu_1<0$ they are larger close to local instabilities, at face value of order $(g_0\mathcal T/\Delta\sigma^2)^{1/2}$ (Sec. 2.5). They shift $\sigma_c$ and $\mu_{1,c}$, but vanish for $g_0\to0$. In the dynamics their leading effect is a slow random walk of the random field, (2.20′), which is not contained in (U); with it the two-time form (2.20″) has to be used. It weakens the memory term by a relative amount that vanishes as $(\mu_3g_0)^{1/2}$ in $d=3$ (1–2 % for the square well), (2.17); two loops, calculated for uniform $g$, give about 0.1 %. For $\mu_1\ge0$ this affects none of the conclusions. For $\mu_1<0$ the walk changes the state in which single regions come to rest. In a simulation with a simplified rule (Sec. 13) the branch moves by about $-0.2\,\tau\,\sigma_G$ because of the walk and by $-0.32\,\tau\,\sigma_G$ because of the changed variance of the field, together $-0.006$ to $-0.007\,\sigma_G$ for the square well. At the shifted singularity in $d=3$ the change of the memory term stays small except close to local instabilities. I expect no change of $\varphi$ and $\theta$ (Sec. 13; an argument supported by the literature on random-field hysteresis, not a proof). For more loops see *What is neglected* in Sec. 2.5.
* **Activated jumps are not in (E).** Within the closure the barrier for a local rearrangement at distance $\epsilon\,\sigma_G$ from its instability is $O(1)\,\epsilon^{3/2}$ in units in which the temperature is $\hat T=\mu_3g_0^2\mathcal T/\Delta\sigma^2$ (0.0016 for the square well). Jumps with $\epsilon\lesssim(\hat T\ln t)^{2/3}$ are
  possible, i.e. $\epsilon\lesssim0.1$ at $\ln t=20$. For the square well the last two rows of the table in Sec. 8 are therefore cut off at $|\sigma-\sigma_c|\approx0.1\,\sigma_G$, which is reached at $\sigma=-0.12\,\sigma_G$, $\ell_*=6.8$. For $\mu_1\ge0$ $H$ is convex, there are no barriers, and the conclusions of Sec. 11 are not affected. At the shifted singularity activation matters once $(\hat T\ln t)^{2/3}$ exceeds the distance to it. In the limit $g_0\to0$ at fixed $\ell$ this does not happen, because
  $\hat T\ell_0\sim g_0^{3/2}$. At still longer times the system would approach the equilibrium states of $H$, with $\ln t\sim\xi^{1.48}$ in $d=3$ [C: exponent from arXiv:1304.0318], and the singularity would move to the equilibrium critical point of the random-field problem. The walk (2.20′) has a similar effect: during a favourable stretch of time a region can pass that would rest with the average field. In a direct solution of (2.20″) for one region at a distance of $0.05$–$0.1\,\sigma_G$ from its instability, with a walk of variance 0.05–0.2 per unit of $g$, 1–6 % of the pairs of times had passed at some shorter time, and most of these came back (`two_time_field.py`). For coupled regions I have not calculated it.
* **Not decided:** the behaviour of a fluid with $g_0\approx1$, such as the square well in $d=3$, beyond the order of magnitude; the asymptotic exponents from (U) itself; effects beyond [H1]–[H4]; $d\le2$ for $\mu_1<0$.

## 16. The gap to a full answer
A full answer would be a complete and controlled answer to (a) and (b). Reached is this: (E) to leading order in $g_0$ under [H1]–[H4]; and for the scaled equation (U) an answer to (b), by proof for $\mu_1\ge0$ (both laws are cut off; on a lattice, and in the continuum limit for $d\le3$) and by simulation at the shifted singularity, in $d=3$ and, with strong noise, in $d=4$ and 5. The asymptotic exponents rest on universality. The missing steps that I know of, in the order of the derivation:

| | missing | what there is instead | what would close it |
|---|---|---|---|
| 1 | proof that corrections to the MCT closure of the hard modes [H1] do not change the form of (E) | an argument (Sec. 7, item 3). For A₂ and a uniform $g$ the corresponding statement at second order is known to all orders of the loop expansion (arXiv:0903.4619) | the analysis of arXiv:0903.4619 at $\lambda=1$, with the static cubic term and for a $g$ that varies slowly in space |
| 2 | the frozen field as a sum of enumerated diagrams of arXiv:0705.3645 | the density part of its strength from density conservation, (2.5), the hard part from sampling noise, (2.4). The terms beyond the diagrams written by LJS are identified for one and for two hard lines, (2.9), (2.10). The negative class of arXiv:1305.4136 is not matched with those that must compensate it (Sec. 2.4(iv)) | the enumeration at second order in the soft density, for ladders |
| 3 | $\Delta\sigma^2$ without the Gaussian assumption [H3]; for Newtonian dynamics also the part of the energy fluctuations (Sec. 2.2) | an estimate. The term that needs [H3] is 4 % of $\Delta\sigma^2$ at the square-well A₃ point, but 75 % for hard spheres at A₂. The lower bound (2.7) does not need [H3], but it needs the true $f_0$; with that of MCT it lies 8 % above the estimate at A₃, i.e. the estimate violates it slightly | the covariance of the hard modes' overlaps in finite regions, from a simulation |
| 4 | loops without frozen insertion in the dynamics [H4]: the limit of many time steps $N$; more than three loops at speeds $y\approx1$; a $g$ that varies in space; loops with vertices $\mu_3$ beyond two loops and three time steps | (2.22) at fixed $N$ for fast motion. Its proof is not uniform in $N$: every time step has its own soft mode, and the constants in (2.22) are sums over steps for which I have no bound. Numbers for uniform $g$: one loop agrees with its limit, $F_2\to22$; $F_3$ up to $N=12$ ($N=6$ at $y=1$, $N=8$ at $y=2$), limit unknown | a bound on $F_L$ that does not depend on $N$, also for a $g$ that varies in space |
| 5 | the same where a region at rest starts to move next to others, and for $\mu_1<0$ while regions pass an instability | two loops for two coupled sites and up to eight steps; (2.20″) solved for a single region; for coupled regions a simplified rule (Sec. 13) | a bound on the loops for a region that starts to move; the solution of (2.20″) for coupled regions |
| 6 | the position of the shifted singularity in terms of $S_k$, with the terms that (E) does not contain | an estimate for one of them, the random mass: it shifts $\sigma$ by $-0.13$ and $-0.44\,\sigma_G$ for two cutoffs (Sec. 5). For the walk (2.20′) and the changed variance of the field a simulation with a simplified rule gives $-0.006$ to $-0.007\,\sigma_G$ for the square well (Sec. 13). The shift of $\mu_1$ is not estimated | the averages of these terms with their full dependence on the wave number |
| 7 | that these terms and the walk (2.20′) leave the exponents unchanged for $g_0>0$ | near $d=6$ the terms are irrelevant by power counting, except for the ladder loops in the dynamics, which change (13.1) at very large $\xi$ (one-loop estimate, Sec. 13). In $d=3$ an assumption of universality (Secs. 5, 13) | a simulation of (E) with these terms, or of (2.20″), near the shifted singularity |
| 8 | the order of the limits $g_0\to0$ and $t\to\infty$ | (U) is the limit $g_0\to0$ at fixed $\ln t/\ell_0$. At fixed $g_0>0$ activated jumps, which (E) does not contain, take over close to the shifted singularity at long times (Sec. 15). There the laws of Sec. 8 hold at intermediate times only | a theory of the crossover to activated dynamics |
| 9 | quantitative control for a fluid | $g_0\approx1.24$ for the square well in $d=3$: orders of magnitude only | for this fluid the terms dropped in (E), last table of Sec. 5; for a test of the theory a model with $g_0\ll1$, e.g. with a long range of a single ladder rung (Sec. 5) |
| 10 | proof that (U) has a singularity at some $\mu_1<0$, and that L1 and L2 are absent there | simulations in $d=3$, 4 and 5 (Secs. 12, 13) | given the singularity: for L1, that $\langle g\rangle-g_c$ decays more slowly than $\ln^{-2}t$ at $\sigma_c$; for L2, that the slope of the decay at $g_c$ vanishes faster than $\lvert\delta\sigma\rvert^{1/2}$ |
| 11 | the asymptotic exponents of (U) | effective exponents over one to two decades of $\lvert\delta\sigma\rvert$. They agree with those published for random-field hysteresis; that (U) belongs to this class also in its dynamics is an assumption. For $\sigma>\sigma_c$ the relaxation was studied in $d=4$ and 5 only | larger systems, or a renormalisation group for (U) with jumps |
| 12 | the late laws for weak noise in $d=4$ and 5 | $d=4$, $a=2\,\xi_0$: the end of L1, and a slow drift whose exponent is not determined. The late laws, with effective exponents, are seen for $a\gg\xi_0$ only. $d=5$, $a\lesssim\xi_0$: no simulation | larger systems, in $d=4$ more than $64^4$ sites |
| 13 | the friction law (9.5), and with it the laws for $d$ near and above 6 | an argument, confirmed for infinite range (with the logarithm that it has there), on random graphs and in $d=3$ away from the singularity; not tested separately in $d=4$ and 5. That the density of jumps $\varrho$ is positive in every dimension is an estimate | a derivation of (9.5) with a proof that $\varrho>0$ and that the mean delay stays finite for $v\to0$ when the response has a finite range; a simulation in $d\ge6$ |
| 14 | $d\le2$ for $\mu_1<0$ | nothing. In $d=2$ it is debated whether random-field hysteresis has a critical point (arXiv:1710.04032) | simulations of (U) in $d=1$ and 2 |

[H2] has no row, because it is exact for $q\to0$; its corrections count as a $q$-dependence of the noise (last table of Sec. 5).

If the argument for gap 1 failed, (E) could contain another term of the same order. Gap 3 changes neither the form of (E) nor $d_c=6$, as long as the insertion is frozen and has a finite strength at $q\to0$. For gap 2 this holds if, in addition, the insertion acts as a shift of $\sigma$, so that rows 1 and 2 of Sec. 2.3 cancel at $\lambda=1$. Under [H1] and [H2] it does. The enumeration would have to confirm exactly this.

Gaps 4 and 5 concern terms that vanish with $g_0$ at a fixed distance from the singularity (fixed $r$, $h$, $\ell$) wherever they have been calculated, with one exception: at a region at rest next to a moving one the two-loop term is large until the region itself moves, $\Delta\ln t\approx1$ (Sec. 2.5(e)). Close to the singularity the loops can grow (gap 7). Gaps 6–9 concern the step from (U) to (E) at $g_0>0$ and to a fluid, gaps 10–14 (U) itself, outside what is proved or simulated. None of them affects the results for (U) in the range simulated.

---
# Appendix A. Loops without frozen insertion in the dynamics (Sec. 2.5)

### A.1 Spectrum of $W_\varphi$ and soft modes (`dyn_loops_spectrum.py`, `dyn_loops_soft.py`)
*Notation.* Times $t_0<\dots<t_N$, replicas $x_0$, $x_j$ and $k=-1$ copies $Q_j$; $\phi_{ij}=\varphi(t_i,t_j)$ for $i>j$, an arbitrary two-time function; $p_j=\phi_{j,j-1}$. $(\psi,\psi')$ is the sum of $\psi_{ab}\psi'_{ab}$ over the pairs of replicas. $\mathcal K$ is the space of two-time functions, i.e. of fields $\eta_{ab}=\eta(t_a,t_b)$ with the same rule for the copies as for $g$.

*Spectrum* [D]. The eigenvalues of $W_\varphi$ on fields with equal row sums are 0 and
$$m_{ij}=2\phi_{i,j-1}-p_i-p_j,\qquad1\le j<i\le N. \tag{A.1}$$
*Proof.* A field with equal row sums is mapped on one with zero row sums, so it suffices to look at the latter. Let $G$ be a group of equivalent replicas that is 0 in number, with mutual overlap $p$ and overlap $q_b$ with the replica $b\notin G$. By the definition of $W_\varphi$ the sums $S_b=\sum_{c\in G}\psi_{cb}$, $b\notin G$, are mapped among themselves, $S\mapsto M_GS$, with
$$(M_Gf)_b=\sum_{c\ne b}\varphi_{bc}f_c+(2q_b-p)f_b-q_b\sum_cf_c\qquad(b,c\notin G).$$
If $S=0$, the part of $\psi$ outside $G$ has zero row sums and is mapped by the operator $W_\varphi$ of the remaining replicas. If this part vanishes too, every function $b\mapsto\psi_{\alpha b}$ with $\alpha\in G$ is mapped by the same $M_G$; and fields inside $G$ are annihilated. So the spectrum consists of 0, of the spectrum without $G$, and of that of $M_G$. The same reduction works for $M_G$: a group $H$ of equivalent replicas that is 0 in number, with mutual overlap $p'$ and overlap $q_H$ with $G$, gives the eigenvalue $2q_H-p-p'$ (for $\sum_{c\in H}f_c$, and for functions on $H$ whose sum is zero), and can then be left out. Take for $G$ the last replica $x_N$ with its copies $Q_N$, and for $H$ one after the other $\{x_0,Q_1\},\{x_1,Q_2\},\dots,\{x_{N-2},Q_{N-1}\}$. They give $m_{N1},\dots,m_{N,N-1}$. The replica $x_{N-1}$ is left, on which $M_G=2p_N-p_N-p_N=0$. The other $m_{ij}$ follow by induction on $N$. ∎

For $\varphi=-v\ln|t-t'|$ and steps of any lengths $\delta_i$, $m_{ij}\le-2v\ln[(\delta_i+\delta_j)/(\delta_i\delta_j)^{1/2}]\le-2v\ln2$.

*Null space* [D]. Let all $m_{ij}\ne0$.
1. *Two-time functions.* $W_\varphi$ maps $\mathcal K$ on itself. The sum of an $\eta\in\mathcal K$ over one of its replicas is zero, and products of two-time functions are again two-time functions; hence $(\eta,\eta')=0$ in $\mathcal K$. $W_\varphi\eta$ vanishes for every single step $(t_j,t_{j-1})$. For the other pairs $W_\varphi D=0$ can be solved for $D$, starting from arbitrary values at the single steps. This gives $N$ null fields, with $D_j(i,i-1)=\delta_{ij}$ and
$$(2\phi_{ab}-p_a-p_{b+1})\,D_j(a,b)=\sum_{c=b+1}^{a-1}\big\{(\phi_{c+1,b}-\phi_{cb})\,D_j(a,c)+(\phi_{a,c-1}-\phi_{ac})\,D_j(c,b)\big\}. \tag{A.2}$$
   $\sum_jD_j=1$. For $\phi_{ij}=-H_{i-j-1}$ ($H$: harmonic numbers), which takes the place of $-\ln(t_i-t_j)$ on the uniform lattice ($J=-\sum_{k<i-j}k^{-2}\to-\zeta(2)$), $D_j(a,b)=1/(a-b)$ for $b<j\le a$.
2. *Dual fields.* Consider the fields that depend only on the kinds of their two replicas. By the proof above the eigenvalue 0 has there the multiplicity $2N$ (two for one step, and two more for each further step). $W_\varphi$ is symmetric with respect to $(\cdot,\cdot)$, which is nondegenerate on its generalized null space. The $D_j$ span an $N$-dimensional subspace on which the form vanishes. So there are dual fields $E_i$ in this null space with $(D_j,E_i)=\delta_{ij}$. Since $(D_j,W_\varphi\psi)=0$, $W_\varphi$ maps the null space into the span of the $D_j$:
$$W_\varphi E_i=4\sum_j\Phi_{ij}D_j,\qquad4\,\Phi_{ij}=(E_i,W_\varphi E_j),\qquad W_\varphi^2=0 .$$
3. *All other fields* are not symmetric in the copies of one or two steps, $\sum_\alpha\psi_{\alpha b}=0$ for $\alpha\in Q_j$. If it is one step, $b\mapsto\psi_{\alpha b}$ is mapped by $M_G$ with $Q_j$ in place of $G$. The groups later and earlier than step $j$ can be removed as above; $x_{j-1}$ and $x_j$ are left, and on them the operator is the zero matrix. If it is two steps, $\psi$ is an eigenfield with $m_{ij}$, or with 0 if both are the same. So here the null space has no fields with $W_\varphi\psi\ne0$.

On the null space $(\chi^{-1}-W_\varphi)^{-1}=\chi+\chi^2W_\varphi$. This gives the double pole (2.20) and shows that it is the only one. ∎

*Two consequences.* $W_\varphi$ maps $\mathcal K$ onto the functions that vanish at all single steps, and $(W_\varphi\eta,E_i)=(\eta,W_\varphi E_i)=0$. Therefore $(\eta,E_i)=\eta(t_i,t_{i-1})$ for every two-time function $\eta$, whatever the background $\varphi$ to which $E_i$ belongs. With $\eta=1$ it follows that all row sums of $E_i$ are 2, and from this that $\varphi\to\varphi+c$ changes $\Phi_{ij}$ to $\Phi_{ij}+c$.

*Recursion for $\Phi$.* Let $R_i(m,k)=E_i(x_m,x_k)-E_i(x_m,Q_k)$ for $m<k\le i$. The difference of the equations $W_\varphi E_i=4\sum_j\Phi_{ij}D_j$ for the pairs $(x_m,x_k)$ and $(x_m,Q_k)$, on which every $D_j$ takes the same value, is closed:
$$\begin{aligned}(2\phi_{km}-p_k-p_{m+1})\,R_i(m,k)={}&2\phi_{km}\,r_k-\sum_{l=m+1}^{k-1}\phi_{lm}R_i(l,k)+\sum_{l=m+2}^{k-1}\phi_{lm}R_i(l-1,k)\\&-\sum_{l=k+1}^{i}\big\{\phi_{lm}[R_i(k,l)-R_i(k-1,l)]+(\phi_{lk}-\phi_{l,k-1})R_i(m,l)\big\}\qquad(k>m+1),\end{aligned} \tag{A.3}$$
$r_k=R_i(k-1,k)$ for $k<i$, $r_i=1$, and $\sum_{k=m+1}^iR_i(m,k)=2$ fixes $R_i(m,m+1)$. The equation for the pair $(x_{j-1},x_j)$ then gives
$$\Phi_{ii}=p_i,\qquad4\Phi_{ij}=p_jR_i(j-1,j)+\sum_{k=j+1}^i\big[\phi_{k,j-1}R_i(j,k)+\phi_{kj}R_i(j-1,k)\big]\quad(i>j). \tag{A.4}$$
For two steps with overlaps $p_1,p_2$ and $q=\phi_{20}$: $\Phi_{12}=(q^2-p_1p_2)/(2q-p_1-p_2)$. In deriving (A.3) I used that for $k<i$ $E_i$ takes the same value on $x_{k-1}$ and $Q_k$ if they are paired with a later time. (For $k\ge i$ this is false.) *Proof* (by the reviewer, `reviews/review_final_a.md`; I have checked the steps). Let $i>1$, $H=\{x_0,Q_1\}$ and $S(b)=E_i(x_0,b)-E_i(Q_1,b)$, the sum of $E_i(\cdot,b)$ over $H$. Since $W_\varphi E_i$ lies in the span of the $D_j$, whose sums over $H$ vanish, $M_HS=0$. If the groups $\{x_l,Q_l\}$, $l\ge2$, are removed one after the other, $x_1$ is left. So the kernel of $M_H$ has one dimension, and its vector is not zero at $x_1$. Now use $(\eta,E_i)=\eta(t_i,t_{i-1})$ for an $\eta$ that is 1 for the one pair of times $(t_l,t_0)$ and 0 otherwise. For $l\ge2$ it gives $S(x_l)=S(Q_l)$, for $l=1$ $S(x_1)-A=0$ with $A=E_i(x_0,Q_1)-E_i(Q_1,Q_1)$. All row sums of $E_i$ are 2, so the sum of the row sums over $H$ is zero, which means $S(x_1)=2A$. Together $S(x_1)=0$, hence $S=0$. So $H$ can be left out, and the argument is repeated for the chain that starts at $x_1$, up to $k=i-1$. ∎

*Checks in rational arithmetic, arbitrary $\phi_{ij}$* (`dyn_loops_spectrum.py`, $N\le8$; `dyn_loops_soft.py exact`, $N\le4$). The decomposition into fields with different symmetry reproduces the characteristic polynomial of the full matrix for $k=3$ and 4 copies. For $k=-1$: eigenvalues, multiplicities, dimensions of the kernels of $W_\varphi$, $W_\varphi^2$ and $W_\varphi^3$; the dual fields and their two properties; $\Phi$ from linear algebra is equal to that of the recursion.

The loop at large $y$ is $F=-C\,y$ with
$$C=4\sum_{ij}\Phi_{ij}\,J[D_i,D_j](t_N,t_0). \tag{A.5}$$

### A.2 The constant $C$
| times | $C$ from (A.5) | slope of the directly calculated loop |
|---|---|---|
| uniform, $N=2,3,4,6,8$, $-\ln t$ | 1.000000 1.523148 1.877894 2.358475 2.686137 | 1.000000 1.523148 1.877893 2.358474 2.686139 |
| uniform, $N=2,3,4,6$, arbitrary $g$ | 1.440556 1.988495 2.934600 2.857435 | 1.440557 1.988496 2.934603 2.857434 |
| logarithmic grid of `dyn_loops_log.py`, range 6, spacing $\frac12,\frac14,\frac18$ | 7.0787 7.3957 7.3761 | 7.078 7.393 7.369 |
| the same, range 8 | 7.1410 7.4858 7.4775 | 7.142 7.484 7.477 |

For the uniform lattice and $-\ln t$, $C_N=3.428$, 4.095, 4.678, 5.169, 5.564, 5.870, 6.090 for $N=16$, 32, 64, 128, 256, 512, 1000. Fits with corrections $(\ln^kN)/N$, $k\le3$, and $1/N^2$ give 6.580 for $N\to\infty$; (2.21) gives $4\zeta(2)=6.5797$. On the logarithmic grid the error decreases as slowly as $h\ln^2h$ with the spacing $h$. A direct fit of the slope on such grids is therefore misleading; an earlier version of this text had $C=7.1(2)$.

### A.3 The table of $\kappa(y)$ (`dyn_loops_soft.py kappa`)
Let $L_B(z)=\sum_mf_mz^m/m!$ for $F(-y)=\sum_mf_my^m$ (Borel transform), so that $F(y)=\int_0^\infty e^{-s}L_B(-sy)\,ds$. The function $2-L_B(-x)$ is known from the exact series for $x\le1.5$ (0.3877, 1.4546, 3.143(3) at $x=0.5$, 1, 1.5). For $x\to\infty$ its slope is $4\zeta(2)$. In between I extrapolate two sets of data: four logarithmic grids, with corrections $h\ln^2h$, $h\ln h$, $h$, and the uniform lattice with $N=24$–96. They give 5.36(2), 10.8(1), 17.0(3), 29.3(6), 41.8(9), 67(2), 93(2) at $x=2$, 3, 4, 6, 8, 12, 16. The errors change $\kappa$ by at most 2 %. The reviewer's own solver ($N=256$, extrapolated) gives $\kappa=0.971$, 0.918, 0.853, 0.736, 0.554, 0.360, 0.210, 0.114, 0.060 for the values of $y$ in Sec. 2.5.

### A.4 Slopes that change, and two loops
*One loop.* $-\partial_\ell g=(1+\ell/\ell_0)^{-3}$, $\chi=\ell_0$, taken at $\ell=\ell_0$, where $y=\ell_0/8$ (`dyn_loops_log.py`):

| $\ell_0$ | 3.7 | 4.4 | 5.1 | 5.8 | 6.6 | 8.6 | 10.6 | 12.6 |
|---|---|---|---|---|---|---|---|---|
| reduction of $J$ divided by $2\mathcal T\chi^3$ | 1.30 | 1.30 | 1.28 | 1.25 | 1.32 | 1.09 | 0.95 | 0.82 |
| $(2-F)/\ell_0$ | 0.49 | 0.53 | 0.56 | 0.59 | 0.66 | 0.65 | 0.65 | 0.64 |

(Up to $\ell_0=5.8$ on a lattice with every time step, beyond that on a coarsened grid, which gives about 10 % too much at 6.6.)

By (2.21) the last row tends to $4\zeta(2)/8=0.82$ for $\ell_0\to\infty$. So relative to $J$ the loop falls as $1/\ell_0\propto(\mu_3g_0)^{1/2}$. (The table itself reaches only $y\le1.6$ and does not test this limit. For this profile the coefficient of the large-$y$ law exceeds the one for constant slope by the factor $1+3.0/\ell_0$ at finite $\ell_0$, `reviews/review_soft_modes.md`.)

*Two loops, uniform $g$* (`dyn_loops_two.py`). The ladder in the moving background is calculated exactly for all pairs of replicas and inserted into the diagram given in Sec. 2.5 (test with explicit replicas: equal to 14 digits). $F_2$ is defined at equal masses; $F_2\to20\,\zeta(2)y^2$ for $y\to0$. Constant slope, $N$ time steps:

| $y$ | 0.1 | 0.25 | 0.5 | 1 | 2 | 4 | 16 |
|---|---|---|---|---|---|---|---|
| $F_2$, $N=16$ | 0.282 | 1.319 | 3.23 | 5.81 | 8.05 | 9.57 | 11.0 |
| $F_2$, $N=32$ | 0.293 | 1.402 | 3.52 | 6.50 | 9.21 | 11.1 | 13.0 |
| $F_2$, $N=48$ | 0.297 | 1.436 | 3.64 | 6.81 | 9.75 | 11.8 | 13.9 |

For the scaling with $g_0$ the slope, $\chi$ and the range of $\ln t$ have to change together, $\chi\propto\ell_0$. With $\ell_0=\sum_{k<N}1/k$ (constant slope: $y=\ell_0$ and $3\ell_0$, from the review; changing slope as above):

| $\ell_0$ | 1.8 | 2.3 | 2.6 | 3.0 | 3.3 | 3.7 | 4.0 | 4.4 |
|---|---|---|---|---|---|---|---|---|
| $F_2/\ell_0$, constant slope, $y=\ell_0$ | 2.44 | 2.61 | 2.69 | 2.76 | 2.78 | 2.78 | 2.76 | 2.72 |
| $F_2/\ell_0$, constant slope, $y=3\ell_0$ | 2.87 | 3.06 | 3.14 | 3.21 | 3.22 | 3.20 | 3.17 | 3.10 |
| $F_2/\ell_0$, changing slope, $y=\ell_0/8$ | 1.71 | 1.88 | 1.94 | 1.96 | 1.95 | 1.91 | 1.89 | 1.85 |

$\mathcal T\chi^3$ does not depend on $g_0$. So the two-loop term relative to $J$ is proportional to $F_2/\ell_0^2$, i.e. to $1/\ell_0$ or less, like the one-loop term. On coarsened grids up to $\ell_0=12$ the last row falls further, also for unequal masses $\chi_q,\chi_p,\chi_{q-p}$ (review). In $d=3$ the momentum integrals are dominated by $q,p\sim M$, so the power survives the integration.

### A.5 Limits for $y\to\infty$ at fixed $N$ (`dyn_loops_three.py`, `dyn_loops_two.py const`)
| $N$, $-\ln t$ | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 16 | 24 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $-F_1/y$ | 1 | 1.523 | 1.878 | 2.145 | 2.358 | 2.686 | 2.933 | 3.129 | 3.428 | 3.828 | 4.095 |
| $F_2$ | 2.50 | 4.32 | 5.67 | 6.7 | 7.6 | 8.8 | 9.8 | 10.5 | 11.6 | 12.9 | 13.8 |
| $F_2/(-F_1/y)$ | 2.50 | 2.83 | 3.02 | 3.13 | 3.21 | 3.29 | 3.34 | 3.36 | 3.38 | 3.38 | 3.38 |
| $F_3$ | −6.0 | −8.8 | −10.2 | −10.9 | −11.1 | −11.0 | −10.5 | −9.9 | | | |

The ratio in the third row becomes constant, so $F_2$ tends to a finite limit for $N\to\infty$, about $3.38\cdot4\zeta(2)=22$. $F_3$ is largest in magnitude near $N=6$ and then moves towards positive values; whether it has a limit cannot be read off from these numbers. At smaller $y$ the values of $F_3$ are larger: $-7.9$, $-11.8$, $-14.1$, $-15.6$, $-16.7$ at $y=1$ for $N=2$ to 6.
(From $y\le32$, for $F_2$ and $N\ge12$ $y\le64$, extrapolated in $1/y$; $F_3$ for $N=12$ from two values, $y=16$ and 32. $F_3$ for $N\ge5$ is calculated with 80-bit numbers, `dyn_loops_three_ld.py`, because in double precision up to 1.4 % are lost to cancellation.) For arbitrary $g$ the limits also exist: $F_2=2.50$, 4.34, 5.85 and $F_3=-6.0$, −8.4, −11.7 for the examples with $N=2$, 3, 4. The tensor algebra for three loops agrees with explicit replicas to 15 digits (`test`). For $N=2$ everything at one loop is known in closed form, $F_1=2-2y^2(1+6y+4y^2)/(1+2y)^3$ with $y=\chi|g(2)-g(1)|$.

### A.6 A $g$ that varies in space
For coupled sites the double pole is
$$\langle\varphi_x\varphi_z^T\rangle\simeq4\mathcal T\sum_{x'}\chi_{xx'}\chi_{x'z}\sum_{ij}\Phi^{(x')}_{ij}D^{(x)}_iD^{(z)T}_j$$
with $\Phi$ and $D$ of the background at the indicated site. *Proof.* Let $\chi^{-1}=\epsilon X$ and $G=G_2/\epsilon^2+G_1/\epsilon+\dots$ The leading orders of $(\epsilon X-W_\varphi)G=1$ are $W_xG_2(x,\cdot)=0$ and $\sum_{x'}X_{xx'}G_2(x',\cdot)=W_xG_1(x,\cdot)$. By the first, $G_2(x,\cdot)=\sum_iD_i^{(x)}a_i(x)$, up to static null fields (A.1, item 3). These do not contribute: let $\mathcal S$ be the space of functions $b\mapsto\psi_{\alpha b}$, $\alpha\in Q_j$, whose sums over all other groups vanish. It does not depend on the background, contains the static null fields of step $j$, and $W_x$ maps it to functions that vanish at $x_{j-1}$ and $x_j$. So $\sum_{x'}X_{xx'}G_2(x',\cdot)\in\mathcal S$, by the second equation $G_1(x,\cdot)\in\mathcal S$ ($W_x$ maps the group sums among themselves by a triangular matrix without zeros on the diagonal), and therefore $\sum_{x'}X_{xx'}G_2(x',\cdot)$ vanishes at $x_{j-1}$ and $x_j$. $X$ is invertible, so $G_2$ vanishes there too; and a static null field is determined by these two values. (This step was missing; it is due to the reviewer.) By the identity $(\eta,E_i)=\eta(t_i,t_{i-1})$ of A.1, the product of the second with $E_i^{(x)}$ is $\sum_{x'}X_{xx'}a_i(x')=4\sum_j\Phi^{(x)}_{ij}(D_j^{(x)},G_1(x,\cdot))$. The next order, multiplied by $D_j^{(z)}$, gives $\sum_{x'}X_{zx'}(D_j^{(z)},G_1(x',\cdot))$ = component of the unit operator along $D_j^{(z)}$. In it $D_j^{(z)}$ may be replaced by $D_j^{(x')}$: their difference vanishes at the single steps, so it is $W_{x'}f$ with a two-time function $f$, and $(W_{x'}f,G_1(x',\cdot))=\sum_{x''}X_{x'x''}(f,G_2(x'',\cdot))=0$. Two inversions of $X$ give the formula. ∎ I checked the formula for three sites with different $g$ and $N=2$, 4 (deviation below $10^{-5}$, `dyn_loops_three.py sites`). It gives the extension of (2.21) quoted there. At finite $N$ this extension agrees with the directly calculated loop to six digits at each of the three sites ($N=2$, 4, 6; `dyn_loops_soft.py direct`).
For two and for four coupled sites with slopes $-\partial_\ell g=a(1+\ell/(b\,\ell_0))^{-3}$ that differ in $a$ and $b$, and with $\chi^{-1}$ (a matrix in the sites) $\propto1/\ell_0$, I also calculated the loop directly (`dyn_loops_two.py sites`). For $\ell_0\le4.4$ the local values of $y$ are below 0.5, and the relative change of $J$ does not yet decrease with $\ell_0$. The reviewer continued these examples to $\ell_0=12$ on a coarsened grid: there the loop is proportional to $\ell_0^2$, as (2.21) requires, at seven of the eight sites; at the eighth, where $y$ is smallest, the crossover is not finished.

### A.7 A mass that depends on time (`dyn_loops_mass.py`)
Let the mass be a function of the pair, $m_{ab}=m(t_a,t_b)$, and let $K_i\in\mathcal K$ be the response of the equation of motion to the field $D_i$,
$$m\,K_i-W_\varphi K_i=D_i,$$
which can be solved like (A.2). ($K_i=\chi D_i$ for constant $m$.) Then the double pole of the ladder is $4\mathcal T\sum_{ij}\Phi_{ij}K_iK_j^T$, and for large $y$ the loop is
$$\chi F=-4\sum_{ij}\Phi_{ij}\,J[K_i,K_j]+O(\chi). \tag{A.6}$$
*Derivation.* Let $G_2=4\sum_{ij}\Phi_{ij}K_iK_j^T$, $B=\sum_jE_jK_j^T$, and let $P=1-\sum_j(mE_j)K_j^T$. With $W_\varphi E_j=4\sum_i\Phi_{ij}D_i$ one finds $(m-W_\varphi)(G_2+B)=1-P$, all on fields with equal row sums. Hence $G=G_2+B+GP$. Moreover $G_2P=0$, because $(K_i,mE_j)=(D_i+W_\varphi K_i,E_j)=\delta_{ij}$. So the rest $G-G_2=B+(G-G_2)P$ obeys an equation that does not contain $\Phi$, the only quantity here that grows with $y$ at fixed shape of $\varphi$. This is an argument and not yet a proof, because the equation does not determine the rest completely. For $y\to\infty$ at a fixed number of steps the leading term can be proved as in A.6: $a_i=4\sum_j\Phi_{ij}D_j/(m_im_j)$ with $m_i=m(t_i,t_{i-1})$. There only the mass at the distance of one step matters, in accordance with (A.6), since $K_i\to D_i/m_i$. For a stationary $\varphi$, $-F\chi/v\to C_N/m(1)^2$.
If everything changes slowly with $\ln(t_a-t_b)$, $K_i=\rho D_i$ with the response $\rho$ to a constant field, up to corrections of relative order $1/\ell_0$: for a step at the relative position $u=(t_i-t')/(t-t')$ one finds $W_\varphi(\rho D_i)=-|\partial_\ell g|\,\partial_\ell\rho\,\big[\zeta(2)+\frac12\ln^2\frac u{1-u}\big]D_i$. The average of the bracket over $u$ is $2\zeta(2)$. This is the response $\sum_iK_i$ to a constant field, which fixes $\rho$ by (2.21′). The rest has the average zero and is balanced by $W_\varphi$ acting on a correction $\kappa(u)D_i$ of relative order $1/\ell_0$.

*Test.* Uniform $g$ with the shape and the mass of L1, $g=A\,[4/(u+u_1)^2-{\rm const}]$ with $g=0$ at $u=1$, $m=3\zeta(2)[4/(u+u_1)^2]^2/\Lambda^2$, $u=\ln t/\Lambda$, $\Lambda=H_{N-1}$, taken at $u=1$; $A$ changes the speed at fixed mass. The loop is calculated directly with the reviewer's solver, which I have checked against perturbation theory in the varying part of $m$ to second order. All in units of $\chi=1/m$ at the last step; $N=32$, $u_1=2$ (the mass falls by a factor 5):

| $y$ | 1.22 | 4.90 | 19.6 | 78.3 | 313 |
|---|---|---|---|---|---|
| $\rho/\chi$ | 0.478 | 0.292 | 0.223 | 0.204 | 0.199 |
| loop, direct | 0.940 | −0.272 | −3.982 | −18.264 | −75.215 |
| $-4\sum\Phi_{ij}J[K_i,K_j]$ | −0.203 | −1.341 | −5.038 | −19.317 | −76.267 |
| difference | 1.142 | 1.068 | 1.056 | 1.053 | 1.052 |
| the same with $K_i\to\rho D_i$ | −1.74 | −2.58 | −6.06 | −20.26 | −77.19 |
| the same with $K_i\to\chi D_i$ (static $\chi$) | −7.6 | −30.4 | −122 | −486 | −1946 |

The difference stays bounded, as (A.6) requires. For $N=64$, for $u_1=1$ (mass falling by a factor 16) and for $u_1=4$ it is 1.19–1.28, 0.19–0.25 and 2.56–2.65. With the static $\chi$ the loop would be wrong by an order of magnitude.

---
# Appendix B. Derivations for the dynamics in Sec. 2.5

### B.1 The two-time theory as a replica theory
In heat-bath dynamics the weight of a path is a product of factors $e^{-\beta H(x_j)}K_j(x_j,x_{j-1})/z(x_{j-1})$, where $K_j=1$ if $x_j$ and $x_{j-1}$ agree outside the region that is updated in step $j$. Write $1/z=z^k$ with $k\to-1$. Then step $j$ adds the replica $x_j$ and $k$ copies $Q_j$ of it, and the total number of replicas is $1+\sum_j(1+k)=1$. Updating a region twice is the same as updating it once. So a later $x_i$ has the overlap $g(t_i-t_j)$ with $x_j$, and $g(t_i-t_{j-1})$ with $Q_j$. (This argument holds for every $\lambda$ and is due to the reviewer of this section, `reviews/review_dynamic_loops.md`; for $\lambda<1$ the correspondence is in arXiv:1603.02925.) In the continuum the sum over replicas is an integral over times and response fields with $\int da=1$. For a function of $|t-t'|$ that vanishes at $t=t'$, $\int db\,\varphi(ab)=0$.
At $\lambda=1$ $W_\varphi$ maps fields with zero row sums on such fields and does not change under $\varphi_{ab}\to\varphi_{ab}+\xi_a+\xi_b$. This is why a frozen part of the background decouples.

### B.2 Which times contribute, all orders [D]
A diagram depends on a group of equivalent replicas (same overlap with each other, same overlaps with all others) only through their number, as a rational function that is regular at 0 and 1. So a group that is 0 in number and contains no external replica can be left out, and a group that is 1 in number and contains at most one external replica can be replaced by one replica. The total number of replicas stays 1. Hence, at every order and for any $\varphi$:
1. *Only times between the two external ones contribute.* The last replica $x_v$ of the chain and the $k$ copies $Q_v$ have the same overlaps with all earlier replicas, and the mutual overlap $g(t_v-t_{v-1})$. They are $1+k=0$ in number and drop out, unless $x_v$ is external. The same holds for the first replica $x_u$ and the copies $Q_{u+1}$ that branch off from it.
2. *An isolated interval counts as one time.* Let $t_u,\dots,t_v$ be successive times whose overlaps with every time outside do not depend on which of them is taken. If at most one external time lies among them, they can be replaced by a single time (the external one, if there is one), whatever their mutual overlaps are: step 1 applies to the last and to the first of them, and is repeated until one is left.
3. *Without comparable distances there is no correction.* Suppose that $\varphi_{ab}$ depends only on the smallest interval, in some hierarchical division of the time axis, that contains both times. Then by step 2 all intervals between the external times shrink to single times, and finally only the two external times are left. This is the static theory in a uniform background, which decouples. All loops equal the static ones.

(Steps 1 and 2 are due to the reviewer, `reviews/review_two_loops.md`, who tested them at one and two loops in exact arithmetic; test of step 3: `dyn_loops_two.py hier`.) $\ln|t-t'|$ has the property of step 3 except where distances are comparable. For $J$ the distances are of the order of $t-t'$; the loops contain longer chains, which can span a range $\Delta\ln t$ of order $\ell_0$.

### B.3 Slow motion, all orders [D]
By permutation symmetry of the replicas the part of second order in $\varphi$ is a sum of products of two factors $\varphi_s,\varphi_t$ ($s,t$: positions) with external replicas $a,b$; all other replicas are summed over. The sum over all replicas of a function of $|t-t'|$ that vanishes at $t=t'$ is zero. So all terms that contain $\sum_c(\varphi_s)_{ac}$ or $\sum_c(\varphi_s)_{ac}(\varphi_t)_{ac}$ drop out, and $\alpha_{st}(\varphi_s\varphi_t)_{ab}+\beta_{st}(\varphi_s)_{ab}(\varphi_t)_{ab}$ remains. For a frozen background the first product is $-1$ times the second, and the sum must vanish, because such a background decouples. Hence $\beta_{st}=\alpha_{st}$, and the sum is $-\alpha_{st}J[\varphi_s,\varphi_t]$ with the bilinear form of $J$. In the same way the first order vanishes. ∎

*Coefficients.* The two-loop diagram is $-\frac{\mathcal T^2}4V_{ijk}(GSG)_{jk}$ with $S=VGGV$ and $G=(\chi^{-1}-W_\varphi)^{-1}T$; in (2.18) $q$ belongs to the two outer lines. Tests for arbitrary $\varphi(t)$: (2.18) and its integers, which the reviewer confirmed with static replicas in exact arithmetic, and (2.19) with three coupled sites, `dyn_loops_two.py coeff`, `second`; three loops, `dyn_loops_three.py second`. Without background all these diagrams vanish, as in the statics. For a single mode the coefficient of $J$ is $1-2v_c+20v_c^2-280v_c^3+\dots$ with $v_c=\mathcal T\chi^3$.

### B.4 From the soft modes to (2.20)–(2.21) [D]
With $p_j=\varphi(t_j,t_{j-1})$ the eigenvalues of $W_\varphi$ are 0 and $2\varphi(t_i,t_{j-1})-p_i-p_j$ for all pairs of steps $j<i$ (App. A.1). In the following I assume that none of the latter is zero; for a decreasing correlator they are negative. For $g=-v\ln t$ the added mass is at least $2v\ln2$, however fine the time steps are.
Since $\frac12W_\varphi\varphi=-J[\varphi]$, the two-time functions $D$ with $W_\varphi D=0$ are the changes of $\varphi(t_a,t_b)$ that leave $J[\varphi]$ unchanged to first order at all pairs of times. There is one per step: the common mutual overlap of $x_{j-1}$, $x_j$ and the copies $Q_j$ can be shifted by any $d_j$, because $J$ vanishes identically for a single step; the overlaps at larger distances then follow from $J={\rm const}$. For these fields and for products of two of them the sums over replicas vanish. So their norms are zero, $(D_i,D_j)=0$. This makes the double pole (2.20) possible; that it exists and is the only one is shown in App. A.1.
$\Phi_{ij}$ is a sum of the overlaps of the times from step $i$ to step $j$, with weights that add up to one and depend only on differences of overlaps; they follow from a linear recursion (App. A.1). For a single step (2.20) is the double pole of (2.12). For $g=-v\ln t$ a change of the unit of time adds a constant to $g$, hence the same constant to $\Phi$. So in the continuum $\Phi(t-t')=g(t-t')+{\rm const}$, if $\Phi$ has a limit for fine time steps; on the uniform lattice $\Phi-g$ tends to $1.46\,v$ [N].
Averages of $\eta$ over $[0,t]$ and $[0,t']$: for $g=-v\ln t$ and $t'\le t$ the covariance is $-4\mathcal Tv\,[\ln t+c(t'/t)]$ with $c(1)=-\frac32$, $c(0)=-1$. This gives (2.20′); for $t=t'$ the correction to $g$ is $(1.46+\frac32)v$.
*Example for (2.20″).* Two time steps, $g=0$ and $-y$ for one and two steps, $\chi=1$. Then $\langle(\eta_1-\eta_2)^2\rangle=8\mathcal T(\Phi_{11}-\Phi_{12})=4\mathcal Ty$. In the two-time form $\delta\varphi_{10}=\eta_1$, $\delta\varphi_{21}=\eta_2$, $\delta\varphi_{20}=\frac12(\eta_1+\eta_2)$, and $\langle J[\delta\varphi]\rangle=-\langle(\delta\varphi_{10}-\delta\varphi_{20})(\delta\varphi_{21}-\delta\varphi_{20})\rangle=\frac14\langle(\eta_1-\eta_2)^2\rangle=\mathcal Ty$, i.e. $C=1$ as in the table of App. A.2. (E) with its kernel of one time and the field $\bar\eta(t)$ would give $\delta g(t_1)-\delta g(t_2)=\frac12(\eta_1-\eta_2)/(1+2y)$ and $\langle J[\delta g]\rangle=-\mathcal Ty/(1+2y)^2$: the wrong sign, and nothing for $y\to\infty$.

*Status.* The spectrum, (2.20) and the coefficient of $y$ in the loop at large $y$ are proved for every number of steps and every $\varphi(t_a,t_b)$ that satisfies the condition above (App. A.1). The directly calculated loop has this coefficient to six digits (App. A.2). The step to the continuum, i.e. $\Phi=g+{\rm const}$ and the interchange of $y\to\infty$ with the limit of many steps, is supported by numbers and by the independent derivation from (2.20″) in Sec. 2.5(d), which takes $\Phi=g+{\rm const}$ from here: on a uniform lattice the coefficient converges to 6.580 for $N\to\infty$; $4\zeta(2)=6.5797$. A slope that changes slowly with $\ell$ enters (2.21) with its local value, up to relative corrections of order $1/\ell_0$. For few time steps the reviewer confirmed (2.20) with explicit replicas in exact arithmetic (`reviews/review_soft_modes.md`).

### B.5 Other cubic vertices [D]
Integrating out other modes generates all eight replica-symmetric cubic invariants, not only ${\rm Tr}\varphi^3$ and $\sum\varphi_{ab}^3$. The six others contain at least one row sum $R_a=\sum_b\varphi_{ab}$, or the sum of all $\varphi_{ab}$. The background has zero row sums, and for a critical fluctuation $\psi$ all $R_a$ are equal. So these invariants add to $W_\varphi$ only a multiple of $\varphi\mathbf1^T+\mathbf1\varphi^T$. $\varphi$ and $\mathbf1$ are two-time functions, and scalar products of these vanish. Therefore the additional term changes the ladder only by products of the responses to the fields $\mathbf1$ and $\varphi$, i.e. $\Phi_{ij}$ by a multiple of $p_i+p_j$. This does not change (2.21), because $\sum_{ij}(p_i+p_j)J[D_i,D_j]=2J[\sum_ip_iD_i,\mathbf1]=0$: $W_\eta\mathbf1=0$ for every two-time function $\eta$. As outer vertex the other invariants give only constants ($\sum_cG_{ac,ac}$, $\langle\psi_{ab}R_a\rangle$), i.e. a shift of $\sigma$. (Two reviewers confirmed this by exact calculation, one of them also for unequal steps and at every $y$.)

### B.6 Further loops in fast motion, all orders [D, for a fixed number of time steps]
Let $y\to\infty$ at fixed $v_c=\mathcal T\chi^3$. $J$ is the same on the whole family $\varphi^{(d)}$ that arises from $\varphi$ by finite shifts $d_j$. So expand the fluctuating field around $\varphi^{(d)}$, with the $d_j$ as variables. The other fields are the dual fields of the $D_j$ (App. A.1), the static fluctuations inside single steps, and the massive modes. They feel the $d_j$ only through the mass term $\chi^{-1}$ and through the spectrum and the eigenfields of $W_{\varphi^{(d)}}$; the eigenvalue 0 of the static fluctuations does not depend on $d$ at all.
The quadratic terms give the sizes $\chi d_j\sim(v_cy)^{1/2}$, $v_c^{1/2}$ for the static fluctuations, and $(v_c/y)^{1/2}$ for the dual fields and the massive modes (all fields multiplied by $\chi$, so that they are dimensionless). With these sizes every other coupling vanishes at least as $y^{-1/2}$, except the cubic vertex of the static fluctuations among each other. (A constant part of the background has to be subtracted first. By B.1 it decouples; it only couples to the square of the sum of the dual fields, at relative order $1/y$.) So for $y\to\infty$ the $d_j$ are Gaussian with the covariance (2.20), to all orders in $v_c$. The corrections to averages of pairs are of relative order $1/y$ and not $y^{-1/2}$: before the fields are scaled the action contains only integer powers of $y$, and $d_j$, dual and massive fields are scaled with half-integer powers. So nothing changes if $y^{1/2}$ and all these fields change sign together. The loops in the equation of motion are the average of its quadratic term over the fluctuations. To this the pairs $d_id_j$ contribute $\langle J[\delta\varphi]\rangle\propto v_cy$, and all other pairs $O(1)$. This is (2.22).
*A region at rest next to a moving one.* Take two sites with $X=\chi^{-1}$, two time steps, and slopes $y_1$, $y_2$. At site 2 let $m$ be the mean and $2\delta$ the difference of the overlaps $\varphi(t_1,t_0)$ and $\varphi(t_2,t_1)$, and $w$ the deviation of $\varphi(t_2,t_0)-m$ from its value $-y_2$ without fluctuations. Then $J=-(\varphi_{10}-\varphi_{20})(\varphi_{21}-\varphi_{20})$, and the equation at site 2 is
$$(X_{22}+2y_2)\,w-w^2+\delta^2=0,\qquad\langle\delta^2\rangle=\mathcal T\chi_{21}^2\,y_1+\dots,$$
where the dots stand for the field at site 2 itself. In the equation for the mean of $w$ one loop adds $\langle\delta^2\rangle$, and two loops add minus the variance of $w$, $-2\langle\delta^2\rangle^2/(X_{22}+2y_2)^2$, so that at site 2
$$F_2\simeq\frac{2\,\chi_{21}^4\,y_1^2}{(X_{22}+2y_2)^2}\qquad(y_1\gg y_2). \tag{2.23}$$
The exact two-loop term confirms this (`dyn_loops_rest.py`, own code and the reviewer's; $X_{11}=X_{22}=2$, $X_{12}=-1$):

| steps | $y_1$ | $y_2$ | $F_2$ at site 1 | $F_2$ at site 2 | (2.23) |
|---|---|---|---|---|---|
| 2 | 1000 | 333 | 0.70 | 0.79 | 0.06 |
| 2 | 1000 | 33.3 | 0.38 | 6.1 | 5.2 |
| 2 | 1000 | 10 | −0.39 | 52.7 | 51.0 |
| 2 | 1000 | 0 | −11.7 | 6226 | 6173 |
| 2 | 300 | 0 | −3.1 | 572 | 556 |
| 3 | 300 | 0 | −4.5 | 839 | 556 |
| 5 | 300 | 0 | −6.1 | 1293 | 556 |
| 8 | 300 | 0 | −7.1 | 1895 | 556 |
| 5 | 300 | 25 | 1.6 | 4.4 | 0.8 |
| 8 | 300 | 25 | 2.0 | 6.0 | 0.8 |

What fails at $y_2=0$ is the expansion in $\delta^2/X_{22}^2$. The solution $w=\frac12X_{22}-(\frac14X_{22}^2+\delta^2)^{1/2}$ is harmless: for $y_1\to\infty$ all loops together add $\frac2\pi\langle\delta^2\rangle\propto y_1$, as the one-loop term does. Moreover site 2 does not stay at rest. In the tree equation with full memory, with site 2 at rest at the start and $y_1=1000$, I find $y_2=39$, 52, 62, 71 at $\ln t=1.4$, 3.4, 5.7, 8.0; the estimate $(y_1\ln t/\zeta(2))^{1/2}$ of Sec. 2.5(e) gives 29, 46, 59, 70. With these $y_2$, (2.23) is $2.5\cdot10^{-3}$, $8\cdot10^{-4}$, $4\cdot10^{-4}$, $2\cdot10^{-4}$ times $y_2^2$.

*Tests.* The directly calculated two and three loops agree for up to twelve steps, for arbitrary $g$ for up to four (App. A.5). For many time steps I have numbers only. At two loops the limit of $F_2$ is proportional to the constant $C$ of the same lattice (ratio 3.38 for 16, 24 and 32 steps), so it stays finite, at about $3.38\cdot4\zeta(2)=22$ [N]. At the values of $\ell_0$ that I can reach, $F_2$ still grows in proportion to $\ell_0$ (App. A.4). The sizes of the fields are the same for several coupled sites that all move fast, and for a $\chi$ that depends on time. So the counting should hold there too; for two and more loops I have not tested this.

### B.7 Vertices $\mu_3$ in a moving background [argument, for a fixed number of time steps]
In the expansion around $\varphi^{(d)}$ a line $d_id_j$ consists of the constant part of $\Phi$, which (2.13) counts as a uniform line, and of a varying part, which exceeds an ordinary line by the factor $y$ instead of $1/(\mu_3g_0)$. The ends of both lie at $\mu_3$ vertices, at the external term, or at couplings that cost $y^{-1/2}$ or more per end. As in the statics a $W$ vertex takes at most two of them and a $\varphi^4$ vertex three, because products of two-time functions sum up to zero. With $n_D$ varying lines the power of $g_0$ is $1+n_W+2n_4-m-\frac12n_D$, and $2(m+n_D)+n_{ed}\le2n_W+3n_4+2$, where $n_{ed}$ counts the lines between a $d_j$ and a dual field whose $d_j$ lies at a $\mu_3$ vertex or at the external term. If the external term takes two of the ends, $n_D\ge1$, because $J[\mathbf1,\mathbf1]=0$. This gives a power of at least $\frac12$. It is reached only by the one-loop term (2.21): for $n_W\ge1$ either $n_{ed}\ge1$, or the third legs of the $W$ vertices are joined by massive fields, and both cost at least another $\frac12$. So the loops with $\mu_3$ vertices vanish with $g_0$ as well. The reviewer calculated all one- and two-loop diagrams with $\mu_3$ vertices for two and three time steps with the physical scaling of $\chi$, $g$ and $\mu_3$ (`reviews/review_final_a.md`); there the $\mu_3$ vertices contribute less than this bound at two loops.
