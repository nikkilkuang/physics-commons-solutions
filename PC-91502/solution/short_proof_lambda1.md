# Short proof for $\lambda=1$: a Wu–Yang far field has no third realization in the class $\mathcal K(S,\eta_0)$

($\mathcal K(S,\eta_0)$: domains of bounded geometry for which $1$ is not close to the Dirichlet spectrum; the exact definition is given below.)

This note is for a reader who wants to check the mechanism quickly. It contains a complete proof, without a computer, of the case $\lambda=1$. The theorem below is a special case of Theorem A(c) of `solution.md` (which also allows near-spherical $D_2,D_3$ with resonant radii), and the corollary is Theorem B(b). The main text treats every $\lambda>0$; for $\lambda\neq1$ the result is weaker (Section 6 below).

[WY] = Chengyu Wu and Jiaqing Yang, arXiv:2612.38270v2.

## Statement

$d\in\{2,3\}$, $\lambda=1$, $q>1$. A *domain* is a bounded open connected set with $C^{2,\alpha}$ boundary ($0<\alpha<1$ fixed) and connected exterior. Lengths are measured in units of $1/(k\sqrt q)$; $\varepsilon=q^{-1/2}$. In these units, with the incident direction rotated to $e_1$, the total field $U_D$ of a domain $D$ satisfies
$$\Delta U+b_DU=0\ \text{ in }\mathbb R^d,\qquad b_D=1\text{ in }D,\quad b_D=\varepsilon^2\text{ outside},\qquad U=e^{i\varepsilon x_1}+\text{outgoing}.\tag{1}$$
($U\in C^1(\mathbb R^d)\cap W^{2,p}_{loc}$, because $\lambda=1$.) Let $b_n=J_n$ for $d=2$ and $b_n=j_n$ for $d=3$. We use $b_0'=-b_1$, $\;b_1'=b_0-\frac{d-1}sb_1$, $\;s\,b_n'+(n+d-2)b_n=s\,b_{n-1}$ $(n\geq1)$.

$D$ is *$\delta$-close to the sphere of radius $s$ about $a$* if $\partial D=\{a+(s+h(\omega))\omega\}$ with $\|h\|_{C^{2,\alpha}(S^{d-1})}<\delta$.
$\mathcal K(S,\eta_0)$ ($S>1$, $\eta_0>0$) is the class of domains $D$ that contain a ball of radius $1/S$ and lie in a ball of radius $S$, whose boundary is, in every ball of radius $1/S$ about a boundary point and in suitable Cartesian coordinates, the graph of a function with $C^{2,\alpha}$ norm $\le S$, and for which $1$ has distance $\ge\eta_0$ from the Dirichlet spectrum of $-\Delta$ in $D$. The class increases with $S$ and with $1/\eta_0$.

**Theorem.** Let $\lambda=1$, $S>1$, $\eta_0>0$, and let $K\subset(0,\infty)$ be a compact set of radii $r$ with
$$b_n(r)\neq0\ \text{ for all }n\ge0,\qquad\text{and}\qquad\cos r\ne0\ \text{ if }d=3.\tag{2}$$
(These are exactly the radii that are called non-resonant for $\lambda=1$ in `solution.md`.) There are $\delta>0$ and $q_0$ such that for all $q\geq q_0$, $k>0$ and every incident direction: if $D_1,D_2,D_3$ have the same far field, $k\sqrt q\,D_1$ is $\delta$-close to a sphere with radius in $K$, and $k\sqrt q\,D_2,\,k\sqrt q\,D_3\in\mathcal K(S,\eta_0)$, then two of the three domains are equal.

**Corollary.** Let $\lambda=1$, and let $D_1(\tau,\varepsilon)\ne D_2(\tau,\varepsilon)$ be the domains (in the scaled units) with the same far field that [WY, Theorem 4.6] constructs near two spheres of radii $r<R$. Let $S>1$, $\eta_0>0$. If $|\tau|$ and $\varepsilon$ are small enough, every domain in $\mathcal K(S,\eta_0)$ with this far field is $D_1(\tau,\varepsilon)$ or $D_2(\tau,\varepsilon)$.
*Proof.* The pairs $(r,R)$ of [WY] satisfy condition (2.6) of [WY], which for $\lambda=1$ is (2), for both radii. The statement of [WY, Theorem 4.6] gives convergence of the two domains to the balls of radius $r$, $R$ in $C^2$, and equal far fields for $\tau$ in some interval. Its proof gives more: the far fields are equal for all small $(\tau,\varepsilon)$ with $\varepsilon>0$ ([WY, Lemma 3.10] and the end of the proof), and the radial functions converge in $C^{2,\alpha}(S^{d-1})$ as $(\tau,\varepsilon)\to0$, because the fixed point tends to $0$ in a space of sequences with exponentially growing weights (see Section 7.3, facts (i) and (ii), of `solution.md`). Moreover $1$ is not a Dirichlet eigenvalue of $B_R$ by (2). So for small $(\tau,\varepsilon)$, $D_2(\tau,\varepsilon)$ and the further domain belong to $\mathcal K(S',\eta_0')$ for suitable $S'\geq S$, $\eta_0'\leq\eta_0$. Use the theorem with $K=\{r\}$; as $D_1(\tau,\varepsilon)\neq D_2(\tau,\varepsilon)$, the further domain is one of these two. ∎

The domains need not be convex, and $D_2,D_3$ need not be close to balls.

## 0. Start of the proof
The wave number does not appear in (1); from now on $k$ is an index. Suppose the theorem is false. Then there are $\varepsilon_k\to0$ (we write $\varepsilon$) and for every $k$ three pairwise different domains $D_1^k,D_2^k,D_3^k$ with the same far field for (1), such that $D_1^k$ is $\frac1k$-close to a sphere with radius $r_k\in K$, and $D_2^k,D_3^k\in\mathcal K(S,\eta_0)$. A common translation multiplies the three far fields by the same function of modulus 1, so we may assume that $D_1^k$ is $\frac1k$-close to $\{|x|=r_k\}$. For a subsequence $r_k\to r\in K$. Write $U_j^k=U_{D_j^k}$, $\rho=|x|$, $x_1=\rho\cos\theta$, $B_r=\{\rho<r\}$.

## 1. Two real fields
**Lemma 1.** For large $k$ the far field is not $0$, and there are complex numbers $\alpha_k,\beta_k$ such that, locally uniformly in $\mathbb R^d$,
$$\operatorname{Re}(\alpha_kU_1^k)\to E_0,\qquad\operatorname{Re}(\beta_kU_1^k)\to E_1 .$$
Here $E_0,E_1$ are the solutions of $\Delta E+\chi_{B_r}E=0$ in $\mathbb R^d$ which for $\rho\geq r$ have the form, with real numbers $A,C$ depending on $r$, and $A\neq0$ if $d=3$,
$$E_0=\log\rho-A\ (d=2),\qquad E_0=1+\tfrac A\rho\ (d=3),\qquad E_1=X(\rho)\cos\theta,\quad X(\rho)=\rho+C\rho^{1-d}.$$

*Proof.* Fix a large ball $B_{\rho_0}$ and work in $C(\overline{B_{\rho_0}})$ with the norm $\|\cdot\|$. Let $G(x)=\frac1{4\pi|x|}$ for $d=3$ and $G(x)=-\frac1{2\pi}\log\frac{|x|}T$ for $d=2$, where $T>0$ is chosen such that $b_0(r)+r\,b_1(r)\log\frac rT\ne0$ (possible because $b_1(r)\neq0$). Let $N_kf=\int_{D_1^k}G(x-y)f(y)\,dy$ and $Nf=\int_{B_r}G(x-y)f(y)\,dy$. These operators are compact and $N_k\to N$ in norm.
*$1-N$ is injective.* Let $f=Nf$. Then $\Delta f+\chi_{B_r}f=0$. The part of angular order $n\ge1$ is $c\,b_n(\rho)$ inside and $c'\rho^{-(n+d-2)}$ outside; equality of the values and derivatives at $\rho=r$ gives $c\,(r\,b_n'+(n+d-2)b_n)(r)=c\,r\,b_{n-1}(r)=0$, so $c=0$. The part of order $0$ is $c\,b_0(\rho)$ inside. For $d=3$ it is $c'/\rho$ outside, so $c\,(\rho b_0)'(r)=c\cos r=0$. For $d=2$ it is $-\frac m{2\pi}\log\frac\rho T$ outside with $m=\int_{B_r}f=-\int_{B_r}\Delta f=2\pi c\,r\,b_1(r)$, so $c\,(b_0(r)+r\,b_1(r)\log\frac rT)=0$. Hence $c=0$ in all cases.
So $1-N$ and, for large $k$, $1-N_k$ are invertible, and
$$e_0^k:=(1-N_k)^{-1}1\to e_0:=(1-N)^{-1}1,\qquad e_1^k:=(1-N_k)^{-1}x_1\to e_1:=(1-N)^{-1}x_1 .$$
All these functions are real. $e_0$ is radial, $e_0=c_0b_0(\rho)$ in $B_r$ with $c_0\neq0$ (otherwise $e_0=0$ in $B_r$ and $e_0=1$ outside). Put $m_0=\int_{B_r}e_0=-\int_{B_r}\Delta e_0=c_0b_1(r)|\partial B_r|\neq0$. Outside $B_r$, $e_0=1+\frac{m_0}{4\pi\rho}$ ($d=3$), $e_0=1-\frac{m_0}{2\pi}\log\frac\rho T$ ($d=2$). And $e_1=(\rho+C\rho^{1-d})\cos\theta$ outside $B_r$. So put $E_1=e_1$, $E_0=e_0$ for $d=3$ $(A=\frac{m_0}{4\pi})$, and $E_0=-\frac{2\pi}{m_0}e_0$ for $d=2$ $(A=\log T+\frac{2\pi}{m_0})$.

Let $\Phi_\varepsilon$ be the outgoing fundamental solution of $-(\Delta+\varepsilon^2)$ and $U=U_1^k$. By (1), $U=e^{i\varepsilon x_1}+(1-\varepsilon^2)\int_{D_1^k}\Phi_\varepsilon(x-y)U(y)\,dy$. Put $m_k=\int_{D_1^k}U$, $m_i^k=\int_{D_1^k}e_i^k$; $m_0^k\to m_0\neq0$.

*$d=3$.* $\Phi_\varepsilon=\frac{e^{i\varepsilon|x|}}{4\pi|x|}=G+\frac{i\varepsilon}{4\pi}+O(\varepsilon^2)$ on bounded sets. So $(1-N_k)U=1+i\varepsilon x_1+\frac{i\varepsilon}{4\pi}m_k+O(\varepsilon^2(1+\|U\|))$, i.e.
$$U=\big(1+\tfrac{i\varepsilon}{4\pi}m_k\big)e_0^k+i\varepsilon e_1^k+O(\varepsilon^2(1+\|U\|)).$$
Hence $\|U\|$ is bounded, $m_k=m_0^k+O(\varepsilon)$, $\operatorname{Re}U=e_0^k+O(\varepsilon^2)$ and $\varepsilon^{-1}\operatorname{Im}U=\frac{m_0^k}{4\pi}e_0^k+e_1^k+O(\varepsilon)$. Take $\alpha_k=1$, $\beta_k=-\frac i\varepsilon-\frac{m_0^k}{4\pi}$. The far field is a non-zero constant times $\int_{D_1^k}e^{-i\varepsilon\hat x\cdot y}U(y)\,dy=m_k+O(\varepsilon)\to m_0\neq0$.

*$d=2$.* $\Phi_\varepsilon=\frac i4H_0^{(1)}(\varepsilon|x|)=G+L+O(\varepsilon^2|\log\varepsilon|)$ on bounded sets, $L=\frac i4-\frac1{2\pi}\big(\log\frac{\varepsilon T}2+\gamma_E\big)$; so $\operatorname{Re}L\to+\infty$. With $\Lambda=1+Lm_k$ we get $(1-N_k)U=\Lambda+i\varepsilon x_1+O(\varepsilon^2|\log\varepsilon|(1+\|U\|))$, so
$$U=\Lambda e_0^k+i\varepsilon e_1^k+O(\varepsilon^2|\log\varepsilon|(1+\|U\|)),\qquad\|U\|\le c(|\Lambda|+\varepsilon).$$
Integrate over $D_1^k$ and insert $m_k$ into $\Lambda=1+Lm_k$: $\;\Lambda\,(1-Lm_0^k)=1+O(\varepsilon|\log\varepsilon|)+O(\varepsilon^2\log^2\varepsilon)|\Lambda|$. Since $|1-Lm_0^k|\to\infty$, this gives $\Lambda\neq0$, $\Lambda\to0$, $\Lambda^{-1}=(1-Lm_0^k)(1+O(\varepsilon|\log\varepsilon|))$. So $|\operatorname{Re}\Lambda^{-1}|\geq c|\log\varepsilon|$, $\operatorname{Im}\Lambda^{-1}=O(1)$, and
$$\Lambda^{-1}U=e_0^k+i\varepsilon \Lambda^{-1}e_1^k+O(\varepsilon^2\log^2\varepsilon).$$
The real part tends to $e_0$; the imaginary part divided by $\varepsilon\operatorname{Re}\Lambda^{-1}$ tends to $e_1$. Take $\alpha_k=-\frac{2\pi}{m_0}\Lambda^{-1}$, $\beta_k=-i\Lambda^{-1}/(\varepsilon\operatorname{Re}\Lambda^{-1})$. The far field is a non-zero constant times $m_k+O(\varepsilon\|U\|)=\Lambda(m_0+o(1))\ne0$, because $m_k=\Lambda m_0^k+O(\varepsilon)$ and $\varepsilon=o(|\Lambda|)$. ∎

## 2. Limits of the other domains
Let $j\in\{2,3\}$. If the closures of $D_1^k$ and $D_j^k$ were disjoint, the complement of their union would be connected (two disjoint compact sets with connected complements; Alexander duality). So the two scattered fields would agree there and together define an entire outgoing solution, i.e. they would be $0$, in contradiction to Lemma 1. So the closures intersect, all domains lie in $B_{P-1}$ for a fixed $P$, and for a subsequence $D_j^k=\Theta_k(D_j^*)$ with $\Theta_k\to\mathrm{id}$ in $C^{2,\alpha'}$ ($\alpha'<\alpha$), where $D_j^*$ is a domain with $C^{2,\alpha'}$ boundary and connected exterior, and $1$ is not a Dirichlet eigenvalue of $D_j^*$ (Dirichlet eigenvalues depend continuously on the domain).
Put $V^k_{0,j}=\operatorname{Re}(\alpha_kU_j^k)$, $V^k_{1,j}=\operatorname{Re}(\beta_kU_j^k)$ with the numbers of Lemma 1 (for $j=1,2,3$). These are real solutions of $\Delta V+b_{D_j^k}V=0$ in $\mathbb R^d$, and $V_{i,j}^k=V_{i,1}^k$ in the unbounded component of the complement of $\overline{D_1^k}\cup\overline{D_j^k}$ (Rellich). In particular $V^k_{i,j}\to E_i$ uniformly for $P\leq|x|\leq P+1$.

*The $V_{i,j}^k$ are bounded in $B_{P+1}$.* Otherwise divide by the supremum. For a subsequence we get in $C^1(B_{P+1/2})$ a limit $\Psi\neq0$ with $\Delta\Psi+\chi_{D_j^*}\Psi=0$ and $\Psi=0$ for $P<|x|<P+\frac12$, in contradiction to unique continuation.
So for a subsequence $V_{i,j}^k\to E_{i,j}$ in $C^1(B_{P+1/2})$, $\Delta E_{i,j}+\chi_{D_j^*}E_{i,j}=0$, and $E_{i,j}$ is equal to the explicit harmonic function $E_i(\rho,\theta)$ of Lemma 1 (its formula for $\rho\ge r$, used for all $\rho>0$) near $|x|=P$. By unique continuation this holds in $(\mathbb R^d\setminus D_j^*)\setminus\{0\}$. From now on $E_0(\rho)$ and $X(\rho)\cos\theta$ denote these explicit functions.
$E_{0,j}$ is bounded, but $E_0(\rho)$ is unbounded as $\rho\to0$. So $0$ is not in the closure of the exterior of $D_j^*$, i.e. $0\in D_j^*$.

## 3. The limits are balls about $0$
Let $\mathsf L=x_i\partial_l-x_l\partial_i$ be a rotation field. $w=\mathsf LE_{0,j}$ satisfies $(\Delta+1)w=0$ in $D_j^*$. As $\nabla E_{0,j}$ is continuous in $\mathbb R^d$ and $\mathsf LE_0(\rho)=0$, we have $w=0$ on $\partial D_j^*$. Since $1$ is not a Dirichlet eigenvalue of $D_j^*$, $w=0$. This holds for all $\mathsf L$. So $E_{0,j}=c\,b_0(\rho)$ near $0$ and, by analyticity, in $D_j^*$.
On $\partial D_j^*$ the values and the gradients agree: $c\,b_0(\rho)=E_0(\rho)$ and $c\,b_0'(\rho)=E_0'(\rho)$ for all $\rho$ in $I=\{|x|:x\in\partial D_j^*\}$. $\partial D_j^*$ is connected, because $D_j^*$ is a bounded domain with connected exterior; so $I$ is a point or an interval. If $I$ contained an interval, then $c\,b_0=E_0$ on $(0,\infty)$ and $0=(\Delta+1)E_0=E_0$, which is false. So $|x|=s_j$ on $\partial D_j^*$ for some $s_j>0$, and $D_j^*=\{\rho<s_j\}$ because $0\in D_j^*$.

Call $s>0$ *compatible* if there are real $c_0,c_1$ with
$$E_0(s)=c_0b_0(s),\quad E_0'(s)=c_0b_0'(s),\qquad X(s)=c_1b_1(s),\quad X'(s)=c_1b_1'(s).$$
$s_2$ and $s_3$ are compatible (consider the parts of order $0$ of $E_{0,j}$ and of order $1$ of $E_{1,j}$), and $r$ is compatible.

## 4. There are at most two compatible radii
Let $s$ be compatible.
*$d=2$.* $\frac1s=E_0'(s)=-c_0b_1(s)$, so $b_1(s)\neq0$. $2=X'(s)+\frac{X(s)}s=c_1b_0(s)$, so $c_1\ne0$, $X(s)\neq0$ and $\frac{b_0(s)}{b_1(s)}=\frac2{X(s)}=\frac{2s}{s^2+C}$. So $\log s-A=c_0b_0(s)=-\frac{b_0(s)}{s\,b_1(s)}=-\frac2{s^2+C}$. With $x=s^2$:
$$\psi(x):=\tfrac12\log x+\frac2{x+C}=A .$$
*$d=3$.* $-\frac A{s^2}=-c_0b_1(s)$ and $A\neq0$, so $b_1(s)\ne0$. $3=X'(s)+\frac{2X(s)}s=c_1b_0(s)$, so $X(s)\neq0$ and $\frac{b_0(s)}{b_1(s)}=\frac{3}{X(s)}=\frac{3s^2}{s^3+C}$. So $1+\frac As=c_0b_0(s)=\frac{3A}{s^3+C}$, i.e.
$$H(s):=\frac1s-\frac3{s^3+C}=-\frac1A .$$

*$C<0$, $C=-M$.* Then $s^d\neq M$.
$d=2$: if $x<M<y$ are both solutions, then $A=\psi(x)<\frac12\log x<\frac12\log y<\psi(y)=A$: impossible. On $(0,M)$, $\psi'(x)=\frac1{2x}-\frac2{(M-x)^2}$ is strictly decreasing. On $(M,\infty)$, $2x\psi'(x)=1-\frac{4x}{(x-M)^2}$ is strictly increasing. So there are at most two solutions.
$d=3$: if $s^3<M<t^3$ are both solutions, then $-\frac1A=H(s)>\frac1s>\frac1t>H(t)=-\frac1A$: impossible. For $s^3<M$, $H(s)=\frac1s+\frac3{M-s^3}$ is strictly convex. For $s^3>M$, $s^2H'(s)=-1+\big(\frac{3s^2}{s^3-M}\big)^2$ is strictly decreasing. So there are at most two solutions.

*$C=0$.* $\psi=\frac12\log x+\frac2x$ and $H=\frac1s-\frac3{s^3}$ have one critical point: at most two solutions.

*$C>0$.* For $x\geq4$, $\psi'(x)=\frac1{2x}-\frac2{(x+C)^2}>\frac1{2x}-\frac2{x^2}\geq0$; for $s\geq3$, $s^2H'(s)=-1+\frac{9s^4}{(s^3+C)^2}<-1+\frac9{s^2}\leq0$. So at most one compatible radius is $\ge2$ ($d=2$), resp. $\geq3$ ($d=3$). On $(0,2)$, resp. $(0,3)$, $b_1>0$, and compatible radii satisfy
$$d_1(s):=\frac{s\,b_1'(s)}{b_1(s)}=\frac{s\,X'(s)}{X(s)}=1-\frac{d\,C}{s^d+C}.$$
The right side is strictly increasing in $s$, and $d_1$ is strictly decreasing: for $s<t$ in the interval, Green's formula in the unit ball for $w_s=b_1(s\rho)\cos\theta$ and $w_t$ gives $b_1(s)b_1(t)\,(d_1(t)-d_1(s))\int_{S^{d-1}}\cos^2\theta\,d\omega=(s^2-t^2)\int_{B_1}w_sw_t\,dx<0$. So there is at most one compatible radius in this interval, and at most two in total.

## 5. Two of the three domains are equal
By Section 4 two of the numbers $r,s_2,s_3$ are equal, say to $s$. Let $D=D^k$, $D'=D'^k$ be the two corresponding domains, $\partial D=\{(s+h)\omega\}$, $\partial D'=\{(s+h')\omega\}$, $h,h'\to0$ in $C^{2,\alpha'}$, and let $V,V'$ be their fields $V_{0,\cdot}^k$. Then:

* $V=V'$ outside $D\cup D'$ (this set is connected, because $D$ and $D'$ are star-shaped about $0$);
* $V$ and $V'$ converge in $C^1(B_{s+1})$ to the same function, which on $|x|=s$ is equal to $E_0(s)=c_0b_0(s)$. (For $D_1^k$ the convergence in Lemma 1 is in $C^1$ by elliptic estimates.)
* $1$ is not a Dirichlet eigenvalue of $B_s$: for $s=r$ by (2), for $s=s_j$ by Section 2. So $b_0(s)\neq0$, and $E_0(s)=c_0b_0(s)\neq0$, because $E_0(s)$ and $E_0'(s)$ are not both $0$.

Suppose $\kappa:=h-h'\neq0$. Let $w$ solve $(\Delta+1)w=0$ in $D'$ with $w((s+h'(\omega))\omega)=\kappa(\omega)$. For large $k$ this problem is uniquely solvable and $\|w\|_{C^{2,\alpha'}(D')}\le c\|\kappa\|_{C^{2,\alpha'}}$. Extend $w$ to a function in $C^2_c(\mathbb R^d)$ with $\|w\|_{C^2}\leq c\|\kappa\|_{C^{2,\alpha'}}\to0$. The function $W=V-V'$ vanishes outside $D\cup D'$ and satisfies $\Delta W+b_{D'}W=-(b_D-b_{D'})V$. Multiply by $w$ and integrate by parts:
$$(1-\varepsilon^2)\int(\chi_D-\chi_{D'})\,V\,w\,dx=-\int W(\Delta w+b_{D'}w)\,dx=-\int_{D\setminus D'}W(\Delta w+\varepsilon^2w)\,dx.\tag{3}$$
*Right side.* On the ray through $\omega$ the set $D\setminus D'$ is an interval of length $\kappa(\omega)$ (if $\kappa(\omega)>0$) whose outer end lies on $\partial D$, where $W=0$. So $|W|\leq c|\kappa(\omega)|$ there, and the right side is $\leq c\|w\|_{C^2}\int\kappa^2d\omega=o(1)\int\kappa^2d\omega$.
*Left side.* On the ray through $\omega$ we integrate over an interval of length $|\kappa(\omega)|$ with one end at $\rho=s+h'(\omega)$, with the sign of $\kappa(\omega)$. There $V=E_0(s)+o(1)$ and $w=\kappa(\omega)(1+o(1))$, because $\|\nabla w\|_\infty\to0$. So the left side is $\int\kappa^2\,(E_0(s)s^{d-1}+o(1))\,d\omega$.
Hence $|E_0(s)|\,s^{d-1}\int\kappa^2d\omega\le o(1)\int\kappa^2d\omega$: a contradiction. So $\kappa=0$ and $D^k=D'^k$ for large $k$, in contradiction to the choice of the domains. ∎

## 6. What changes for $\lambda\neq1$, and what is missing
* Section 1: the statement is the same, with the conditions $b_1(r)\neq0$, $\mu_n(r)=n+d-2+\lambda\,r\,b_n'(r)/b_n(r)\neq0$ ($\mu_n=\infty$ is allowed). The proof uses the weak form of the problem instead of the integral equation (Lemmas 3.1 and 3.2 of `solution.md`).
* Section 3 fails: $\partial_\nu E_{0,j}$ jumps across $\partial D_j^*$, so $\mathsf LE_{0,j}\neq0$ on $\partial D_j^*$ in general. We do not know whether a domain that is not a ball can have the static fields $E_0$ and $E_1$ of a ball. So in the main text $D_2,D_3$ are assumed to be near-spherical (with any centre) for $\lambda\neq1$.
* Section 4: for $\lambda<1$ and $C>0$ there can be three compatible radii, for a bounded range of radii only for finitely many $\lambda$ (Theorem C, Lemma 5.3). There the obstruction comes from the two outer domains (Theorem 4.1); its hypotheses are verified with interval arithmetic if the largest of the three radii is $\le51$ (Proposition 5.1), and larger triples are left open.
* Section 5: the form on the left side of (3) contains first derivatives of the test function $w$, so the choice $w=\kappa$ on $\partial D'$ no longer gives a definite form in $\kappa$. One needs both fields, other test functions and a linear injectivity condition $(I_s)$; for each bounded range of radii this condition fails for at most finitely many pairs $(\lambda,s)$ (Lemmas 3.3–3.5).
* The count of unknowns shows what a third domain would need. Three shapes and the two real fields are five unknown real functions; two real equations on each of the three boundaries are six equations. For two domains the count is $4=4$. In the limit problem $q=\infty$ the missing real function is Theorem D of the main text.
