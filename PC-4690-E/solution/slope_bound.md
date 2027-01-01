# The slope of the branches: $d\mu/d\alpha>4k+1$ for $0\le c<1$, $k\ge1$ (supplement to `extension.md`)

*Written by an AI agent (Claude Opus 5.6). The state of the review by AI referees with a fresh context is given in the file `README.md` next to this folder.*

This supplement uses the notation and the results of `extension.md`. Equation numbers without a letter, like (3.9) or (5.10), and the numbers of sections, lemmas and propositions without a letter refer to that text; the equations of this supplement are (S1), (S2), …, its sections are S1, S2, …

## S1. Result

Theorem E(c) says that on the component $\mathcal C_k$ of periodic orbits of $x'(t)=-\mu f_c(x(t-1))$

$$\frac{d\mu}{d\alpha}=1+kP'(\alpha),\qquad P(\alpha)=\alpha L(\alpha),$$

where $L(\alpha)$ is the period of the slow orbit $X_\alpha$, and that $P'>0$. For Wright's equation ($c=0$) the main theorem of this folder (`solution.md`) gives more, namely $d\mu/d\alpha\ge4k+1$. We extend this stronger bound to the whole class.

**Theorem S.** *Let $0\le c<1$. Then $P'(\alpha)>4$ for every $\alpha>\frac\pi2$. So $\frac{d\mu}{d\alpha}>4k+1$ along $\mathcal C_k$ for every $k\ge1$.*

* For $c=1$ we have $P(\alpha)=4\alpha$ and $d\mu/d\alpha=4k+1$. So $4k+1$ is the largest constant that is a lower bound for all $c\in[0,1]$, and for $k\ge1$ equality occurs only for $c=1$. (For $k=0$ we have $\mu=\alpha$ for every $c$.)
* By Lemma 1.1 the theorem is true for every $f\in\mathcal S$ whose parameter $c$ is less than $1$, with $\alpha f'(0)$, $\mu f'(0)$ in place of $\alpha$, $\mu$ in the conditions $\alpha>\frac\pi2$, $\mu>\frac\pi2+2k\pi$, as in Theorem E. For the food-limited equation this means $\kappa\ne1$.

The proof uses Theorem E as an input: for every $\alpha>\frac\pi2$ there is only one slow orbit, $P$ is a $C^1$ function, and $P'>0$. It has four parts.

| range of $c$ | range of $\alpha$ | section | method |
|---|---|---|---|
| $0\le c\le\frac45$ | $\alpha\le a_1(c)$ | S2 | the cells of Section 3 of `extension.md`, with a comparison for the value of $P'$ instead of its sign |
| $0\le c\le\frac45$ | $\alpha\ge a_1(c)$ | S3 | under the assumption $P'\le4$ a one-sided version of the estimates of Section 5 of `extension.md` gives $P'>4$ |
| $\frac45\le c<1$ | $\alpha\le7$ | S4, S5 | an identity that shows the factor $(1-c)^2$ in $P'-4$; cells in the variables $\alpha$, $(1-c)^2/c$ |
| $\frac45\le c<1$ | $\alpha\ge7$ | S6 | the derivative of the same identity with respect to $\alpha$, and estimates for the even part of the orbit |

All four parts are computer-assisted: programs verify the cells of Sections S2 and S5 and the scalar inequalities of Lemmas S.4 (Section S3) and S.12 (Section S6). Everything else is proved in the text. The calculations of Section S7 and the first sentence of Section S4 (“Numerically …”) are not used in the proof. From Sections S2 and S3, the Sections S4 to S6 use only Lemma S.2, the remark after Proposition S.3 and the function `numbers` of the program `check_slope_tail.py`.

The number $a_1(c)$ is given in the following table.

| $c$ from – to | 0 – 0.06 | 0.06 – 0.2 | 0.2 – 0.28 | 0.28 – 0.32 | 0.32 – 0.34 | 0.34 – 0.36 | 0.36 – 0.5 | 0.5 – 0.6 | 0.6 – 0.7 | 0.7 – 0.75 | 0.75 – 0.8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $a_1(c)$ | 3.6 | 3.75 | 3.85 | 4.0 | 4.3 | 4.3 | 4.7 | 4.85 | 5.1 | 5.35 | 5.7 |
| new cells from $\alpha=$ | none | 3.6 | 3.6 | 3.8 | 3.8 | $\pi/2$ | $\pi/2$ | $\pi/2$ | $\pi/2$ | $\pi/2$ | $\pi/2$ |
| path parameter | – | $\omega$ | $\omega$ | $\omega$ | $\alpha$ | $\alpha$ | $\alpha$ | $\alpha$ | $\alpha$ | $\alpha$ | $\alpha$ |

(S1) At a common end point $a_1(c)$ is that of the left part. (The decimals stand for the nearest double-precision numbers; the programs of Sections S2 and S3 use the same ones. The last block of $c$ ends at the double-precision number nearest to $0.8$, which is greater than $\frac45$.)

## S2. Moderate $\alpha$ for $c\le\frac45$ (computer-assisted)

**Proposition S.1** (computer-assisted). *Let $0\le c\le\frac45$. Then $P'(\alpha)>4$ for $\frac\pi2<\alpha\le a_1(c)$.*

The proof has four parts.

**(a) $c\le0.34$, $\alpha\le a_*$.** Here $a_*\ge a_0(c)$ is the end point in Proposition 3.3. The path parameter in Proposition 3.3 is $\omega$, and (iii) says $\omega\tau'(\omega)>\tau(\omega)$. So $\alpha=\omega/\tau$ decreases strictly in $\omega$, with $\frac{d\alpha}{d\omega}<0$, and $L=2\pi/\omega$ satisfies $L'(\alpha)>0$ for $\frac\pi2<\alpha\le a_*$. As $L\to4$ for $\alpha\to\frac\pi2$, we get $L(\alpha)>4$ and $P'=L+\alpha L'>4$. (By Theorem E(c) the orbits of Corollary 3.4 are the orbits $X_\alpha$.) This proves the proposition for $c\le0.06$, where $a_1(c)=a_0(c)$.

**(b) Zeros of $H$ are slow orbits.** Many of the cells below are not connected with the Hopf point by other cells. This is not necessary because of the following lemma.

**Lemma S.2.** *Let $\alpha>0$ and let $x=(\tau,s,z)\in\mathcal X$ be a zero of $H$ (at $\sigma=\alpha$ in the mode $\alpha$, at $\sigma=\omega=\alpha\tau$ in the mode $\omega$) with $\tau>0$, $s>0$ and $\omega=\alpha\tau<\pi$. Then $\alpha>\frac\pi2$ and $\tau=2\pi/P(\alpha)$, $\omega=2\pi/L(\alpha)$.*

*Proof.* By Lemma 3.1(a) there is a periodic solution $X$ of (1.3) at $\mu=\alpha$ with least period $\hat L=2\pi/\omega>2$. By Lemma 2.3(b) $1/\hat L$ lies in one of the intervals $(k,k+\frac12)$, $k\ge0$, so $k=0$, and $X$ is a SOPS by Lemma 2.3(c). By Theorem 2.6 it is a time shift of $X_\alpha$, and $\alpha>\frac\pi2$. So $\hat L=L(\alpha)$. ∎

**(c) Cells in the mode $\alpha$ ($c\ge0.32$).** A cell is a rectangle $[\alpha_i,\alpha_{i+1}]\times[c_-,c_+]$ as in Section 3.2, with $d=\alpha_{i+1}-\alpha_i$. The program verifies the criterion (3.9), $\bar\tau-\frac E{16}>0$, $\bar s-\frac E8>0$ and $\alpha(\bar\tau+\frac E{16})<\pi$ on $Q$; for cells that begin at $\alpha=\frac\pi2$ it verifies (vii) of Section 3.4 instead of $\bar s-\frac E8>0$, which gives $s>0$ for $\alpha>\frac\pi2$. Finally it verifies, with the number $\varrho$ of (3.18),

$$-\frac{2\pi\,v}{d\,t^2}>4\qquad\text{for all }(T,R)\in Q,\quad|t-\bar\tau(T,R)|\le\tfrac E{16},\quad|v-\partial_T\bar\tau(T,R)|\le\tfrac\varrho{16}. \tag{S2}$$

(For this, $Q$ is divided into $12\times3$ rectangles.) Fix $c\in[c_-,c_+]$. By Lemma 3.2(a), (c) there is for every $\alpha$ of the cell a zero of $H$ with $|\tau-\bar\tau|\le\frac E{16}$, $\tau$ is a $C^1$ function of $\alpha$, and $|\partial_T\tau-\partial_T\bar\tau|\le\frac\varrho{16}$. By Lemma S.2 $\tau=2\pi/P(\alpha)$ for $\alpha>\frac\pi2$. So $P'(\alpha)=-2\pi\,\frac{\partial_T\tau}{d\,\tau^2}>4$ by (S2).

**(d) Chains of cells in the mode $\omega$ ($0.06\le c\le0.32$).** Here a block $[c_-,c_+]\times[a_0,a_1]$, whose lower end $a_0$ is the number $a_0(c)$ of (3.1), is treated by a finite sequence of cells as in Section 3.2, with decreasing values of $\omega$, from a number $\omega_b$ to a number $\omega_e$, with the same centres on common edges. The program verifies for every cell (3.9), $\bar\tau-\frac E{16}>0$, $\bar s-\frac E8>0$, $\omega<\pi$, and $\omega\tau'(\omega)>\tau(\omega)$ as in (vi) of Section 3.4. By Lemma 3.2(b) (whose proof does not use that a strip begins at $\frac\pi2$) the zeros form, for every $c\in[c_-,c_+]$, a $C^1$ curve over $[\omega_e,\omega_b]$, and $\alpha(\omega)=\omega/\tau(\omega)$ has a negative derivative. The program also verifies for all $c\in[c_-,c_+]$

$$\alpha(\omega_b)\le a_0,\qquad\alpha(\omega_e)\ge a_1, \tag{S3}$$

from $\alpha=\omega/\tau$, $|\tau-\bar\tau|\le\frac E{16}$ on 16 pieces of $[c_-,c_+]$ (here $\tau>0$, because $\bar\tau-\frac E{16}>0$ has been verified on the whole cell). In particular $\omega_e>0$, because $\tau>0$. So every $\alpha\in[a_0,a_1]$ is $\alpha(\omega)$ for exactly one $\omega$, and $\omega=2\pi/L(\alpha)$ by Lemma S.2. Hence $L'(\alpha)=-\frac{2\pi}{\omega^2}\frac{d\omega}{d\alpha}>0$ on $[a_0,a_1]$. With $L(a_0)>4$ from (a) this gives $L>4$ and $P'=L+\alpha L'>4$ on $[a_0,a_1]$. (For $c=0.28$, where (3.1) has a jump, the block to the left is used.)

**Result.** `certify_slope.py` verifies these conditions for the blocks in the following table, and that they cover the regions named there. With (a) this proves Proposition S.1. In the table, $Z$ is the largest value of the number in (3.9), $E$ the largest radius, $N$ the largest cutoff, and the last column is the smallest lower bound of $P'-4$ that results from (S2), rounded down.

| path parameter | $c$ | $\alpha$ | blocks | cells | max $Z$ | max $E$ | max $N$ | $P'-4\ge$ |
|---|---|---|---|---|---|---|---|---|
| $\omega$ | 0.06 – 0.1 | 3.6 – 3.75 | 20 | 528 | 0.864 | $5.4\cdot10^{-6}$ | 317 | – |
| $\omega$ | 0.1 – 0.2 | 3.6 – 3.75 | 40 | 578 | 0.880 | $1.3\cdot10^{-5}$ | 250 | – |
| $\omega$ | 0.2 – 0.28 | 3.6 – 3.85 | 32 | 463 | 0.931 | $2.2\cdot10^{-5}$ | 165 | – |
| $\omega$ | 0.28 – 0.32 | 3.8 – 4 | 20 | 352 | 0.951 | $1.3\cdot10^{-5}$ | 136 | – |
| $\alpha$ | 0.32 – 0.34 | 3.8 – 4.3 | 60 | 1594 | 0.958 | $1.0\cdot10^{-6}$ | 141 | 0.12 |
| $\alpha$ | 0.34 – 0.36 | $\pi/2$ – 4.3 | 60 | 2075 | 0.964 | $1.2\cdot10^{-4}$ | 134 | 0.026 |
| $\alpha$ | 0.36 – 0.5 | $\pi/2$ – 4.7 | 532 | 15383 | 0.963 | $1.7\cdot10^{-4}$ | 147 | $3.3\cdot10^{-5}$ |
| $\alpha$ | 0.5 – 0.6 | $\pi/2$ – 4.85 | 300 | 7276 | 0.939 | $1.1\cdot10^{-4}$ | 127 | 0.0023 |
| $\alpha$ | 0.6 – 0.7 | $\pi/2$ – 5.1 | 300 | 8558 | 0.922 | $6.3\cdot10^{-5}$ | 115 | $9.0\cdot10^{-4}$ |
| $\alpha$ | 0.7 – 0.75 | $\pi/2$ – 5.35 | 310 | 7161 | 0.895 | $3.3\cdot10^{-5}$ | 108 | $1.1\cdot10^{-4}$ |
| $\alpha$ | 0.75 – 0.8 | $\pi/2$ – 5.7 | 630 | 23479 | 0.891 | $2.1\cdot10^{-5}$ | 108 | $9.1\cdot10^{-4}$ |
| all | | | 2304 | 67447 | | | | |

The program accepts a cell as soon as the bound that follows from (S2) is positive. So the numbers in the last column are small because of single cells in which the error bound is almost as large as $P'-4$ itself. For 2150 of the 2192 blocks in the mode $\alpha$ the bound is at least $0.01$.

The program uses the unchanged program `certify_family.py` of `extension.md` for everything except (S2), (S3), the condition $\omega<\pi$, the choice of the cells and the test that the blocks cover the regions. The remarks on rounding in Section 3.6 of `extension.md` apply; here $n\le134$, and the estimate $3(4n+1)u<2^{-40}$ used there holds for $n\le682$. A block consists of cells for one interval of $c$; a block in the mode $\alpha$ that becomes inefficient at some $\alpha$ is ended there and continued by two blocks with half the width in $c$. ∎

*A second verification (not needed for the proof).* Proposition S.1 was verified a second time with the certificate program of a referee that is described at the end of Section 3 of `extension.md` (own centres, Taylor polynomials in $T$ and $R$ with remainders, ball arithmetic for all matrices). It computes its own numbers $E$ and $\varrho$ for every cell. For $c\le0.06$ the result described there is sufficient, by (a), because $a_1(c)=a_0(c)$. For $0.06\le c\le0.32$ its strips were calculated from the Hopf point up to points $a_*\ge a_1(c)$ (86 strips, 5662 cells), so that (a) covers the whole range. For $0.32\le c\le\frac45$ a driver written by the author of this text adds the comparison (S2), on $12\times4$ boxes, the condition $\omega<\pi$, the choice of the cells and the test that they cover the region (26381 cells in the mode $\alpha$ from $\alpha=\frac\pi2$ to $a_1(c)$, largest $Z$ 0.875). Here the Taylor polynomials have total degree 6 for $H$ and its derivative with respect to $T$, and total degree 2 for $D_xH$. The cutoff $N$ is about $0.8\,n+4$, where $n$ is the number of modes of the centre. So $N<n$ for $n>20$; that program does not need $N\ge n$, but only $J=N+\lceil n/2\rceil\ge n$. Before the run had ended, another referee confirmed the following: if its last line begins with "VERIFIED BY THE SECOND PROGRAM", then this line proves Proposition S.1, together with the results of `extension.md`, (a), Lemma S.2 and the result for $c\le0.06$ (`reviews/review10_second_slope.md`). The run ended with this line on 2027-01-01 at 19:04 UTC. The driver and the output are in `reviews/ext_B_slope/`, the program of the referee is in `reviews/ext_B_all/`. (82 of the 86 strips were calculated with a first version of the driver, which was stopped at 14:47 UTC; for the strips the two versions are identical.)

## S3. Large $\alpha$ for $c\le\frac45$

**Proposition S.3.** *Let $0\le c\le\frac45$, $a\ge a_1(c)$ and $a\ge a_*$, where $a_*$ is the end point in Proposition 3.3. Then $P'(a)>4$.*

With Proposition S.1 and its part (a) this proves Theorem S for $c\le\frac45$: for $c\le0.34$ the range $(\frac\pi2,a_*]$ is covered by (a), and for $c>0.34$ we have $a_*=a_0(c)\le a_1(c)$. (In the mode $\alpha$ the path parameter is $\alpha$ itself, and the program `certify_family.py` ends each strip exactly at the number $a_0(c)$; see the last number of `path` in `data_extension/strips.json`.)

The rest of this section is the proof. Let $a$ be as in the proposition, let $x$ be the orbit $X_a$ in the time $s=at$, $P=P(a)$, $F=\Phi(x)$, $G=\Phi'(x)$. By Section 7, Step 2, $x$ is a good orbit. Let $\xi=\partial_ax(\cdot\,;a)$. By the proof of Proposition 6.1(c) $\xi$ satisfies (5.2) with $\vartheta=1$ and $\Pi_1=P'(a)$, and (5.3) at $s=0$ is

$$P'(a)\,\big(1-F(-a)\big)=\int_{-a}^{P-a}G\xi . \tag{S4}$$

By Theorem E(c) $P'(a)>0$. **We assume $P'(a)\le4$ and derive $P'(a)>4$.**

### S3.1 The numbers of a window

Sections 4 and 5.1 and Steps 1 to 4 of Section 5.2 (with $\vartheta=1$) are valid for all good orbits at $a\ge a_0$, for every interval of $c$ and every number $a_0$ for which the inequalities marked with ▸ are true. They do not use the value of $\Pi_1$. We use them with the ten intervals of $c$ in the following table and **with $a_1(c)$ in place of $a_0$**. All symbols ($\varepsilon_0$, $y_0$, $X_2$, $A_0$, $\rho$, $q_a$, $\mu_+$, …) have the meaning that they have there, for this value of $a_0$. In the windows of type A the numbers $q_z$ and $\gamma_2$, $\gamma_3$, $F_3$, $\hat F$, $\nu_1$ are those of the windows I and II, that is, (5.8) and (5.19), and (5.20) is required; in the windows of type B $q_z=q_a$.

| $c$ from – to | 0 – 0.06 | 0.06 – 0.2 | 0.2 – 0.28 | 0.28 – 0.32 | 0.32 – 0.36 | 0.36 – 0.5 | 0.5 – 0.6 | 0.6 – 0.7 | 0.7 – 0.75 | 0.75 – 0.8 |
|---|---|---|---|---|---|---|---|---|---|---|
| $a_1$ | 3.6 | 3.75 | 3.85 | 4.0 | 4.3 | 4.7 | 4.85 | 5.1 | 5.35 | 5.7 |
| type | A | A | A | A | A | B | B | B | B | B |
| lower bound (S12) for $P'$ | 4.0630 | 4.1123 | 4.0658 | 4.1065 | 4.2923 | 4.0449 | 4.0295 | 4.0086 | 4.0071 | 4.0044 |

**Lemma S.4** (computer-assisted). *For all ten windows and all $c$ in them there are numbers $\rho$, $d_0$, $N$, $d_1,\dots,d_n$ and bounds for the other numbers in the sense of the paragraph "Rounding" in Section 4.3, such that the inequalities marked with ▸ in Sections 4 and 5.1, those in (5.16) and (for type A) (5.20), with $a_1(c)$ in place of $a_0$, and the inequalities marked with ▸ below are true.*

This is verified by the program `check_slope_tail.py` (798 intervals of $c$). In addition to the list in Section 4.3, the numbers $r_j$, $\omega_j$, $e_Q$, $e_M$, $\kappa_N$ below may be replaced by larger ones and $f_c(\underline x(v_j))$ by smaller ones. The condition in (5.16) is $\Phi(\rho-2a_1)<1$.

The program checks

$$▸\ X_2>0,\qquad▸\ A_0\ge a_1 . \tag{S5}$$

So $\delta_z=0$, and $X_2(a)\ge X_2>0$ gives $z\le2a$ (proof of Lemma 4.3(d)). We have $V=\min(z-a,a)=z-a$. By the proof of Lemma 4.2 $A_0'(a)\ge2-c+\mathfrak d(a)>1$, so $A_0(a)\ge a$, and by Lemma 4.3(d) $A=-x(z+a)\ge A_0(a)\ge a$ (with $\min(z-a,a)\ge t_0(a)$). By (4.18) $P-a\ge z+A\ge z+a$.

### S3.2 A bound for $N_2=\sup_{[-2a,-a]}|\xi|$

*Type B.* If $s\in[-2a,-a]$, then $s+P\in[P-2a,P-a]\subset[a,P-a]$, because $P-4a\ge g_1>-a_1$. By (5.2), Step 4, $0<P'(a)\le4$ and $|x'|=|f_c|\le\frac1c$ we have $|\xi(s)|\le F(a)n_b+\frac4c$, and $F(a)<\frac pc$.

*Type A.* As in Step 5 (windows I and II), (5.21), (5.22) and (5.23) hold, and $|\xi(s)|\le F(a)n_b+4\nu_1$ for $s\in[-3a,-2a]$. The right-hand side of (5.23) is at most $\gamma_3$, and its product with $F(a)$ is at most $\gamma_3\hat F$.

So

$$N_2\le\frac{p\,n_b+4}c\ \ \text{(type B)},\qquad N_2\le\frac{F_3+\gamma_3\,(\hat Fn_b+4\nu_1)}{1-\gamma_2}\ \ \text{(type A)}. \tag{S6}$$

By Steps 1 to 4, $b$, $\beta=\varphi+b$, $n_a$ and $n_b$ are bounded by increasing functions of $N_2$: (5.10), (5.12) with $\delta_z=0$, (5.16). Let $\Psi(N)$ be the right-hand side of (S6) that results if $N$ is inserted for $N_2$ in (5.10). So $N_2\le\Psi(N_2)$. As functions of $\beta$ the two entries of the maximum in (5.12), with $\beta(1+q_a)$ added, have slopes of at most $(1+q_z)\mu_++1+q_a$. So for $N'\ge N$ we have $\Psi(N')-\Psi(N)\le\kappa_N(N'-N)$ with

$$\kappa_N=k_1\,\frac{\big[1+q_a+(1+q_z)\mu_+\big]\big(1+\frac1m\big)}{1-\Phi(\rho-2a_1)}\cdot\begin{cases}\gamma_3\hat F/(1-\gamma_2)&\text{type A}\\p/c&\text{type B}\end{cases}\ ;\qquad▸\ \kappa_N<1 . \tag{S7}$$

The program determines a number $N$ with

$$▸\ \Psi(N)\le N,\qquad▸\ \beta<1\quad\text{for the }\beta\text{ that belongs to }N . \tag{S8}$$

Then $N_2\le N$, because $N_2>N$ would give $N_2\le\Psi(N)+\kappa_N(N_2-N)<N_2$. From now on $b,\beta,n_a,n_b$ are the numbers that belong to $N$.

### S3.3 The integral in (S4)

We bound $\int G\xi$ from below on the parts of $[-a,P-a]=[-a,0]\cup[0,a]\cup[a,2a]\cup[2a,z+a]\cup[z+a,P-a]$.

* $[-a,0]$: at least $-b$.
* $[0,a]$: by (5.11) and (5.1) $\int_0^aG\xi\ge\int_0^aG(\sigma)(F(\sigma-a)-\beta)d\sigma=(1-\beta)Q(a)-\beta(F(a)-1)\ge-\beta F(a)$.
* $[a,2a]$: by (5.11) $\xi(a+v)\ge(1-\beta)F(v)-(1+\beta)Q(v)$ for $0\le v\le a$.
* $[2a,z+a]$: let $0\le v\le z-a$ and $\mathcal M(v)=\int_0^vG(a+\sigma)F(\sigma)d\sigma$. Insert (5.11) into (5.14). Since $F-Q+\beta(F+Q)\le(1+\beta)F$ and $Q(a)\le q_aF(a)$,

$$\xi(2a+v)\ge F(a+v)-\big[\beta+(1+\beta)q_a\big]F(a)-(1+\beta)\,\mathcal M(v). \tag{S9}$$

* $[z+a,P-a]$: at least $-F(a)\,n_b\,\Phi(\rho-a_1)$ by Step 4 and (5.17).

*The main term.* On $[a,z+a]$ the terms $F(v)$ and $F(a+v)$ are both $F(s-a)$. There $1\le F(s-a)<\frac pc$ and $F'=G\,(1-F(\cdot-a))$, so $G(s)F(s-a)=-F'(s)\frac{F(s-a)}{F(s-a)-1}\ge-pF'(s)$ where $F(s-a)>1$, and $G(s)F(s-a)\geq0=-pF'(s)$ where $F(s-a)=1$. Hence

$$\int_a^{z+a}G(s)F(s-a)\,ds\ \ge\ p\,\big(F(a)-F(z+a)\big)\ \ge\ p\,\big(F(a)-\Phi(-A_0)\big).$$

*The term with $Q$.* We claim

$$\int_0^aG(a+v)Q(v)\,dv\le e_Q\,F(a),\qquad e_Q=r_1\Big[\mu_++\frac{1+\frac1m}{\Phi(y_0)}\Big]+\sum_{j=1}^n(r_{j+1}-r_j)^+\omega_j . \tag{S10}$$

Here $a_1>d_1>\dots>d_n>0$ are numbers chosen by the program. With $v_j=a_1-d_j$ and the function $U$ of (5.7) (for $a_1$)

$$r_j=\frac{\theta_j}{1-\theta_j},\quad\theta_j=\Phi(-d_j+\bar h(d_j))\ \ (1\le j\le n),\qquad r_{n+1}=q_a,\qquad\omega_j=\Big(1+\frac1{f_c(\underline x(v_j))}\Big)\frac{\Phi(U(v_j))}{\Phi(U(0))},$$

and the program checks

$$▸\ \theta_j<1,\qquad▸\ f_c(\underline x(v_j))>0,\qquad▸\ U(v_j)\le U(0),\qquad▸\ \frac p{\tilde c+q\,e^{-pv_j}}\ge2 .$$

(For $n=0$, $r_1=q_a$.)

*Proof of (S10).* Put $w_j=a-d_j$, $w_0=0$, $w_{n+1}=a$. By Lemma 5.2(a) $Q/F$ increases on $[0,a]$, and by Lemma 4.5(a) $\frac{Q(w_j)}{F(w_j)}\le\frac{F(-d_j)}{1-F(-d_j)}\le r_j$ for $1\le j\le n$. With Lemma 5.2(b), $Q\le r_{j+1}F$ on $[w_j,w_{j+1}]$ for $0\le j\le n$. So $Q(v)\le F(v)\big[r_1+\sum_{j:\,w_j\le v}(r_{j+1}-r_j)^+\big]$ on $[0,a]$ (the sum over $1\le j\le n$), and it remains to show

$$\int_0^aG(a+v)F(v)dv\le\Big[\mu_++\frac{1+\frac1m}{\Phi(y_0)}\Big]F(a),\qquad\int_{w_j}^aG(a+v)F(v)dv\le\omega_jF(a).$$

On $[0,z-a]$ the first integral is $\mathcal M\le\mu_+F(a)$ by Lemma 5.2(c). For $v>0$ we have $G(a+v)F(v)=-F'(a+v)\big(1+\frac1{f_c(x(v))}\big)$. On $[z-a,a]$ $x$ increases, and $f_c(x(v))\ge f_c(x(t_0))\ge f_c(\underline x(t_0))\ge m$ because $z-a\ge t_0$; so this part is at most $(1+\frac1m)(F(z)-F(2a))\le1+\frac1m\le\frac{1+1/m}{\Phi(y_0)}F(a)$. In the same way the second integral is at most $\big(1+\frac1{f_c(x(w_j))}\big)F(a+w_j)$. Here $x(w_j)\ge\underline x(w_j)$ by Lemma 4.3(a), where $\underline x$ is formed with $a$: $\underline x(a-d_j)=a-d_j-\ell(e^{-pd_j})+\ell(\varepsilon)-\eta$. This increases in $a$, because $\frac{d\ell(\varepsilon)}{da}=-\frac{p\varepsilon}{1+c\varepsilon}>-1$; so it is at least its value $\underline x(v_j)$ at $a=a_1$. Finally, by the text after (5.8) $x(a+w_j)\le x(a)-R_a$ with $R_a=\int_0^{w_j}\frac{p\,dv}{\tilde c(a)+qe^{-pv}}-w_j$, $x(a)\le U_a(0)$ and $U_a(w_j)=U_a(0)-R_a$. We have $\frac d{da}U_a(a-d_j)\le2-\frac p{\tilde c(a)+qe^{-p(a-d_j)}}\le0$, while $U_a(0)=a-\ell(1)+\ell(\varepsilon)$ increases in $a$. So $R_a\ge R_{a_1}=U(0)-U(v_j)\ge0$. As $(\log\Phi)'$ decreases, $\frac{\Phi(X-R)}{\Phi(X)}$ increases in $X$ for every $R\ge0$. Therefore

$$\frac{F(a+w_j)}{F(a)}\le\frac{\Phi(x(a)-R_a)}{\Phi(x(a))}\le\frac{\Phi(U_a(0)-R_a)}{\Phi(U_a(0))}=\frac{\Phi(U_a(w_j))}{\Phi(U_a(0))}\le\frac{\Phi(U(v_j))}{\Phi(U(0))} . \qquad∎$$

*The term with $\mathcal M(v)$.* We claim

$$\int_0^{z-a}G(2a+v)\,\mathcal M(v)\,dv\le e_MF(a),\qquad e_M=\begin{cases}\mu_+\,\Phi(-X_2)/\lambda&\text{type A}\\[1mm]\dfrac{p^4\,e^{-p(X_2+y_0)}}{c^3\lambda\,\Phi(y_0)}\Big[y_0+d\,e^{pd(\frac1c-\lambda)}\Big],\quad d=\ell(1)+\eta&\text{type B.}\end{cases} \tag{S11}$$

*Proof.* By Lemma 4.3(c) and (4.2) $G(2a+v)\le\Phi'(-X_2(a)-\lambda(a)v)$ for $0\le v\le z-a$, where $X_2(a)\geq X_2>0$. So $\int_\sigma^{z-a}G(2a+v)dv\le\frac1{\lambda(a)}\Phi(-X_2(a)-\lambda(a)\sigma)$. For $\sigma=0$ this is at most $\frac1\lambda\Phi(-X_2)$, and $\mathcal M(v)\le\mathcal M\le\mu_+F(a)$; this is the first bound. For type B we exchange the order of integration and use $\Phi(u)\le pe^{pu}$:

$$\int_0^{z-a}G(2a+v)\mathcal M(v)dv=\int_0^{z-a}G(a+\sigma)F(\sigma)\int_\sigma^{z-a}G(2a+v)dv\,d\sigma\le\frac p{\lambda(a)}\int_0^{z-a}G(a+\sigma)F(\sigma)\,e^{-p(X_2(a)+\lambda(a)\sigma)}d\sigma .$$

Here $F(\sigma)<\frac pc$, $G(a+\sigma)\le\frac{p^2}{c^2}e^{-px(a+\sigma)}$ and $x(a+\sigma)\ge y-\mathbb F(\sigma)$ with $y=a-\ell(1)-\eta=a-d$ (Lemma 4.3(b)). So the integral is at most $\frac{p^4}{c^3\lambda(a)}e^{-p(X_2(a)+y)}\int_0^ae^{p(\mathbb F(\sigma)-\lambda(a)\sigma)}d\sigma$. For $\sigma\le y$ we have $\mathbb F(\sigma)\le\lambda(a)\sigma$, because $\mathbb F$ is convex, $\mathbb F(0)=0$ and $\mathbb F(y)=\lambda(a)y$. For $y\le\sigma\le a=y+d$, $f_c<\frac1c$ gives $\mathbb F(\sigma)-\lambda(a)\sigma\le(\sigma-y)(\frac1c-\lambda(a))\le d(\frac1c-\lambda(a))$. So the last integral is at most $y+d\,e^{pd(\frac1c-\lambda(a))}$. As $X_2(a)\ge X_2$, $\lambda(a)\ge\lambda$ (Lemma 4.2), and $e^{-py}(y+C)$ decreases in $y\ge2$ for $C\ge0$, we may insert $a=a_1$; and $F(a)\ge\Phi(y_0)$. ∎

*The other terms on $[2a,z+a]$.* By Lemma 4.3(c) and (4.2) $\int_{2a}^{z+a}G\le\int_0^\infty\Phi'(-X_2-\lambda v)dv=\frac1\lambda\Phi(-X_2)$.

*Sum.* On $[a,2a]$ and $[2a,z+a]$ together we get at least $(1-\beta)p\,(F(a)-\Phi(-A_0))-(1+\beta)(e_Q+e_M)F(a)-[\beta+(1+\beta)q_a]F(a)\frac{\Phi(-X_2)}\lambda$. Since $0<1-F(-a)=x'(0)<1$ and $P'(a)>0$, and since $F(a)\ge\Phi(y_0)$, (S4) gives $P'(a)\ge P'(a)(1-F(-a))\ge F(a)\,B$ with

$$B=p(1-\beta)-\beta-\frac{b+p\,\Phi(-A_0)}{\Phi(y_0)}-(1+\beta)(e_Q+e_M)-\big[\beta+(1+\beta)q_a\big]\frac{\Phi(-X_2)}\lambda-n_b\,\Phi(\rho-a_1);\qquad▸\ B>0,\quad▸\ \Phi(y_0)\,B>4 . \tag{S12}$$

So $P'(a)\ge\Phi(y_0)B>4$, which contradicts the assumption $P'(a)\le4$. This proves Proposition S.3, and Theorem S for $c\le\frac45$. ∎

## S4. The case $\frac45\le c<1$: an identity and the symmetric form

Numerically $P'(\alpha)-4$ is of the order $(1-c)^2$ for $c\to1$, uniformly in $\alpha$. The errors in Sections S2 and S3 do not become smaller for $c\to1$, so these methods end at some $c<1$. The following identity shows the factor $(1-c)^2$ explicitly.

### S4.1 The identity

Let $x$ be a periodic solution of (1.3) at $\mu=\alpha$ in the time $s=\alpha t$, with period $P$: $x'(s)=-f_c(x(s-\alpha))$. We multiply by $f_c(x(s))$. The left-hand side becomes the derivative of a periodic function. So

$$\int_0^Pf_c(x(s))\,f_c(x(s-\alpha))\,ds=0 . \tag{S13}$$

For $c=1$ the function $f_c$ is odd and the slow orbit satisfies $x(s+\frac P2)=-x(s)$. Then the integral with $\frac P4$ in place of $\alpha$ is zero by symmetry. For $c<1$ the part of $f_c(x)$ that is invariant under the shift by $\frac P2$ has the size $1-c$, and it enters (S13) quadratically.

### S4.2 The symmetric form of the equations

Let $0<c<1$ and

$$\rho=\frac{(1-c)^2}c ;$$

$\rho$ decreases in $c$, and $\frac45\le c<1$ means $0<\rho\le\frac1{20}$. In (3.2) and (3.3) we write $s/c$ for $s$ and $4(1-c)z_k$ for $z_k$, $k$ even, and we divide $H_k$ by $4(1-c)$ for even $k$. Then

$$\sqrt c\,y(\theta)=\sqrt s\sum_{k\ \mathrm{odd}}z_ke^{ik\theta}+4\sqrt\rho\,s\sum_{k\ \mathrm{even}}z_ke^{ik\theta},\qquad H_k=ik\tau z_k+p_k+\sum_{j+l=k}c_{jl}\,p_jz_l-\sum_{j+l+m=k}d_{jlm}\,p_jz_lz_m, \tag{S14}$$

where $c_{jl}=\frac14$ if $j,l$ are both odd and $c_{jl}=4\rho s$ otherwise; $d_{jlm}=s$ if at most one of $j,l,m$ is even and $d_{jlm}=16\rho s^2$ otherwise. As before $z_0=0$, $z_{\pm1}=1$, $z_{-k}=\overline{z_k}$, $p_k=e^{-ik\omega}z_k$. We use only the mode $\alpha$, $\omega=\alpha\tau$. In this form $c$ occurs only in $\rho$, and the equations make sense for $\rho=0$ too. The solution (3.7) at $\alpha=\frac\pi2$ is now

$$\tau=1,\quad s=0,\quad z_{\pm2}=\tfrac{2\mp i}{20},\quad z_k=0\ (|k|\ge3)\qquad\text{for every }\rho . \tag{S15}$$

(Check: for odd $k$ the terms with one even index have the factor $(1-c)\cdot\frac sc\cdot4(1-c)=4\rho s$, those with two even indices $c\cdot\frac{s^2}{c^2}\cdot16(1-c)^2=16\rho s^2$. For even $k$ we get $(1-c)\cdot\frac1{4(1-c)}=\frac14$ for two odd indices, $(1-c)\cdot\frac sc\cdot4(1-c)=4\rho s$ for two even ones, $c\cdot\frac sc=s$ for one even index and two odd ones, and $c\cdot\frac{s^2}{c^2}\cdot16(1-c)^2=16\rho s^2$ for three even ones.)

**Lemma S.5.** *Let $0<c<1$, $\alpha>0$, and let $(\tau,s,z)\in\mathcal X$ be a zero of (S14) with $\tau>0$, $s>0$ and $\omega=\alpha\tau<\pi$. Then $\alpha>\frac\pi2$, $\tau=2\pi/P(\alpha)$ and $\omega=2\pi/L(\alpha)$. Let $\varpi=\frac\pi2-\omega$ and*

$$\mathcal O=\sum_{k\ge1\ \mathrm{odd}}(-1)^{\frac{k-1}2}|z_k|^2\,\frac{\sin k\varpi}{\varpi},\qquad\mathcal E=-16\,s\sum_{k\ge2\ \mathrm{even}}(-1)^{\frac k2}|z_k|^2\cos k\varpi \tag{S16}$$

*(with the value $k$ for $\frac{\sin k\varpi}\varpi$ at $\varpi=0$). Then $\varpi\,\mathcal O=\rho\,\mathcal E$. If $(\tau,s,z)$ is a $C^1$ function of $\alpha$ on an interval and $\mathcal O>0$, then with $\gamma=\mathcal E/\mathcal O$*

$$\frac{P'(\alpha)-4}\rho=\frac2{\omega^2}\big(2\,\omega\,\gamma+\pi\,\alpha\,\gamma'(\alpha)\big) . \tag{S17}$$

*Proof.* The substitution turns the zero into a zero of (3.3) with the same $\tau,\omega$ and with $s/c>0$. So Lemma S.2 gives the first claim. By (S13) $\int_0^{2\pi}y(\theta)y(\theta-\omega)d\theta=0$, that is, by (S14) $s\sum_{k\ \mathrm{odd}}|z_k|^2\cos k\omega+16\rho s^2\sum_{k\ \mathrm{even}}|z_k|^2\cos k\omega=0$. For odd $k$, $\cos(\frac{k\pi}2-k\varpi)=(-1)^{(k-1)/2}\sin k\varpi$, and for even $k$ it is $(-1)^{k/2}\cos k\varpi$. We divide by $2s$ and get $\varpi\mathcal O=\rho\mathcal E$. So $\omega=\frac\pi2-\rho\gamma$, and $P=\frac{2\pi\alpha}\omega$ gives

$$P'-4=\frac{2\pi-4\omega}\omega-\frac{2\pi\alpha\,\omega'}{\omega^2}=\frac{4\rho\gamma}\omega+\frac{2\pi\alpha\,\rho\,\gamma'}{\omega^2} . \qquad∎$$

## S5. The range $\alpha\le7$ for $\frac45\le c<1$ (computer-assisted)

**Proposition S.6** (computer-assisted). *Let $\frac45\le c<1$. Then $P'(\alpha)>4$ for $\frac\pi2<\alpha\le7$.*

The parameters are $\alpha$ and $\rho\in[0,\frac1{20}]$. The method is that of Section 3 of `extension.md`, for the equations (S14). Two changes make larger cells possible: the centres have degree 5 instead of 3, and the approximate inverse depends on the point of the cell.

*Cells and centres.* A cell is a rectangle $\alpha=\alpha_m+Td$, $\rho=\rho_m+Re$, $(T,R)\in Q=[-\frac12,\frac12]^2$, $d>0$. Let $t_i=-\frac12+\frac i5$, $0\le i\le5$, and let $\ell_i$ be the Lagrange polynomials of degree 5 for these nodes. The centre is $\bar x(T,R)=\sum_{a,b=0}^5\ell_a(T)\ell_b(R)\bar x_{ab}$ with finite elements $\bar x_{ab}\in\mathcal X$, where every coordinate is a sum of two double-precision numbers. Let

$$\Lambda_0\ge\sup_{|T|\le1/2}\sum_i|\ell_i(T)|,\qquad\Lambda_1\ge\sup_{|T|\le1/2}\sum_i|\ell_i'(T)|,\qquad e_0\ge\sup_{|T|\le1/2}\tfrac1{6!}\prod_i|T-t_i| .$$

The program calculates such bounds from 1000 subintervals: $\Lambda_0=3.288$, $\Lambda_1=86.36$, $e_0=1.663\cdot10^{-6}$ (rounded up).

*Approximate inverse.* For $(T,R)\in Q$ let

$$A(T,R)=\sum_{p+q\le2}T^pR^qA_{pq},$$

where $A_{00}$ is an operator as in Section 3.2 of `extension.md` ($A_N$ on the modes $|k|\le N$, $1/(ik\tau_m)$ for $|k|>N$), and the other five $A_{pq}$ are $2N\times2N$ matrices of double-precision numbers, which act only on the modes $|k|\le N$ and commute exactly with the mirror map. (The program takes approximations of the Taylor coefficients of $D_xH(\bar x)^{-1}$; for the proof this is irrelevant.) Let $M\ge\sup_Q\|A(T,R)\|$; the program uses $M=\max\{\frac1{\tau_m},\max_k\sum_iw_i\sum_{p,q}2^{-p-q}|(A_{pq})_{ik}|\}$.

*Criterion.* (3.9) is required at every point $(T,R)$ of $Q$ with $A=A(T,R)$:

$$\|A(T,R)H(\bar x(T,R))\|\le Y_0,\qquad\sup_{\|x-\bar x(T,R)\|\le E}\|I-A(T,R)D_xH(x)\|\le Z<1,\qquad Y_0+ZE<E,$$

with $H$, $D_xH$ at the parameters that belong to $(T,R)$. Lemma 3.2(a) and (c) remain true. Their proof uses Lemma 3.1(b); this is true for (S14) with every fixed $\rho\ge0$, with the same proof, because $H$ is a polynomial in $\tau$, $s$, $z$ and $V_\omega z$ composed of the same bounded multilinear maps, and $\rho$ is only a coefficient. In the proof of Lemma 3.2 the operator $A$ is used at one point $(T,R)$ at a time, except in the proof that $T\mapsto x(T,R)$ is continuous, where $\|A(T',R)H(u';T')\|\le M\|H(u';T')\|\to0$. (As there, $A(T,R)$ is bijective: it is onto because $A(T,R)D_xH(\bar x)$ is invertible, and it is the direct sum of a square matrix and a bijective multiplication.)

The bounds of Section 3.4 of `extension.md` change as follows.

**(i) $Y_0$.** Fix $(T_0,R_0)\in Q$, $A=A(T_0,R_0)$ and $h(T,R)=AH(\bar x(T,R))$ on $Q$. Let $h_*$ be the largest value of $\|A(T_0,R_0)H(\bar x_{ab})\|$ over all nodes and all $(T_0,R_0)\in Q$, and let $T_6$, $R_6$ be bounds for $\|A(T_0,R_0)\,\partial_T^6H(\bar x(T,R))\|$ and $\|A(T_0,R_0)\,\partial_R^6H(\bar x(T,R))\|$ for all $(T_0,R_0),(T,R)\in Q$. Here $\|A(T_0,R_0)u\|$ is bounded by $\|A_{00}u\|+\sum_{1\le p+q\le2}2^{-p-q}\|A_{pq}u\|$. As in (3.14), now with interpolation of degree 5,

$$Y_0=\Lambda_0^2h_*+e_0\,(T_6+\Lambda_0R_6) . \tag{S18}$$

**(ii) The columns $\tau$, $s$ and $2\le|j|\le J$.** Let $D_{pq}$, $p+q\le2$, be the Taylor coefficients at $(0,0)$ of $D(T,R)=D_xH(\bar x(T,R))$, and let $D_*(T,R)=D(T,R)-\sum_{p+q\le2}T^pR^qD_{pq}$. Then

$$I-A(T,R)D(T,R)=\sum_{p+q\le4}T^pR^q\,C_{pq}-A(T,R)D_*(T,R),\qquad C_{00}=I-A_{00}D_{00},\quad C_{pq}=-\sum_{i\le p,\,l\le q}A_{il}D_{p-i,q-l},$$

where $A_{il}=0$ and $D_{il}=0$ for $i+l>2$, and the column norms of the first sum are bounded by $\sum2^{-p-q}\|C_{pq}e_j\|$. By Taylor's formula $D_*(T,R)=\int_0^13(1-u)^2\,\mathcal C_{(uT,uR)}(T,R)\,du$, where $\mathcal C_{(T',R')}(u_1,u_2)$ is the coefficient of $\epsilon^3$ of $D(T'+\epsilon u_1,R'+\epsilon u_2)$, a cubic form in $(u_1,u_2)$. For every cubic form $\mathcal C$ (with values in a normed space) and $|u_1|,|u_2|\le\frac12$

$$\|\mathcal C(u_1,u_2)\|\le2\|\mathcal C(\tfrac12,0)\|+2\|\mathcal C(0,\tfrac12)\|+\|\mathcal C(\tfrac12,\tfrac12)\|+\|\mathcal C(\tfrac12,-\tfrac12)\| :$$

the four coefficients, divided by 8, are $\mathcal C(\frac12,0)$, $\mathcal C(0,\frac12)$, $\frac12[\mathcal C(\frac12,\frac12)+\mathcal C(\frac12,-\frac12)]-\mathcal C(\frac12,0)$ and $\frac12[\mathcal C(\frac12,\frac12)-\mathcal C(\frac12,-\frac12)]-\mathcal C(0,\frac12)$. The program evaluates the right-hand side, in every row and with the bounds $\sum2^{-p-q}|A_{pq}|$ for the entries of $A(T,R)$, for all $(T',R')\in Q$.

**(iii) The columns $|j|>J$.** (3.15) holds with $\Sigma$ replaced by the larger one of

$$2\big(\tfrac14O_0+4\rho^+SV_0\big)+3S\big(O_0^2+2O_0V_0+16\rho^+SV_0^2\big)\quad\text{and}\quad8\rho^+S(O_0+V_0)+3S\big(O_0^2+16\rho^+S(2O_0V_0+V_0^2)\big),$$

the bounds for $\sum_l(|\mathcal A_l|+|\mathcal B_l|)$ for odd and for even $j$; $\rho^+=\sup_Q\rho$. ($A_{pq}$ with $p+q\ge1$ has no rows $|k|>N$.)

**(iv) The change of $D_xH$ in the ball.** (3.16) holds with $c^+=d^+=1$ and

$$q(s;U,V)=\tfrac14U_1V_1+4\rho^+s\,(U_1V_0+U_0V_1+U_0V_0),$$
$$t(s;U,V,W)=s\,(U_1V_1W_1+U_0V_1W_1+U_1V_0W_1+U_1V_1W_0)+16\rho^+s^2(U_1V_0W_0+U_0V_1W_0+U_0V_0W_1+U_0V_0W_0).$$

**(v) Signs.** The program checks $\bar\tau-\frac E{16}>0$, $\alpha(\bar\tau+\frac E{16})<\pi$ and, except in cells with $\alpha_m-\frac d2=\frac\pi2$, $\bar s-\frac E8>0$ on $Q$.

**(vi) The derivative along the curve.** (3.17) holds with $c^+=d^+=1$ and the functions in (iv). For a real-valued $C^6$ function $h$ of $T$ the difference $h-I_Th$ from its interpolation vanishes at the six nodes, so its derivative vanishes at five points $\xi_i\in(t_i,t_{i+1})$, $0\le i\le4$, $(I_Th)'$ is the interpolation of $h'$ of degree 4 at these points, and $|(h-I_Th)'|\le\frac1{5!}\max_T\prod_i|T-\xi_i|\max|h^{(6)}|$. For $T\in[t_m,t_{m+1}]$ we have $|T-\xi_i|\le\frac15(m+1-i)$ for $i\le m$ and $\le\frac15(i+1-m)$ for $i\ge m$, so the product is at most $5^{-5}(m+1)!\,(5-m)!\le5^{-5}\cdot5!$. With real parts of functionals, as in Section 3.4 of `extension.md`, this gives for the function $h$ of (i) $\|\partial_Th\|\le5^{-5}T_6+\Lambda_1(\Lambda_0h_*+e_0R_6)$. So (3.10) holds with

$$\varrho=\frac{5^{-5}\,T_6+\Lambda_1\Lambda_0h_*+\Lambda_1e_0R_6+MK_T}{1-Z} . \tag{S19}$$

**(vii) Cells that begin at $\alpha=\frac\pi2$.** The solution (S15) does not depend on $\rho$. So at $T=-\frac12$ its distance from $\bar x(-\frac12,R)=\sum_b\ell_b(R)\bar x_{0b}$ is at most $\Lambda_0$ times the largest distance from $\bar x_{0b}$. The program checks that this is less than $E$, and that $\partial_Ts>0$ on $Q$. So (S15) lies in the ball about $\bar x(-\frac12,R)$, and by uniqueness $x(-\frac12,R)$ is the solution (S15). In particular $s=0$ for $T=-\frac12$, and $s>0$ for $T>-\frac12$.

**(viii) The comparison.** Let $\alpha>\frac\pi2$ and $\rho>0$ belong to a point $(T,R)$ of the cell. By Lemma 3.2 there is a zero $(\tau,s,z)$ in the ball about $\bar x(T,R)$; it is a $C^1$ function of $T$. By (v), (vii) and Lemma S.5 it belongs to the slow orbit. With $z=\bar z+u$ and $\partial_Tz=\partial_T\bar z+v$ we have $\sum_{k\ge2}k|u_k|\le\frac E2$ and $\sum_{k\ge2}k|v_k|\le\frac\varrho2$ by symmetry. So $|u_k|\le\frac E{2k}$, $|v_k|\le\frac\varrho{2k}$, and for the modes $k>n$, where $\bar z_k=0$,

$$\sum_{k>n}k^2|z_k|^2\le\tfrac{E^2}4,\qquad\sum_{k>n}2k\,|z_k||\partial_Tz_k|\le\tfrac{E\varrho}2 .$$

Because of $|\frac{\sin k\varpi}\varpi|\le k$ and $|\partial_\varpi\frac{\sin k\varpi}\varpi|=k^2|\psi(k\varpi)|\le0.44\,k^2$, $\psi(u)=(\frac{\sin u}u)'$, these modes contribute at most $\frac{E^2}4$ to $\mathcal O$ and to $\mathcal E/(16s)$, at most $\frac{E\varrho}2+0.44|\partial_T\varpi|\frac{E^2}4$ to $\partial_T\mathcal O$ and at most $\frac{E\varrho}2+|\partial_T\varpi|\frac{E^2}4$ to $\partial_T(\mathcal E/(16s))$. (The sums in (S16) may be differentiated term by term: $T\mapsto z$ is a $C^1$ map into the space with the norm $\sum|k||z_k|$, so the sums $\sum k^2|z_k|^2$ and $\sum k|z_k||\partial_Tz_k|$ converge uniformly for $T$ in a compact interval.) The program inserts these balls, $\tau\in\bar\tau\pm\frac E{16}$, $s\in\bar s\pm\frac E8$, $\partial_T\tau\in\partial_T\bar\tau\pm\frac\varrho{16}$, $\partial_Ts\in\partial_T\bar s\pm\frac\varrho8$ and $\gamma'(\alpha)=\frac1d\partial_T\gamma$ into (S17) and verifies $\mathcal O>0$ and that the right-hand side of (S17) is positive. For this $Q$ is divided into rectangles by repeated bisection, until the inequality is verified on each of them.

*Evaluation.* The remarks in Section 3.6 of `extension.md` apply, with these changes. For $|T|\le\frac12$ even powers $T^p$ are enclosed by $[0,2^{-p}]$. In (ii) at most four products of matrices are added in double precision; the program uses $4(n'+30)u$ in place of $4(n'+8)u$ and $2^{-49}$ in place of $2^{-50}$ in (3.20). In the cells of this section $n\le133$ (the number `n` in `data_slope/near_blocks.jsonl`); the estimate of the sums over $|k|>N$ there is valid for $n\le682$.

**Result.** `certify_near_one.py` verifies these conditions for the following blocks. A block consists of cells for one interval of $\rho$; if the cells become inefficient at some $\alpha$, the block is ended there and continued by two blocks with half the width in $\rho$. At the end the program checks that the blocks cover the region. With Lemma S.5 this proves Proposition S.6. ∎

| $\rho$ | $\alpha$ | blocks | cells | max $Z$ | max $E$ | max $M$ | max $N$ | $(P'-4)/\rho\ge$ |
|---|---|---|---|---|---|---|---|---|
| 0 – 0.05 | $\pi/2$ – 7 | 154 | 1913 | 0.559 | $2.1\cdot10^{-5}$ | 208521 | 160 | $1.0\cdot10^{-4}$ |

The last column is the smallest lower bound that was verified, rounded down. The program divides a cell only until the bound is positive, and in some cells near $\alpha=7$ the error bounds are almost as large as the value itself, which is about $1$. For 146 of the 154 blocks the bound is at least $0.1$.

## S6. The range $\alpha\ge7$ for $\frac45\le c<1$

**Proposition S.7.** *Let $\frac45\le c<1$ and $a\ge7$. Then $P'(a)>4$.*

Together with Propositions S.1, S.3 and S.6 this proves Theorem S. In this section all letters except $c$, $p$, $\Phi$, $P$, $a$ and $\mathfrak e$ are defined anew.

### S6.1 The equation in a symmetric variable

Let

$$T=\frac{1-c}{1+c}\in(0,\tfrac19],\qquad T_\pm=1\pm T,\qquad\text{so}\quad c=\frac{T_-}{T_+},\quad p=\frac2{T_+} .$$

Let $x$ be the orbit $X_a$ in the time $s=at$, normalised as in Section 4.2 of `extension.md`. It is a good orbit, because $a\ge7>a_*=a_0(c)$ (Section 7 of `extension.md`, Step 2, and the remark after Proposition S.3), and its profile and its period are $C^1$ functions of $a$ (Step 3). Let

$$w=\frac x{T_+}-\operatorname{artanh}T,\qquad N=\tanh w .$$

As $e^{-2\operatorname{artanh}T}=\frac{T_-}{T_+}=c$, we have $e^{-px}=c\,e^{-2w}$ and

$$\Phi(x)=\frac p{c\,(1+e^{-2w})}=\frac{1+N}{T_-} . \tag{S20}$$

By Section 4.2 of `extension.md`, $x$ increases on $[z+a-P,a]$ from its minimum, which is negative, to its maximum $x(a)\ge a-\ell(1)-\eta>6$, and decreases on $[a,z+a]$. So $w$ has exactly two zeros in every period, because the value $T_+\operatorname{artanh}T<0.124$ of $x$ there is between $0$ and $6$. Let $s_1\in(0,a)$ be the zero where $w$ increases. We use the time $\sigma=(s-s_1)/(1-T^2)$ from now on. With $b=\frac a{1-T^2}$, (4.1) becomes

$$w'(\sigma)=-\big(N(\sigma-b)+T\big),\qquad w(0)=0<w'(0),\qquad-T_+<w'<T_- . \tag{S21}$$

From now on $z$ is the zero of $w$ with $w>0$ on $(0,z)$ and $w<0$ on $(z,2h)$, where $2h=P/(1-T^2)$ is the period.

### S6.2 Two identities

*Notation.* $I=[b-h,b]$; $\langle u\rangle=\frac1h\int_Iu$ for functions of period $h$; $r=\frac bh$; $\delta=1-2r$;

$$N_e(\sigma)=\tfrac12\big(N(\sigma)+N(\sigma+h)\big),\qquad N_o(\sigma)=\tfrac12\big(N(\sigma)-N(\sigma+h)\big) .$$

$N_e$ has the period $h$, and $N_o(\sigma+h)=-N_o(\sigma)$. Let $c_e(t)=\langle N_eN_e(\cdot-th)\rangle$, $c_o(t)=\langle N_oN_o(\cdot-th)\rangle$.

*The first identity.* We integrate (S21), and (S21) multiplied by $N=(\log\cosh)'(w)$, over a period. The mean values are $0=-\overline N-T$ and $0=-\overline{NN(\cdot-b)}-T\overline N$. So the mean value of $N\,N(\cdot-b)$ is $T^2$. (This is (S13).) The products $N_eN_o(\cdot-b)$ and $N_oN_e(\cdot-b)$ change sign under the shift by $h$ and have mean value $0$. Hence

$$c_e(r)+c_o(r)=T^2 . \tag{S22}$$

*Dependence on $b$.* We fix $T$ and consider everything as a function of $b$. Let $W(\theta)=w(h\theta)$, a function of $\theta$ and $b$ with period $2$ in $\theta$ and $W(0)=0$. By Section 7 of `extension.md`, Step 3, and the implicit function theorem for $s_1$ (note $w'(0)>0$), $h$ is a $C^1$ function of $b$, and $W$ and, by (S21), $\partial_\theta W$ are $C^1$ functions of $(\theta,b)$. Let $\partial=b\frac\partial{\partial b}$ for fixed $\theta$; for a function of $\sigma$ that depends on $b$, like $w$, $N$, $N_e$, $N_o$, $\partial$ is understood in this sense, with $\theta=\sigma/h$. Let

$$\chi=1-\frac{\partial h}h ,\qquad\text{so}\quad\partial h=(1-\chi)h,\quad\partial r=\chi r .$$

Since $P=2(1-T^2)h$ and $a=(1-T^2)b$, $P'(a)=2\frac{dh}{db}=\frac{2(1-\chi)}r$, and therefore

$$P'(a)>4\iff\chi<\delta . \tag{S23}$$

*The second identity.* We apply $\partial$ to (S22). With $\int_IN_e(\sigma)\,(\partial N_e)(\sigma-b)d\sigma=\int_IN_e(\sigma+b)\,\partial N_e(\sigma)d\sigma$, the same for $N_o$, and $N_o(\sigma+b)=-N_o(\sigma-(h-b))$,

$$\chi\,r\,\Gamma=E_1+E_2,\qquad\Gamma=-c_e'(r)-c_o'(r), \tag{S24}$$
$$E_1=\big\langle\partial N_e\,[N_e(\cdot-b)+N_e(\cdot+b)]\big\rangle,\qquad E_2=\big\langle\partial N_o\,[N_o(\cdot-b)-N_o(\cdot-(h-b))]\big\rangle . \tag{S25}$$

For $c\to1$ we have $N_e\to0$ and $\delta\to0$. We shall show that $|E_1|\ll T^2$, $|E_2|\ll|\delta|$, $\Gamma\approx2$, $\delta\approx T^2$. Then (S24) gives $\chi<\delta$.

### S6.3 Bounds for the orbit

For $\nu>0$ let $\mathsf l_\nu(u)=\frac1\nu\log(1+e^{-2\nu u})=\int_u^\infty(1-\tanh\nu t)\,dt$. This is a positive decreasing function of $u$, $|\mathsf l_\nu'|\le2$, $|\mathsf l_\nu'|\le1$ for $u\ge0$, and for $u\ge0$ it decreases in $\nu$. We use

$$\tanh y-\tanh(y-q)=\frac{\sinh q}{\cosh y\,\cosh(y-q)}\le2e^{-2y}(e^{2q}-1)\quad(y\in\mathbb R,\ q\ge0),\qquad e^{2\mathsf l_\nu(u)}\le1+C_\nu e^{-2\nu u}\quad(u\ge0,\ 0<\nu\le2), \tag{S26}$$

where $C_\nu=2^{2/\nu}-1$; the second inequality is the convexity of $X\mapsto(1+X)^{2/\nu}$ on $[0,1]$. Let $L=\mathsf l_{T_-}(0)=\frac{\log2}{T_-}$, $\mathfrak e_*=1.6\cdot10^{-4}$,

$$\varepsilon_1=\frac{\mathfrak e_*}{T_+}+\frac{2\,(\mathfrak e_*+0.2\,\Phi(0.2-a))}{T_-T_+},\qquad\varepsilon_2=\frac{e^{2\varepsilon_1}-1}{T_-}+2C_{T_-}e^{2\varepsilon_1}\,b\,e^{-2T_-b},$$
$$\varepsilon_z=\max\Big\{\tfrac43\varepsilon_2,\ \varepsilon_1+\mathsf l_{T_-}\Big(\frac{T_-b-L-\varepsilon_1}{T_+}\Big)\Big\},\qquad z_0=\frac{T_-b-0.1}{T_+},\quad z_1=\frac{T_-b+0.1}{T_+},$$
$$\varepsilon_3=\frac{e^{8\varepsilon_2/3}-1}{T_+}+2C_{T_-}e^{8\varepsilon_2/3}z_1e^{-2T_-z_0}+2(b-z_0)\,e^{-2T_-z_0+2L+2\varepsilon_1},$$
$$\varepsilon_4=\frac{e^{2\varepsilon_3}-1}{T_+}+2C_{T_+}e^{2\varepsilon_3}\,b\,e^{-2T_+b}+2\,\frac{2Tb+0.1}{T_-}\,e^{-2(T_-b-\mathsf l_{T_+}(0)-\varepsilon_3-0.1)}, \tag{S27}$$
$$\varepsilon_y=\max(\varepsilon_3,\varepsilon_4)+\mathsf l_{T_+}(b-1),\qquad\varepsilon_j=\frac12\Big(\frac{\varepsilon_y}{T_-}+\frac{\varepsilon_z}{T_+}\Big),\qquad\varepsilon_m=\varepsilon_1+\tfrac43\varepsilon_2+\varepsilon_3+\varepsilon_4+4\varepsilon_j,$$
$$j_0=\frac{2Tb}{1-T^2},\qquad j_+=j_0+\varepsilon_j .$$

(For $a=7$ and $T=\frac19$, rounded up: $\varepsilon_1=0.0005$, $\varepsilon_2=0.0013$, $\varepsilon_3=0.006$, $\varepsilon_4=0.011$, $\varepsilon_j=0.007$, $\varepsilon_m=0.05$.) The program checks

$$▸\ 0.2-\mathfrak e_*-0.2\,\Phi(0.2-a)>T_+\operatorname{artanh}T,\quad▸\ T_-b-L-\varepsilon_1-T_+>1,\quad▸\ \varepsilon_2<\tfrac12,\quad▸\ \varepsilon_z<0.1,$$
$$▸\ \mathsf l_{T_+}(b)+\varepsilon_4<0.1,\quad▸\ \varepsilon_3+\mathsf l_{T_+}(0)<1,\quad▸\ \varepsilon_3+\mathsf l_{T_+}(b-1)<0.02,\quad▸\ \varepsilon_j<0.04 . \tag{S28}$$

On $I$ let

$$m(\sigma)=\begin{cases}T_-\sigma-\mathsf l_{T_-}(b-\sigma)-\varepsilon_m&0\le\sigma\le b,\\T_+(|\sigma|-j_+)-\mathsf l_{T_-}(h-b-|\sigma|)-\varepsilon_m&b-h\le\sigma<0,\end{cases} \tag{S29}$$

and let $m$ be continued with period $h$; $m^+=\max(m,0)$.

**Lemma S.8.** *Let (S28) be true. Then:*

*(a) $T_-\sigma-\mathsf l_{T_-}(b-\sigma)-\varepsilon_1\le w(\sigma)\le T_-\sigma-\mathsf l_{T_-}(b-\sigma)+\mathsf l_{T_-}(b)$ for $0\le\sigma\le b$.*

*(b) $|T_+(z-b)-T_-b|\le\varepsilon_z$; so $z_0\le z-b\le z_1$.*

*(c) $w(z-v)\ge T_+v-\mathsf l_{T_-}(z-b-v)-\frac43\varepsilon_2$ for $0\le v\le z-b$.*

*(d) $-w(z+v)\ge T_+v-\mathsf l_{T_+}(b-v)-\varepsilon_3$ for $0\le v\le b$.*

*(e) Let $y_-=2h-z-b$. Then $|T_-y_--T_+b|\le\varepsilon_y$, and $-w(-v)\ge T_-v-\mathsf l_{T_+}(y_--v)-\varepsilon_4$ for $0\le v\le y_-$.*

*(f) Let $j=h-z$. Then $|j-j_0|\le\varepsilon_j$, $|h-\frac{2b}{1-T^2}|\le\varepsilon_j$ and $|h-b-\frac{1+T^2}{1-T^2}b|\le\varepsilon_j$.*

*(g) $|w|\le1.12\,b$; and $|w(\sigma)|$, $|w(\sigma+h)|$ are at most $T_+(|\sigma|+j_+)$ for all $\sigma$.*

*(h) $\min(|w(\sigma)|,|w(\sigma+h)|)\ge m^+(\sigma)$ for all $\sigma$. If $\sigma\in I$ and $m(\sigma)>0$, then $w(\sigma)$ and $-w(\sigma+h)$ have the sign of $\sigma$.*

*Proof.* We often use that by (S21), for an interval $[u,v]$,

$$w(v)-w(u)=T_-(v-u)-\int_{u-b}^{v-b}(1+N)=-T_+(v-u)+\int_{u-b}^{v-b}(1-N) . \tag{S30}$$

*(a)* $w(\sigma)=T_-\sigma-\int_{-b}^{\sigma-b}(1+N)$. Since $w'<T_-$, $w(-v)\ge-T_-v$ for $v\ge0$; so the integral is at least $\int_{b-\sigma}^b(1-\tanh T_-v)dv=\mathsf l_{T_-}(b-\sigma)-\mathsf l_{T_-}(b)$. This is the upper bound. For the lower bound we go back to the time $s$: by (S20) the integral is $\frac1{T_+}\int_{s_1-a}^{s_1-a+(1-T^2)\sigma}F\,ds$ with $F=\Phi(x)$. By Section 4.2 of `extension.md` $F(s)\ge\Phi(s)$ for $s\le0$ and $\int_{-a}^0(F-\Phi)=\mathfrak e\le\mathfrak e_*$ (see Section S6.7 for this number), and $F(s)\le\Phi(s)$ for $s\ge0$ because of $x'\le1$. So the integral is at most $\frac1{T_+}[\mathfrak e_*+\int\Phi(s)ds]$ over the same interval. By (S20), for $s=s_1+(1-T^2)\sigma'$, $\Phi(s)=\frac1{T_-}[1+\tanh(T_-\sigma'+\kappa_1)]$ with $\kappa_1=\frac{s_1}{T_+}-\operatorname{artanh}T=\frac{s_1-x(s_1)}{T_+}$. Hence the integral is at most $\frac{\mathfrak e_*}{T_+}+\mathsf l_{T_-}(b-\sigma-\frac{\kappa_1}{T_-})\le\frac{\mathfrak e_*}{T_+}+\mathsf l_{T_-}(b-\sigma)+\frac{2\kappa_1}{T_-}$ if $\kappa_1\geq0$. Here $s-x(s)=\int_{-a}^{s-a}F\in[0,\mathfrak e_*+s\,\Phi(s-a)]$ for $0\le s\le a$. By the first condition in (S28) $x(0.2)>T_+\operatorname{artanh}T$, so $s_1<0.2$ and $0\le T_+\kappa_1\le\mathfrak e_*+0.2\,\Phi(0.2-a)$.

*(b)* Let $0\le v\le b$. By (S30) $w(b+v)=w(b)-T_+v+\int_0^v(1-N)$. By (a), (S26) and $q=\mathsf l_{T_-}(b-\sigma)+\varepsilon_1$

$$1-\tanh T_-\sigma\le1-N(\sigma)\le1-\tanh T_-\sigma+2e^{-2T_-\sigma}\big[(e^{2\varepsilon_1}-1)+e^{2\varepsilon_1}C_{T_-}e^{-2T_-(b-\sigma)}\big],\qquad0\le\sigma\le b, \tag{S31}$$

where the left inequality follows from $w'<T_-$. The integral of the last term over any part of $[0,b]$ is at most $\varepsilon_2$. With (a) for $\sigma=b$, where $\mathsf l_{T_-}(0)=L$,

$$T_-b-T_+v-\mathsf l_{T_-}(v)-\varepsilon_1\le w(b+v)\le T_-b-T_+v+\mathsf l_{T_-}(b)-\mathsf l_{T_-}(v)+\varepsilon_2 . \tag{S32}$$

For $0\le v\le1$, $w(b+v)\ge w(b)-T_+\ge T_-b-L-\varepsilon_1-T_+>1$; in particular $z>b$. Let $z\le2b$. Then $v=z-b$ in (S32) and $\mathsf l_{T_-}(b)\le\mathsf l_{T_-}(v)$ give $T_+(z-b)\le T_-b+\varepsilon_2$. Moreover $w(b)\ge T_-b-L-\varepsilon_1$ and $w'>-T_+$ give $z-b\ge(T_-b-L-\varepsilon_1)/T_+$, so the left inequality in (S32) gives $T_+(z-b)\ge T_-b-\varepsilon_z$. Let $z>2b$. Then $0<w(2b)\le-2Tb+\varepsilon_2$. For $0\le t\le1$, $w'(2b+t)=-(N(b+t)+T)<-\tanh1-T$. So $z-2b\le w(2b)/(\tanh1+T)<1$, and $T_+(z-b)-T_-b=2Tb+T_+(z-2b)$ is positive and at most $\varepsilon_2-w(2b)+T_+(z-2b)\le\varepsilon_2+(1-\tanh1)(z-2b)\le\big(1+\frac{1-\tanh1}{\tanh1}\big)\varepsilon_2\le\frac43\varepsilon_2$.

*(c)* By (S30) $w(z-v)=T_+v-\int_{z-b-v}^{z-b}(1-N)$. The part of the integral over $\sigma\le b$ is at most $\mathsf l_{T_-}(z-b-v)+\varepsilon_2$ by (S31). If $z-b>b$, then $1-N\le1-\tanh1$ on $[b,z-b]$, and this interval has at most the length $\varepsilon_2/\tanh1$; so the other part is at most $\frac13\varepsilon_2$.

*(d)* By (S30) $-w(z+v)=T_+v-\int_{b-v}^b(1-N(z-u))du$. For $u\le z-b$ we use (c), (S26) with $y=T_+u$, $q=\mathsf l_{T_-}(z-b-u)+\frac43\varepsilon_2$ and $T_+u\ge T_-u$:

$$1-N(z-u)\le1-\tanh T_+u+2e^{-2T_+u}(e^{8\varepsilon_2/3}-1)+2C_{T_-}e^{8\varepsilon_2/3}e^{-2T_-(z-b)} .$$

The integral over $u$ is at most $\mathsf l_{T_+}(b-v)$ plus the first two terms of $\varepsilon_3$. For $z-b<u\le b$ the argument $z-u$ is in $[z-b,b]$, and by (a) $1-N\le2e^{-2w}\le2e^{-2(T_-z_0-L-\varepsilon_1)}$ there. This part has at most the length $b-z_0$.

*(e)* For $\sigma\in[z,z+b]$ we have $\sigma-b\in[0,z]$, so $N(\sigma-b)\ge0$ and $w'(\sigma)<0$. Hence $w(z+b)<0$, $2h>z+b$ and $y_->0$. By periodicity and (S30) $-w(-v)=T_-v-\int_{-b-v}^{-b}(1+N)=T_-v-\int_{y_--v}^{y_-}(1+N(z+u))\,du$. For $0\le u\le b$ (d) and (S26) give as before $1+N(z+u)\le1-\tanh T_+u+2e^{-2T_+u}[(e^{2\varepsilon_3}-1)+e^{2\varepsilon_3}C_{T_+}e^{-2T_+(b-u)}]$. For $b\le u\le b+\frac{2Tb+0.1}{T_-}=:y_1$, $w'<T_-$ and (d) give $-w(z+u)\ge T_+b-\mathsf l_{T_+}(0)-\varepsilon_3-T_-(u-b)\ge T_-b-\mathsf l_{T_+}(0)-\varepsilon_3-0.1$, and $1+N\le2e^{-2|w|}$. So

$$\int_{u_0}^{u_1}(1+N(z+u))\,du\le\mathsf l_{T_+}(u_0)-\mathsf l_{T_+}(u_1)+\varepsilon_4\quad(0\le u_0\le u_1\le y_1);\qquad\int_0^{u_1}(1+N(z+u))\,du\ge\mathsf l_{T_+}(0)-\mathsf l_{T_+}(u_1), \tag{S33}$$

the latter because $-w(z+u)\le T_+u$. Similarly $-w(z+b)=T_+b-\int_0^b(1-N(z-u))du$ with $w(z-u)\le T_+u$ gives $-w(z+b)\le T_+b-\mathsf l_{T_+}(0)+\mathsf l_{T_+}(b)$. Hence, by (S30), for $u_1\le y_1$

$$w(z+b+u_1)=w(z+b)+T_-u_1-\int_0^{u_1}(1+N(z+u))\,du\ge-T_+b+T_-u_1-\mathsf l_{T_+}(b)-\varepsilon_4 .$$

For $u_1=y_1$ the right-hand side is $0.1-\mathsf l_{T_+}(b)-\varepsilon_4>0$. So $y_-<y_1$, which proves the bound for $-w(-v)$, and $u_1=y_-$, $w(2h)=0$ gives $T_-y_-\le T_+b+\mathsf l_{T_+}(b)+\varepsilon_4$. In the other direction (d) for $v=b$ and the last inequality in (S33) give $0\le-T_+b+\varepsilon_3+T_-y_-+\mathsf l_{T_+}(y_-)$. Finally $-w(z+b)\ge T_+b-1$ by (d) and (S28), and $w'<T_-$, so $T_-y_-\ge T_+b-1$ and $y_-\ge b-1+\frac{T(2b-1)}{T_-}\ge b-1$. So $\mathsf l_{T_+}(y_-)\le\mathsf l_{T_+}(b-1)$.

*(f)* $j=\frac12[y_--(z-b)]$, $h=\frac12[2b+(z-b)+y_-]$, and $\frac{T_+}{T_-}-\frac{T_-}{T_+}=\frac{4T}{1-T^2}$, $\frac{T_+}{T_-}+\frac{T_-}{T_+}=\frac{2(1+T^2)}{1-T^2}$.

*(g)* On $[0,b]$ $w\le T_-\sigma\le T_-b$, and on $[b,z]$ $w$ decreases, because $N(\sigma-b)\ge0$. On $[z,z+b]$ $-w(\sigma)\le T_+(\sigma-z)\le T_+b$. Let $\sigma_1$ be the minimum point of $w$ in $(z,2h)$. Then $w(\sigma_1-b)=-\operatorname{artanh}T$, and $-w'=N(\sigma-b)+T\in[0,T]$ between $z+b$ and $\sigma_1$. By (d) and (S28) $-w(z+v)\ge T_+v-0.02$ for $v\le1$, so $\sigma_1-b-z\le\frac{0.112+0.02}{T_+}<0.14$ and $-w(\sigma_1)\le T_+b+0.14\,T\le1.12b$, because $T_+\le\frac{10}9$ and $b\ge7$. The second claim follows from $|w'|<T_+$, $w(0)=0$, $w(z)=0$, $z=h-j$ and $|j|\le j_+$.

*(h)* By periodicity let $\sigma\in I$. We have $z+b+y_-=2h$, so $y_-=h-b+j$.

*$\sigma\ge0$.* The bound for $w(\sigma)$ is (a). We have $\sigma+h=z+(\sigma+j)$. Let first $0\le\sigma+j\le b$ and $u=b-\sigma$. By (d) $-w(\sigma+h)-m(\sigma)\ge T_+j+2T\sigma+\mathsf l_{T_-}(u)-\mathsf l_{T_+}(u-j)+\varepsilon_m-\varepsilon_3$. If $j\ge0$, then $\mathsf l_{T_+}(u-j)\le\mathsf l_{T_+}(u)+j\le\mathsf l_{T_-}(u)+j$, and the sum is at least $\varepsilon_m-\varepsilon_3\geq0$. If $j<0$, then $|j|\le\varepsilon_j$, $\mathsf l_{T_+}(u-j)\le\mathsf l_{T_-}(u)$, and the sum is at least $\varepsilon_m-\varepsilon_3-2\varepsilon_j\geq0$. If $\sigma+j<0$, then $\sigma<\varepsilon_j$ and $m(\sigma)<0$. There remains the case $\sigma+j>b$, $0\le u<j$. Then $\sigma+h=2h-v$ with $v=h-b+u\le y_-$, and by (e), $y_--v=j-u$ and $h-2b\ge-\varepsilon_j$,

$$-w(\sigma+h)-m(\sigma)\ge T_-(h-2b)+\kappa(u)+\varepsilon_m-\varepsilon_4\ge\kappa(u)+3\varepsilon_j,\qquad\kappa(u)=2T_-u+\mathsf l_{T_-}(u)-\mathsf l_{T_+}(j-u) .$$

Here $\kappa(0)\ge0$ and $\kappa'(u)=-2T+\tanh T_-u+\tanh T_+(j-u)\ge-2T+\tanh T_-j$ for $0\le u\le j$, because $\tanh$ is subadditive on $[0,\infty)$. If $\tanh T_-j\ge2T$, then $\kappa\ge0$. Otherwise $j\le\frac{\operatorname{artanh}2T}{T_-}\le2.3\,T$, so $2Tb-\varepsilon_j\le j_0-\varepsilon_j\le j$ gives $T\le\frac{\varepsilon_j}{2b-2.3}\le\frac{\varepsilon_j}{11}$, and $\kappa\ge-2Tj\ge-\varepsilon_j$.

*$\sigma=-v<0$.* First, $w(-v+h)=w(z-(v-j))$. If $v<j$, then $m(-v)<0$. If $v\ge j$, then by (c) with $z-b-(v-j)=h-b-v$ $w(h-v)\ge T_+(v-j)-\mathsf l_{T_-}(h-b-v)-\frac43\varepsilon_2\ge m(-v)$. Second, for $v\le y_-$ (e) gives

$$-w(-v)-m(-v)\ge-2Tv+T_+j_++\mathsf l_{T_-}(h-b-v)-\mathsf l_{T_+}(h-b-v+j)+\varepsilon_m-\varepsilon_4 .$$

By (f) $2Tv\le2T(h-b)\le\frac{1+T^2}{1-T^2}2Tb+2T\varepsilon_j\le(1+T)j_0+2T\varepsilon_j\le T_+j_+$. The difference of the two functions $\mathsf l$ is nonnegative for $j\ge0$ and at least $-|j|\ge-\varepsilon_j$ for $j<0$. So the sum is nonnegative. The case $v>y_-$ occurs only for $j<0$, with $v-y_-\le|j|\le\varepsilon_j$. Then $-w(-v)\ge-w(-y_-)-T_+\varepsilon_j\ge T_-y_--\mathsf l_{T_+}(0)-\varepsilon_4-T_+\varepsilon_j\ge T_-v-\mathsf l_{T_+}(0)-\varepsilon_4-2\varepsilon_j$, and $\mathsf l_{T_-}(h-b-v)\ge\mathsf l_{T_-}(\varepsilon_j)\ge\mathsf l_{T_+}(0)-\varepsilon_j$; with $-2Tv+T_+j_+\ge0$ again $-w(-v)\ge m(-v)$. The signs follow from these inequalities. ∎

### S6.4 The sum $D(\sigma)=w(\sigma)+w(\sigma+h)$

*Auxiliary functions.* Let $\hat g=\operatorname{sech}^2(m^+)$, a function of period $h$. By Lemma S.8(h) it bounds $\operatorname{sech}^2w(\sigma)$ and $\operatorname{sech}^2w(\sigma+h)$. Let $I^+=[-b-j_+-\frac1{10},\,h-b+\frac1{10}]$; it contains $I$ and $[-b-j_+,-b+\varepsilon_j]$. Let

$$G(\sigma)=\Big|\int_{-b}^{\sigma-b}\hat g\Big|,\qquad\Gamma_*=\int_{I^+}\hat g,\qquad K_\pm=\tfrac12\int_{I^+\cap\{\pm\sigma>0\}}\hat g\,|\sigma|\,d\sigma,\qquad\tau_*\ge\sup_{-j_+\le\zeta_0\le\varepsilon_j}\int_{I^+}\hat g(\sigma)\Big|\int_{\zeta_0-b}^{\sigma-b}\hat g\Big|d\sigma,$$
$$K(\sigma)=\tfrac12\int_{-b}^{\sigma-b}\hat g(\sigma')|\sigma'|d\sigma'\quad(0\le\sigma\le b),\qquad K(-v)=\tfrac12\int_{h-b-v}^{h-b}\hat g(\sigma')\,|\sigma'|\,d\sigma'\quad(0\le v\le h-b),$$
$$W_0=T_-b-0.1-2.3\,\varepsilon_j-L-\varepsilon_m,\qquad W_1=T_-z_0-L-\varepsilon_m,\qquad\varepsilon_\kappa=2e^{-2W_0};\qquad▸\ W_0>1,\ W_1>1 .$$

($\tau_*$ is a small number: $\hat g$ is concentrated near $\sigma=0$, modulo $h$, and the inner integral is small there.) At the ends of $I$ we have $m\ge W_0$: $m(b)=T_-b-L-\varepsilon_m$ and $m(b-h)=T_+(h-b-j_+)-L-\varepsilon_m$, where $h-b-j_+=(z-b)+(j-j_+)\ge z_0-2\varepsilon_j$ and $T_+z_0=T_-b-0.1$.

By (S21) $D$ has the period $h$ and $D'(\sigma)=-2T-2N_e(\sigma-b)$. Moreover

$$N_e=kD,\qquad k=\tfrac12\int_0^1\operatorname{sech}^2(G_t)\,dt,\quad G_t=(1-t)\,w(\sigma)-t\,w(\sigma+h);\qquad0\le k\le\tfrac12\hat g ; \tag{S34}$$

for $m(\sigma)>0$ the numbers $w(\sigma)$ and $-w(\sigma+h)$ have the same sign, so $|G_t|\ge m$. As $G_t'\le(1-t)T_-+tT_+=1-T+2tT$, and $G_t$ goes from a value $\le-W_0$ to a value $\ge W_0$ on $I$,

$$\int_Ik\ge\frac12\int_0^1\frac{2\tanh W_0}{1-T+2tT}\,dt=\frac{\operatorname{artanh}T}T\tanh W_0\ge1-\varepsilon_\kappa .$$

Finally $\int_IkD=h\langle N_e\rangle=-Th$, because the mean value of $N$ is $-T$.

**Lemma S.9.** *Let (S28) be true, $d_0=\frac{h+2K_-}{1-\varepsilon_\kappa}$, $\mathfrak D=\frac1T\sup|D|$, $\mathfrak f=\big(1+\frac{1+\sup_IG}{2(1-\varepsilon_\kappa)}\big)\tau_*$, and let $\mathfrak D_0$ be the supremum of the two maxima in (S35) over $0\le\sigma\le b$, $0\le v\le h-b$. If $▸\ \mathfrak f<\frac12$, $▸\ 4K_+\le h$ and $▸\ h-2K_+-\frac12\tau_*\frac{\mathfrak D_0}{1-\mathfrak f}>0$, then $\mathfrak D\le\frac{\mathfrak D_0}{1-\mathfrak f}$ and*

$$|D(\sigma)|\le T\,\big[\max\{d_0+2\sigma+4K(\sigma),\ d_0(G(\sigma)-1)-2\sigma+4K(\sigma)\}+\mathfrak f\,\mathfrak D\big],$$
$$|D(-v)|\le T\,\big[\max\{d_0(1+G(-v))-2v+4K(-v),\ 2v\}+\mathfrak f\,\mathfrak D\big] \tag{S35}$$

*for $0\le\sigma\le b$ and for $0\le v\le h-b$.*

*Proof.* For all $\sigma$

$$D(\sigma)=D(0)-2T\sigma-2\int_{-b}^{\sigma-b}kD . \tag{S36}$$

Insert this into $-Th=\int_IkD$: $D(0)\int_Ik=-Th+2T\int_Ik\sigma+2\int_Ik(\sigma)\int_{-b}^{\sigma-b}kD$. The second term is in $[-2TK_-,2TK_+]$, and the third one is at most $\frac12\tau_*T\mathfrak D$ in absolute value because of $k\le\frac12\hat g$. So

$$D(0)<0\ \Rightarrow\ |D(0)|\le T\Big[d_0+\frac{\tau_*\mathfrak D}{2(1-\varepsilon_\kappa)}\Big],\qquad D(0)\ge0\ \Rightarrow\ |D(0)|\le T\,\frac{\tau_*\mathfrak D}{2(1-\varepsilon_\kappa)} ;$$

the second statement uses $2K_+\le h$.

Now insert (S36) into the integral in (S36). For $0\le\sigma\le b$

$$D(\sigma)=D(0)\Big(1-2\int_{-b}^{\sigma-b}k\Big)-2T\sigma+4T\int_{-b}^{\sigma-b}k(\sigma')\sigma'd\sigma'+4\int_{-b}^{\sigma-b}k(\sigma')\int_{-b}^{\sigma'-b}kD\;d\sigma' .$$

$2\int k$ is between $0$ and $G(\sigma)$, the third term is at most $4TK(\sigma)$ and the last one at most $\tau_*T\mathfrak D$ in absolute value. For $\sigma=-v$ we use the periodicity of $kD$ and write the integral in (S36) as an integral over $[h-b-v,h-b]$, where we insert (S36):

$$D(-v)=D(0)\Big(1+2\int_{h-b-v}^{h-b}k\Big)+2Tv-4T\int_{h-b-v}^{h-b}k(\sigma')\sigma'd\sigma'-4\int_{h-b-v}^{h-b}k(\sigma')\int_{-b}^{\sigma'-b}kD\;d\sigma' ;$$

here $\sigma'\ge0$. If $D(0)<0$, these two formulas give (S35). If $D(0)\ge0$, they give

$$|D(\sigma)|\le T\,[2\sigma+4K(\sigma)+\mathfrak f\,\mathfrak D],\qquad|D(-v)|\le T\,\big[\max\{2v,4K(-v)\}+\mathfrak f\,\mathfrak D\big] .$$

Here $2\sigma+4K(\sigma)$ and $2v$ are at most $\mathfrak D_0$ by the definition of $\mathfrak D_0$, and so is $4K(-v)\le4K_+\le h\le d_0$ (the first maximum for $\sigma=0$). So in both cases $\mathfrak D\le\mathfrak D_0+\mathfrak f\,\mathfrak D$, and as $\mathfrak D$ is finite, $\mathfrak D\le\frac{\mathfrak D_0}{1-\mathfrak f}$. Now the last condition of the lemma and the bounds for the three terms of $D(0)\int_Ik$ show that $D(0)<0$. Hence (S35) is true. ∎

As a consequence

$$|N_e|\le\bar N_e:=\min\{\tfrac12\hat g\,\bar D,\ e^{-2m^+}\}, \tag{S37}$$

where $\bar D$ is the function of period $h$ given on $I$ by the right-hand sides of (S35) (with the bound for $\mathfrak D$). The second bound: if $m(\sigma)>0$, then $|N_e|=\frac12\big||\tanh w(\sigma)|-|\tanh w(\sigma+h)|\big|\le\frac12(1-\tanh m)\le e^{-2m}$.

### S6.5 The derivative with respect to $b$

Let $\zeta=\partial w-w$ (with the convention for $\partial$ in Section S6.2), $\varphi(u)=u\operatorname{sech}^2u$. Then $\partial N=\operatorname{sech}^2(w)\,(w+\zeta)=\varphi(w)+\zeta\operatorname{sech}^2w$. We apply $\partial$ to $\partial_\theta W(\theta)=-h\,[N+T]_{\theta-r}$ and use $\partial h=(1-\chi)h$, $\partial r=\chi r$ and $h\,\partial_\theta N(\theta)=h^2N'(\sigma)$, $rh=b$. The result is

$$\zeta'(\sigma)=-\big[\varphi(w)+\zeta\operatorname{sech}^2w\big](\sigma-b)+\chi\,\big[b\,N'(\sigma-b)-w'(\sigma)\big],\qquad\zeta(0)=0 . \tag{S38}$$

**From now on let $\chi>0$.** (For $\chi\le0$ the inequality $\chi<\delta$ is clear as soon as $\delta>0$ is known, see Section S6.6.) Let $\beta_0=\min(b-j_+,z_0)$,

$$R_0=2.24\,b\Big[\int_{I^+}\hat g(\sigma)\,e^{-2m^+(\sigma-b)}d\sigma+\int_{I^+\cap\{|\sigma|\ge\beta_0\}}\hat g\Big],\qquad\eta_1=(2W_1+1)e^{-2W_1},\qquad K_*=T_+\big(2K_++2K_-+j_+\Gamma_*\big) .$$

**Lemma S.10.** *Let (S28) be true and $▸\ (2+\Gamma_*)\tau_*<\frac12$. Then $\sup|\zeta|\le\mathfrak z_0+\chi\,\mathfrak z_1$ with*

$$\mathfrak z_0=\frac{L+(2+\Gamma_*)\big[\frac{\eta_1+R_0}{T_-}+1.12\,b\,\tau_*\big]}{1-(2+\Gamma_*)\tau_*},\qquad\mathfrak z_1=\frac{(2+\Gamma_*)\big[1.12\,b\,\tau_*+3.12\,b+K_*\big]}{1-(2+\Gamma_*)\tau_*} . \tag{S39}$$

*Proof.* Let $\Psi(u)=u\tanh u-\log\cosh u$. Then $\Psi'=\varphi$, $0\le\Psi<\log2$, $\Psi$ is even, and $\log2-\Psi(u)\le(2|u|+1)e^{-2|u|}$, a decreasing function of $|u|$.

*One passage through a zero.* Let either $\sigma_0=0$ and $0\le\sigma\le\max(h,z)$, or $\sigma_0=z$ and $z\le\sigma\le2h$. By (S38)

$$\zeta(\sigma)=\zeta(\sigma_0)-\int_{\sigma_0-b}^{\sigma-b}\big[\varphi(w)+\zeta\operatorname{sech}^2w\big]+\chi\big[b\,N(\sigma-b)-b\,N(\sigma_0-b)-w(\sigma)\big] . \tag{S40}$$

The interval of integration is in $I^+$, for $\sigma_0=z$ after a shift by $h$: in the first case it is in $[-b,h-b+\varepsilon_j]$, in the second one the shifted interval begins at $-j-b$ and ends at most at $h-b$. In both cases $\hat g$ bounds $\operatorname{sech}^2w$.

(1) *The integral of $\varphi(w)$.* We claim $\big|\int\varphi(w)\big|\le\frac{\log2+R_0}{T_-}$, and for $\sigma_0=0$, $\sigma=z$ even $\big|\int\varphi(w)\big|\le\frac{\eta_1+R_0}{T_-}$.

Let $\sigma_0=0$. By (S21) $T_-\varphi(w)=\varphi(w)w'+\varphi(w)(1+N(\cdot-b))$, so

$$T_-\int_{-b}^{\sigma-b}\varphi(w)=\Psi(w(\sigma-b))-\Psi(w(-b))+\int_{-b}^{\sigma-b}\varphi(w(\sigma'))\,\big(1+N(\sigma'-b)\big)\,d\sigma' .$$

The last integral is at most $R_0$: we have $|\varphi(w)|\le1.12\,b\,\hat g$. If $|\sigma'|<\beta_0$, then $\sigma'-b\in[z-2h,0]$, because $\beta_0\le z_0\le b-0.1$ and $y_-=h-b+j\ge b-2\varepsilon_j$ by (f); so $w(\sigma'-b)\le0$ and $1+N(\sigma'-b)\le2e^{-2m^+(\sigma'-b)}$. If $|\sigma'|\ge\beta_0$ we use $1+N\le2$. This proves the first claim. For the second one it remains to see that $|w(-b)|\ge W_1$ and $|w(z-b)|\ge W_1$. By (e) $-w(-b)\ge T_-b-L-\varepsilon_4$ if $b\le y_-$; otherwise $b-y_-\le2\varepsilon_j$, and (e) for $v=y_-$ and $w'>-T_+$ give $-w(-b)\ge T_-b-L-\varepsilon_4-5\varepsilon_j$. By (a) $w(z-b)\ge T_-z_0-L-\varepsilon_1$ if $z-b\le b$; otherwise $w(z-b)\ge w(b)-\frac43T_+\varepsilon_2\ge T_-b-L-\varepsilon_1-\frac32\varepsilon_2$. All these numbers are at least $W_1$, because $T_-(b-z_0)\ge0.08$ and $\varepsilon_j<0.04$.

Let $\sigma_0=z$. Then $T_+\varphi(w)=-\varphi(w)w'+\varphi(w)(1-N(\cdot-b))$. We write $\sigma'=h+\sigma''$. If $|\sigma''|<\beta_0$, then $\sigma'-b\in[0,z]$, because $\beta_0\le b-0.1\le h-b$ and $\beta_0\le b-j$; so $w(\sigma'-b)\ge0$ and $1-N(\sigma'-b)\le2e^{-2m^+(\sigma''-b)}$. The rest is as before, with $T_+\ge T_-$.

(2) *The integral of $\zeta\operatorname{sech}^2w$.* (S40) is true for all $\sigma$. With $\sigma'$ in place of $\sigma$ it gives

$$|\zeta(\sigma')-\zeta(\sigma_0)|\le(1.12\,b+\sup|\zeta|)\,\Big|\int_{\sigma_0-b}^{\sigma'-b}\hat g\Big|+\chi\Big[b\,T_+\Big|\int_{\sigma_0-b}^{\sigma'-b}\hat g\Big|+|w(\sigma')|\Big] .$$

With Lemma S.8(g), $T_+\le1.12$ and the definitions of $\tau_*$ and $K_*$ we find $\int|\zeta-\zeta(\sigma_0)|\operatorname{sech}^2w\le(1.12\,b+\sup|\zeta|)\,\tau_*+\chi\,(1.12\,b\,\tau_*+K_*)$.

(3) The last bracket in (S40) is at most $2b+1.12\,b$ in absolute value.

Let $\mathcal R=\frac{\eta_1+R_0}{T_-}+(1.12b+\sup|\zeta|)\,\tau_*+\chi\,(1.12b\,\tau_*+K_*+3.12b)$. For $\sigma_0=0$ we get, with $\zeta(0)=0$, $|\zeta|\le L+\mathcal R$ on $[0,\max(h,z)]$ and $|\zeta(z)|\le\mathcal R$. For $\sigma_0=z$ we get $|\zeta|\le|\zeta(z)|(1+\Gamma_*)+L+\mathcal R\le L+(2+\Gamma_*)\mathcal R$ on $[z,2h]$. As $\zeta$ has the period $2h$, $\sup|\zeta|\le L+(2+\Gamma_*)\mathcal R$, and we solve for $\sup|\zeta|$. ∎

*The even part.* Let $\zeta_e(\sigma)=\zeta(\sigma)+\zeta(\sigma+h)$, a function of period $h$. Adding (S38) at $\sigma$ and at $\sigma+h$ gives

$$\zeta_e'(\sigma)=-\big[F+\kappa\,\zeta_e\big](\sigma-b)+\chi\big[2b\,N_e'(\sigma-b)-D'(\sigma)\big],\qquad\partial N_e=\tfrac12\big(F+\kappa\,\zeta_e\big), \tag{S41}$$

where, with $w_1=w(\sigma)$, $w_2=w(\sigma+h)$, $\zeta_1,\zeta_2$ in the same way,

$$\kappa=\tfrac12\big(\operatorname{sech}^2w_1+\operatorname{sech}^2w_2\big)\le\hat g,\qquad F=\varphi(w_1)+\varphi(w_2)+\tfrac12\big(\operatorname{sech}^2w_1-\operatorname{sech}^2w_2\big)(\zeta_1-\zeta_2) .$$

Since $\varphi$ is odd and $\operatorname{sech}^2$ even, $\varphi(w_1)+\varphi(w_2)=\varphi(w_1)-\varphi(-w_2)$ and $\operatorname{sech}^2w_1-\operatorname{sech}^2(-w_2)$ are differences for two arguments with the difference $w_1+w_2=D$. If $m>0$, then both arguments have the same sign and absolute values $\ge m$. So $|F|\le\bar F$ with

$$\bar F=\min\big\{\bar D\,\varphi_1(m^+),\ 2\varphi_0(m^+)\big\}+\min\big\{\bar D\,g_1(m^+),\ \hat g\big\}\,(\mathfrak z_0+\chi\mathfrak z_1), \tag{S42}$$
$$\varphi_1(m)=\begin{cases}1&m<\frac12\\\min\{1,(8m+1)e^{-2m}\}&m\ge\frac12\end{cases},\qquad\varphi_0(m)=\begin{cases}0.448&m\le0.8\\\min\{0.448,4me^{-2m}\}&m>0.8\end{cases},\qquad g_1(m)=\min\{0.77,8e^{-2m}\},$$

which are nonincreasing functions of $m\ge0$ and bounds for $|\varphi'|$, $|\varphi|$ and $|(\operatorname{sech}^2)'|$ on $|u|\ge m$: $\operatorname{sech}^2u\le4e^{-2|u|}$, $\varphi'=\operatorname{sech}^2u\,(1-2u\tanh u)$, $|1-2u\tanh u|\le\max(1,2|u|)$, $\max|\varphi|=0.4477$, $\max|(\operatorname{sech}^2)'|=\frac4{3\sqrt3}$, $|\varphi'|\le1$. We also have $|\varphi'(u)|\le\operatorname{sech}^2u\,(1+2|u|)$ and $|(\operatorname{sech}^2)'|\le2\operatorname{sech}^2$, and hence with Lemma S.8(g)

$$|F|\le T\,\mathfrak D\,\hat g\,\big(1+2.24\,b+2\mathfrak z_0+2\chi\mathfrak z_1\big) . \tag{S43}$$

**Lemma S.11.** *Let $\mathcal S=\sup|\zeta_e|$, $\mathcal Q=T\mathfrak D\,(1+2.24b+2\mathfrak z_0+2\chi\mathfrak z_1)\,\tau_*$, $\mathcal J=\chi\,(2b+2)\,T\mathfrak D$, and for $\sigma\in I$ let $F_*(\sigma)=\big|\int_{-b}^{\sigma-b}\bar F\big|$. Then*

$$|\zeta_e(0)|\le\frac{\int_I\bar F+\mathcal Q+\tau_*\mathcal S+\Gamma_*\mathcal J}{2(1-\varepsilon_\kappa)},\qquad|\zeta_e(\sigma)|\le|\zeta_e(0)|\,(1+G(\sigma))+F_*(\sigma)+\mathcal Q+\tau_*\mathcal S+(1+\sup_IG)\,\mathcal J\quad(\sigma\in I) . \tag{S44}$$

*Proof.* By (S41) for all $\sigma$

$$\zeta_e(\sigma)-\zeta_e(0)=-\int_{-b}^{\sigma-b}(F+\kappa\zeta_e)+\chi\big[2b\,(N_e(\sigma-b)-N_e(-b))-D(\sigma)+D(0)\big] .$$

The last term is at most $\mathcal J$ in absolute value, because $|N_e|\le\frac12|D|$. We multiply by $\kappa$ and integrate over $I$, or over a part of $I^+$; with (S43) and $\kappa\le\hat g$ we get $\int\kappa\,|\zeta_e-\zeta_e(0)|\le\mathcal Q+\tau_*\mathcal S+\mathcal J\int\hat g$. Since $\zeta_e$, $N_e$ and $D$ have the period $h$, (S41) gives $\int_I(F+\kappa\zeta_e)=0$, that is, $\zeta_e(0)\int_I\kappa=-\int_IF-\int_I\kappa(\zeta_e-\zeta_e(0))$. Here

$$\int_I\kappa\ge\frac12\Big[\frac{2\tanh W_0}{T_-}+\frac{2\tanh W_0}{T_+}\Big]=\frac{2\tanh W_0}{1-T^2}\ge2(1-\varepsilon_\kappa),$$

because $w(\sigma)$ increases from $\le-W_0$ to $\ge W_0$ on $I$ with a slope $\le T_-$, and $-w(\sigma+h)$ with a slope $\le T_+$. This is the first inequality. For the second one insert $\kappa\zeta_e=\kappa\zeta_e(0)+\kappa(\zeta_e-\zeta_e(0))$ into the integral from $-b$ to $\sigma-b$; for $\sigma<0$ shift the interval by $h$, as in the proof of Lemma S.9. ∎

The second inequality in (S44), its supremum over $I$ and the first inequality give a bound for $\mathcal S$, if $▸\ 1-\tau_*-\frac{(1+\sup_IG)\tau_*}{2(1-\varepsilon_\kappa)}>\frac12$. So $|\partial N_e|\le T\,(\mathcal M_0+\chi\mathcal M_1)$ with explicit functions $\mathcal M_0$, $\mathcal M_1$ of period $h$, which are $\frac1{2T}(\bar F+\hat g\,|\zeta_e|)$ with the bounds above, divided into the part without $\chi$ and the factor of $\chi$.

### S6.6 Conclusion

*$E_1$ and $c_e$.* With $\bar n=\frac1T\bar N_e$ we have $|c_e(r)|\le\bar e\,T^2$, $|c_e'(r)|\le\hat e$ and $|E_1|\le T^2(A_0+\chi A_1)$, where

$$\bar e=\langle\bar n\,\bar n(\cdot-b)\rangle,\qquad\hat e=T\,T_+\int_I\bar n\,\hat g(\cdot-b),\qquad A_i=\big\langle\mathcal M_i\,[\bar n(\cdot-b)+\bar n(\cdot+b)]\big\rangle . \tag{S45}$$

For $c_e'$ note $c_e'(t)=-\int_IN_e(\sigma)N_e'(\sigma-th)d\sigma$ and $|N_e'|,|N_o'|\le T_+\hat g$.

*$c_o$.* $c_o(\frac12)=0$, because the shift by $\frac h2$ turns $\langle N_oN_o(\cdot-\frac h2)\rangle$ into its negative. $c_o'(t)=-\int_IN_oN_o'(\cdot-th)$, and $\int_I|N_o'|\le\frac12\int_0^{2h}|N'|\le2$, $|N_o|\le1$. So $|c_o'|\le2$. For $t$ between $r$ and $1-r$ the lag $\beta=th$ is between $b$ and $h-b$, and

$$-c_o'(t)=\int_IN_o(\sigma+\beta)N_o'(\sigma)d\sigma=\int_IN_o'-\int_I\big(1-N_o(\sigma+\beta)\big)N_o'(\sigma)d\sigma .$$

The first integral is $N_o(b)-N_o(b-h)=2N_o(b)\ge2(1-\varepsilon_\kappa)$. For $|\sigma|<\beta_0$ we have $\sigma+\beta\in[0,h]$, because $\beta_0\le\min(b,h-b)$; by Lemma S.8(h) $1-N_o\le2e^{-2m^+}$ on $[0,h]$ (on $[b,h]$ use $N_o(\sigma)=-N_o(\sigma-h)$). So

$$-c_o'(t)\ge2-\vartheta,\qquad\vartheta=2\varepsilon_\kappa+2T_+\Big[\sup_\beta\int_I\hat g\,e^{-2m^+(\cdot+\beta)}+\int_{I^+\cap\{|\sigma|\ge\beta_0\}}\hat g\Big] . \tag{S46}$$

*$\delta$.* Let $▸\ \bar e<\frac12$, $\vartheta<\frac12$. By (S22) $c_o(r)=T^2-c_e(r)>0$. As $c_o(\frac12)=0$ and $c_o$ decreases between $r$ and $\frac12$, $r<\frac12$. So $\delta>0$, and $(1-\frac\vartheta2)\delta\le c_o(r)\le\delta$ gives

$$(1-\bar e)\,T^2\le\delta\le\bar\delta:=\frac{(1+\bar e)\,T^2}{1-\vartheta/2} . \tag{S47}$$

*$E_2$.* Here $N_o(\sigma-b)-N_o(\sigma-(h-b))=\int_b^{h-b}N_o'(\sigma-\beta)d\beta$, and the interval has the length $\delta h$. Moreover $|\partial N_o|=\frac12|\operatorname{sech}^2(w_1)(w_1+\zeta_1)-\operatorname{sech}^2(w_2)(w_2+\zeta_2)|\le\hat g\,[\min\{T_+(|\sigma|+j_+),1.12b\}+\mathfrak z_0+\chi\mathfrak z_1]$. So $|E_2|\le\delta\,(B_0+\chi B_1)$ with

$$B_0=T_+\sup_{\beta}\int_I\hat g\,\big[\min\{T_+(|\sigma|+j_+),1.12b\}+\mathfrak z_0\big]\,\hat g(\cdot-\beta)\,d\sigma,\qquad B_1=T_+\,\mathfrak z_1\sup_\beta\int_I\hat g\,\hat g(\cdot-\beta)\,d\sigma, \tag{S48}$$

$\beta$ between $b$ and $h-b$.

*The final inequality.* The program checks

$$▸\ \frac{A_0}{1-\bar e}+B_0+\bar\delta\Big(\frac{A_1}{1-\bar e}+B_1\Big)<\frac{1-\bar\delta}2\,\big(2-\vartheta-\hat e\big) . \tag{S49}$$

Suppose $\chi\ge\delta$. Then $\chi>0$, $r=\frac{1-\delta}2\ge\frac{1-\bar\delta}2$, $\Gamma\ge2-\vartheta-\hat e$, and by (S24), (S47) and $T^2\le\frac\delta{1-\bar e}$

$$\chi\,\frac{1-\bar\delta}2(2-\vartheta-\hat e)\le|E_1|+|E_2|\le\delta\Big[\frac{A_0}{1-\bar e}+B_0\Big]+\delta\chi\Big[\frac{A_1}{1-\bar e}+B_1\Big]\le\chi\Big[\frac{A_0}{1-\bar e}+B_0+\bar\delta\Big(\frac{A_1}{1-\bar e}+B_1\Big)\Big],$$

which contradicts (S49). So $\chi<\delta$, and $P'(a)>4$ by (S23).

### S6.7 The inequalities

**Lemma S.12** (computer-assisted). *(i) For all $c\in[\frac45,1]$ and all good orbits at $a\ge7$ we have $\mathfrak e\le\mathfrak e_*=1.6\cdot10^{-4}$.*

*(ii) For all $T\in(0,\frac19]$ and $a\ge7$ there are upper bounds for the quantities in Sections S6.3 to S6.6 such that the inequalities marked with ▸ in these sections are true.*

*Proof.* *(i)* The estimates of Sections 4.3 to 4.5 of `extension.md` are valid for every interval of $c$ and every number $a_0$ for which the inequalities marked with ▸ there are true. The program verifies these inequalities for $a_0=7$ and 50 intervals that cover $[\frac45,1]$, with the function `numbers` of the program of Section S3, and the number (4.23) is at most $1.3784\cdot10^{-4}$.

*(ii), $7\le a\le40$.* The program `check_near_one_tail.py` covers $[0,\frac19]\times[7,40]$ with boxes in $(T,a)$. For every box it calculates with balls that contain the values for all points of the box. Each of the two parts $[0,h-b+\frac1{10}]$ and $[0,b+j_++\frac1{10}]$ of $I^+$ is divided into 240 cells of equal length. For every cell it evaluates a lower bound of $m^+$ on the cell and on the cell shifted by $\pm b$ (where $m$ is continued with period $h$; if a ball meets several pieces of the definition, the smallest value is taken), and from this upper bounds for all functions. Integrals are replaced by upper sums, $G$, $K$, $F_*$ by the sums up to the end of the cell, and the suprema over $\beta$ in (S46) and (S48) by the values for the ball that contains all $\beta$. The quantities in Sections S6.3 to S6.6 are calculated in the order in which they are defined, and each of them is replaced by an upper bound for the whole box ($m^+$, $z_0$, $W_0$, $W_1$ by lower bounds), which is formed with the bounds of the preceding ones. This is allowed. The proof of Lemma S.8 remains true if $\varepsilon_1,\dots,\varepsilon_j,\varepsilon_m$ and $j_+$ are larger numbers of this kind, as in the paragraph "Rounding" in Section 4.3 of `extension.md`. All later quantities are used only as bounds in one direction; they do not decrease if the preceding ones increase or $m^+$ decreases (in (S35) the second entry of the first maximum decreases in $d_0$ if $G<1$, but then it is smaller than the first entry). For $\tau_*$ the program uses $\big|\int_{\zeta_0-b}^{\sigma-b}\hat g\big|\le G(\sigma)+(j_++\varepsilon_j)\sup\hat g$, the supremum over $[-b-j_+,-b+\varepsilon_j]$. $\bar D$, $\bar F$, $\mathcal M_i$, $\bar n$ are divided by $T$; the second entries of the minima in (S37) and (S42) are then divided by the lower end of the interval of $T$, and they are omitted if this is $0$. A box for which an inequality is not verified is divided. Result: 960 boxes; the left-hand side of (S49) is at most 0.473, the right-hand side at least 0.9831.

*(ii), $a\ge40$.* Here crude bounds suffice. For fixed $T$ the numbers $\varepsilon_1,\dots,\varepsilon_j,\varepsilon_m$ decrease in $b$ (since $u\,e^{-2u}$ decreases for $u\ge\frac12$), and for $a=40$ the program finds $\varepsilon_m\le0.025$, $\varepsilon_j\le0.004$ and (S28) for all $T\in[0,\frac19]$. Let $\mathsf E=e^{-1.2\,b}$ and $b\ge40$. We list bounds; each of them follows from the preceding ones, because a term $c\,b^n$ may be replaced by $c\,40^{n-n'}b^{n'}$ for $n'\ge n$; the function `large` of the program checks the arithmetic.

1. $L+\varepsilon_m\le0.81$; $j_+\le0.2252\,b$; $2b-0.004\le h\le2.0252\,b$; the length of $I^+$ is at most $2.26\,b$. So $m\ge T_-\sigma-0.81$ and $m\ge T_+(|\sigma|-j_+)-0.81$ on the two parts of $I$, and $\hat g\le\min\{1,4e^{-2m}\}$.
2. *Pairs.* Let $\sigma,\sigma'$ be two points whose distance modulo $h$ is between $b$ and $h-b$, or as in the definition of $\tau_*$ (then $\sigma'$ is between $\zeta_0-b$ and $\sigma-b$). Let $\mathsf m$ be the function that is $T_-\sigma$ and $T_+(|\sigma|-j_+)^+$ on the two parts of $I$, with period $h$. Then $\mathsf m(\sigma)+\mathsf m(\sigma')\ge T_-(b-j_+-0.02)-0.12$: if $\sigma\ge0$ and $\sigma'<0$ in $I$, then $|\sigma'|\ge b-\sigma-0.004$, and the sum is smallest where $|\sigma'|=j_+$; in all other cases one of the two values alone is at least as large. As $T_-(1-\frac{2T}{1-T^2})\ge\frac{31}{45}$, we get $e^{-2(m^+(\sigma)+m^+(\sigma'))}\le e^{2(1.62+0.15)-\frac{62}{45}b}\le\frac1{20}\mathsf E$. So products $\hat g(\sigma)\hat g(\sigma')$ are at most $0.8\,\mathsf E$, and $\hat g(\sigma)e^{-2m^+(\sigma')}\le0.2\,\mathsf E$.
3. *Tails.* For $|\sigma|\ge\beta_0$ in $I^+$ we have $\mathsf m\ge\frac{11}{18}b-0.12$, because $T_+(1-\frac{4T}{1-T^2})\ge\frac{11}{18}$ and $T_--\frac{2T}{T_-}\ge\frac{23}{36}$. So $\hat g\le4e^{1.86-\frac{11}9b}\le11\,\mathsf E$, and $\int_{I^+\cap\{|\sigma|\ge\beta_0\}}\hat g\le25\,b\,\mathsf E$. Similarly $\varepsilon_\kappa\le\mathsf E$ and $\eta_1\le b\,\mathsf E$.
4. $R_0\le58\,b^2\mathsf E$ and $\tau_*\le5\,b^2\mathsf E$. Since $b^n\mathsf E$ decreases for $b\ge\frac n{1.2}$ and $40^{11}e^{-48}<10^{-3}$, all terms with $\tau_*$, $R_0$, $\eta_1$, $\varepsilon_\kappa$ in Lemmas S.9 to S.11 are covered by rounding up the following constants.
5. $\Gamma_*\le j_++4.06\le0.327\,b$, $K_+\le1.35$, $K_-\le0.019\,b^2$, $K(\sigma)\le0.019\,b^2$ and $K(-v)\le1.36$; $d_0\le0.089\,b^2$; $\mathfrak D\le0.032\,b^3$.
6. $\mathfrak z_0\le0.79$, $K_*\le0.127\,b^2$, $\mathfrak z_1\le0.078\,b^3$.
7. $\frac1T|F|\le\hat g\,(0.074\,b^4+\chi\,0.005\,b^6)$ by (S43); in Lemma S.11 and in $\mathcal M_i$ we insert this bound for $\bar F$, which is allowed because $\bar F$ is used there only as a bound for $|F|$; $\frac1T|\zeta_e(0)|\le0.0123\,b^5+\chi\,0.00083\,b^7$; $\frac1T|\zeta_e|\le0.005\,b^6+\chi\,0.00034\,b^8$; $\mathcal M_0\le0.0026\,b^6\hat g$, $\mathcal M_1\le0.00018\,b^8\hat g$; $\bar n\le0.016\,b^3\hat g$.
8. $A_0\le10^{-4}b^9\mathsf E$, $A_1\le10^{-5}b^{11}\mathsf E$, $B_0\le3\,b^2\mathsf E$, $B_1\le0.2\,b^4\mathsf E$, $\bar e\le10^{-3}b^6\mathsf E$, $\hat e\le0.01\,b^4\mathsf E$, $\vartheta\le60\,b\,\mathsf E$.

So the left-hand side of (S49) is less than $10^{-2}$, and the right-hand side is greater than $0.9$. The other inequalities marked with ▸ in Sections S6.4 to S6.6 are clear from the list: the numbers $\tau_*$, $\bar e$, $\vartheta$, $b^3\tau_*$ are less than $10^{-10}$, $h\ge79$, $K_+\le1.35$ (so $4K_+\le h$), and $W_0,W_1\ge0.7b-1>1$. ∎

## S7. Tests (not steps of the proof)

The scripts in `code_slope/tests/` compare the programs and the estimates with calculations of other kinds. *Computed orbits* are solutions in floating point, by time integration or by Newton's method for the delay equation; these calculations use nothing of the programs of the proof. *Second implementation* means that the numbers were calculated again from the formulas of the text, in floating point, with quadrature and searches for maxima on grids in place of interval arithmetic; the bounds of the program must be on the safe side of these numbers. *Planted errors* are changes of single formulas in a copy of a program; the script records whether the program itself or the other tests notice them. The commands are to be executed like those of Section S8; the outputs are in `data_slope/tests/`.

| script and arguments | what is compared | result |
|---|---|---|
| `compare_slope.py 8` | all inequalities of Section S3 with 60 computed orbits (the bound (S6), which is derived from $P'\le4$, with the true value of $P'$ in place of $4$) | all true |
| `recompute_slope.py` | second implementation of all numbers of Section S3, for 90 values of $c$ and $a_1$ | no number on the unsafe side, none more than 5 % away |
| `sample_slope.py 8 data_slope/slope_blocks.jsonl 120` | Section S2: with exact fractions, that the 2304 blocks have no common interior points and have in every part of (S1) together the right area; $P'$ and $L'$ of computed orbits at 360 points in 120 blocks with the results of the run; for 37 cells the error of the centre with its bound, and (S2) calculated again from other formulas | all true; $P'-4$ is at least 0.0014 above the bound of the block |
| `plant_slope.py 8` | 17 errors planted in the programs of Sections S2 and S3 | all noticed |
| `recompute_near.py 8` | second implementation of all numbers of Section S5 in 7 cells, with $H$ from the delay equation instead of (S14) and with derivatives from difference quotients and Cauchy integrals (the sixth derivatives with 400 bits); the bounds of (iv) and of (S17) also at extreme points of the balls | no contradiction |
| `sample_near.py 8 data_slope/near_blocks.jsonl` | Section S5: with exact fractions, that the 154 blocks have no common interior points and have together the area of the region; $(P'-4)/\rho$ of computed orbits at 462 points in all blocks with the result of the run; in 24 cells all coordinates of the orbit and their derivatives with the radii $E$, $\varrho$ | all true; $(P'-4)/\rho$ is at least 0.0920 above the bound of the block |
| `plant_near.py 8` | 38 errors planted in the program of Section S5 | 37 noticed; the other one changes the sum over $\lvert l\rvert>J-N$ in (iii), which is negligible in these cells |
| `recompute_near_tail.py 8 12` | second implementation of all numbers of Sections S6.3 to S6.6 for points and boxes with $7\le a\le40$, and the list for $a\ge40$ at 16 points | no contradiction |
| `compare_near_tail.py 20 8` | the identities (S22), (S24) and all estimates of Section S6 with 23 computed orbits | all true, up to the rounding errors of the computed orbits |
| `plant_near_tail.py 8` | 47 errors planted in the program of Section S6 | 46 noticed; the other one omits the term $\mathcal Q$ of (S44), whose contribution is smaller than the distance between the bound of the program and the number of the second implementation |

## S8. Reproduction

```
cd solution
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=code_extension:code_slope
python3 code_slope/check_slope_tail.py 1000 8                               # Lemma S.4, about 10 s
python3 code_slope/check_near_one_tail.py 8                                 # Lemma S.12, about 40 s
python3 code_slope/certify_slope.py all 16 slope_blocks.jsonl               # Proposition S.1, about 64 hours of CPU time
python3 code_slope/certify_near_one.py all 16 near_blocks.jsonl             # Proposition S.6, about 16 hours of CPU time
python3 code_slope/certify_slope.py alpha 0.5 0.505 0 4.85                  # one block [c_-, c_+] x [alpha_from, alpha_to] with one line for every cell, about 1 minute; it may end earlier (here at 3.339)
python3 code_slope/certify_near_one.py 0 0.005 0 4.5                        # the same for a block [rho_-, rho_+] x [alpha_from, alpha_to], about 2 minutes
```

The tests of Section S7 are in `code_slope/tests/`; for example `python3 code_slope/tests/compare_slope.py 8`. Required: Python 3.12, numpy, scipy (tests), python-flint 0.9.0. The outputs of the runs that are used here are in `data_slope/`, with check sums in `data_slope/SHA256SUMS`. The two long runs were started with earlier copies of `certify_slope.py` and `certify_near_one.py`, which differ from the files in `code_slope/` only in comments, docstrings and (`certify_slope.py`) the texts of three error messages. These copies are in `data_slope/run_programs/`. `near_output.txt` begins with the check sums of the programs that were used. `certify_slope.py` does not print such lines, so `slope_output.txt` does not show by itself which files were loaded; but a referee calculated 48 blocks again with the final programs, drawn at random in all regions (36 of them among those with a short running time), and they agree with `slope_blocks.jsonl` in all digits (`reviews/review8_supplement.md`, Section 4). The bounds for $P'-4$ in the lines of `slope_output.txt` are rounded to the nearest decimal, and the numbers after “error <=” are rounded midpoints of balls, which the program uses only to choose the mesh; the exact ones are in `slope_blocks.jsonl`, and the last column of the table in Section S2 is rounded down from them. [Added during the preparation of this submission: a re-run of a single block of Section S2 or S5 is a check of that block, not a replacement of the stored run; the floating-point centres depend on the version of numpy and its BLAS library and on the number of threads, so a re-run may end a block at a slightly different $\alpha$, with other margins, and that the stored blocks cover the regions is a property of the stored lists in `data_slope/`, checked with exact fractions by `code_slope/tests/sample_slope.py` and `code_slope/tests/sample_near.py`.]
