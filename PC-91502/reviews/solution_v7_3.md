# PC-091502: an obstruction to a third domain in the Wu–Yang construction

*For large contrast $q$, three different inclusions that are close to balls with radii of the order of the interior wavelength do not share a far field if at least one of the balls is non-resonant. This is proved for every $\lambda>0$; for a given range of radii only finitely many pairs ($\lambda$, radius of the non-resonant ball) have to be excluded.*

**Type of result: negative result (a proved obstruction for the Wu–Yang mechanism), partly computer-assisted. The question of PC-091502 in full generality stays open.**

[WY] = Chengyu Wu and Jiaqing Yang, *Nonuniqueness in inverse scattering from a single plane wave: II. Homogeneous media*, arXiv:2612.38270, version 2 (30 December 2026). [WY] construct *two* different strictly convex homogeneous inclusions with the same nonzero far field for one plane wave, and ask whether *three* are possible.
Their two domains are small perturbations of two concentric balls, and the contrast $q$ is large. We prove that small perturbations of balls, at least one of which has a non-resonant radius, do not give a third domain when $q$ is large (for every $\lambda$; for a given range of radii, finitely many pairs of $\lambda$ and a non-resonant radius are excluded). How small and how large depends on $\lambda$ and on the compact set in which the rescaled radii $k\sqrt q\,s$ vary. So, as in [WY], the inclusions have the size of the interior wavelength $2\pi/(k\sqrt q)$ and are small compared with the incident wavelength; inclusions of fixed size with $q\to\infty$ are not covered. We also identify what is missing: one real function.

---

## 0. Results

### 0.1 The problem
Let $d\in\{2,3\}$, $k,q,\lambda>0$, $(q,\lambda)\neq(1,1)$, $|e|=1$. A *domain* is a bounded open connected set $D\subset\mathbb R^d$ with $C^{2,\alpha}$ boundary ($0<\alpha<1$ fixed) and connected exterior. (Strictly convex domains with real-analytic boundary are included.) The total field solves
$$\Delta u+k^2u=0\ \text{ in }\mathbb R^d\setminus\overline D,\qquad \Delta v+k^2q\,v=0\ \text{ in }D,\qquad u=v,\quad \partial_\nu u=\lambda\,\partial_\nu v\ \text{ on }\partial D,$$
$u=e^{ik\,x\cdot e}+u^s$ with $u^s$ outgoing. Two domains *have the same far field* if the far fields of $u^s$ agree for the same $(k,q,\lambda,e)$.

A domain $D$ is *$\delta$-close to the sphere of radius $s$ and centre $a$* if $\partial D=\{a+(s+h(\omega))\omega:\omega\in S^{d-1}\}$ with $\|h\|_{C^{2,\alpha}(S^{d-1})}<\delta$. In informal sentences, *near-spherical* means $\delta$-close to a sphere with a small $\delta$.
All lengths are measured in units of $1/(k\sqrt q)$: statements about $D$ refer to the scaled domain $k\sqrt q\,D$.

Let $b_n=J_n$ ($d=2$) or $b_n=j_n$ ($d=3$), $d_n(s)=s\,b_n'(s)/b_n(s)$, $\mu_n(s)=n+d-2+\lambda d_n(s)$ (both are $\infty$ if $b_n(s)=0$). A radius $s>0$ is **non-resonant** (for $\lambda$) if $b_1(s)\neq0$ and $\mu_n(s)\neq0$ for all $n\ge0$. (Condition (2.6) of [WY] requires in addition $b_n(s)\neq0$ for all $n$.) Otherwise $s$ is **resonant**: in the limit problem $q=\infty$ the ball $B_s$ then has a non-trivial solution that decays at infinity ($\mu_n(s)=0$; $n\geq1$ if $d=2$), or it has no monopole response ($b_1(s)=0$).
For each $\lambda$ only finitely many radii in a bounded interval are resonant: for large $n$ we have $\mu_n>0$ on the interval (Section 1.1), and $b_n\mu_n=(n+d-2)b_n+\lambda s\,b_n'$ is a non-zero analytic function without zeros near $s=0$ (except $s=0$). A radius is **regular** if it is non-resonant and satisfies the linear injectivity condition $(I_s)$ of Section 3.3: a displacement of the sphere $|x|=s$ that, to first order, changes neither of the two static exterior fields of $B_s$ is zero. For $\lambda=1$, and for all $\lambda$ outside a countable set, every non-resonant radius is regular (Lemma 3.4). *Static fields* are explained in Section 1.3: at $q=\infty$ the exterior field of a ball is described by two real functions $E_0,E_1$ with two real parameters $A,C$; a radius is *compatible with $(A,C)$* if the ball with this radius has the exterior fields with these parameters, and concentric balls *have common static fields* if their radii are compatible with the same $(A,C)$.

### 0.2 Theorems

**Theorem A (no near-spherical triple).** Let $d\in\{2,3\}$.

(a) For every $S>1$ there is a finite set $\mathcal E(S)$ of pairs $(\lambda,r)$ with $\lambda\in(0,\infty)\setminus\{1\}$ and $r\in[1/S,S]$ such that the following holds. Let $\lambda>0$, and let $K\subset[1/S,S]$ be a compact set of radii $r$ that are non-resonant for $\lambda$ and satisfy $(\lambda,r)\notin\mathcal E(S)$. There are $\delta>0$ and $q_0$ such that for all $q\ge q_0$, $k>0$ and every incident direction: if $D_1,D_2,D_3$ are domains with the same far field, $k\sqrt q\,D_1$ is $\delta$-close to a sphere with radius in $K$, and $k\sqrt q\,D_2$, $k\sqrt q\,D_3$ are $\delta$-close to spheres with radii in $[1/S,S]$ (resonant or not; all centres are arbitrary), then two of the three domains are equal.
The set $\mathcal E(S)$ consists of the pairs $(\lambda,r)$, $r\in[1/S,S]$ non-resonant for $\lambda$, with one of the following two properties: (i) some $s\in[1/S,S]$ (possibly $s=r$, possibly resonant) such that $B_s$ and $B_r$ have common static fields violates $(I_s)$ (for these $s$ we have $b_1(s)\neq0$, which $(I_s)$ presupposes; see Section 7.2); (ii) $B_r$ is one of three concentric balls with radii in $[1/S,S]$ and common static fields. In (ii) only triples whose largest radius is $>51$ have to be taken into account; so for $S\le51$, (ii) can be omitted. The pairs $(\lambda,s)$ that violate $(I_s)$ satisfy one of the explicit systems (3.7) of two equations.

(b) (Regular radii.) Let $\mathcal R$ be a compact set of pairs $(\lambda,s)$ with $s$ regular for $\lambda$, such that either $\lambda=1$ for all pairs or $\lambda\ne1$ for all pairs. Assume that there are no three concentric balls with common static fields (for some $\lambda$) whose radii $s$ satisfy $(\lambda,s)\in\mathcal R$ and the largest of which is $>51$. There are $\delta>0$ and $q_0$ such that for all $q\ge q_0$, $k,\lambda>0$ and every incident direction: if $D_1,D_2,D_3$ are domains with the same far field, and $k\sqrt q\,D_j$ is $\delta$-close to a sphere of radius $s_j$ (with any centre) with $(\lambda,s_j)\in\mathcal R$ for $j=1,2,3$, then two of the three domains are equal.
The assumption on $\mathcal R$ holds if $s\le51$ for all pairs in $\mathcal R$. It also holds if $\lambda\notin\Lambda_3$ for all pairs, where $\Lambda_3\subset(0,1)$ is the set of those $\lambda$ for which three concentric balls with common static fields exist; this set is countable (Lemma 5.3).

(c) Let $\lambda=1$, $S>1$, $\eta_0>0$, and let $\mathcal R_1$ be a compact set of non-resonant radii. There are $\delta>0$ and $q_0$ such that for all $q\ge q_0$, $k>0$ and every incident direction: if $D_1,D_2,D_3$ are domains with the same far field, $k\sqrt q\,D_1$ is $\delta$-close to a sphere with radius in $\mathcal R_1$, and each of $k\sqrt q\,D_2$, $k\sqrt q\,D_3$ either is $\delta$-close to a sphere with radius in $[1/S,S]$ or belongs to the class $\mathcal K(S,\eta_0)$ of Section 7.2 (bounded geometry, and $1$ has distance $\geq\eta_0$ from the Dirichlet spectrum of $-\Delta$), then two of the three domains are equal.

In (a) only one of the three radii has to be non-resonant. For each $\lambda$ at most finitely many non-resonant radii in $[1/S,S]$ are excluded, and none if $\lambda$ lies outside a finite set ($\Lambda(S)$ in Section 7.2). So for fixed $\lambda$ the only near-spherical triples with rescaled radii in $[1/S,S]$ that remain open at large $q$ are those in which *each* of the three radii is close to one of finitely many values: the resonant values in $[1/S,S]$ and the $r$ with $(\lambda,r)\in\mathcal E(S)$. If the common far field is symmetric about the incident direction, as for the pairs of [WY], and $\lambda$ lies outside a finite set, then this can only happen with three domains close to one and the same resonant sphere (Proposition 7.7; for large $S$ this finite set contains $\lambda=1$, see Remark (3) there).
Part (b) supplements (a): if all three radii are regular, the pairs of type (i) need not be excluded. In (c) only $D_1$ has to be near-spherical (with a non-resonant radius); the other two may be arbitrary domains in $\mathcal K(S,\eta_0)$.
In (a) and (c) the number $\lambda$ is fixed. In (a), $\delta$ and $q_0$ can be chosen uniformly if the pair $(\lambda,\text{radius of }D_1)$ varies in a compact set of pairs $(\lambda,r)\notin\mathcal E(S)$ with $\lambda\neq1$ and $r\in[1/S,S]$ non-resonant for $\lambda$ (Section 7.2). They may degenerate when the pair tends to an element of $\mathcal E(S)$ or to a pair with a resonant radius, and when $\lambda$ tends to $1$ (with $\lambda\neq1$), to $0$ or to $\infty$.
The proofs of (a) (except for its last sentence) and (c), and of (b) if $\lambda\notin\Lambda_3$ for all pairs in $\mathcal R$ (in particular for $\lambda\geq1$), are purely analytic. The last sentence of (a), and (b) for $\lambda\in\Lambda_3$, use an interval-arithmetic computation (Proposition 5.1); the bound 51 comes from the range of that computation. $\Lambda_3$ is contained in $(0,0.4435)$ for $d=2$ and in $(0,0.5618)$ for $d=3$. It is not empty (remark (1) at the end of Section 2.4).

**Theorem B (a Wu–Yang far field belongs to exactly two near-spherical domains).** Let $(r,R)$ be an admissible pair of [WY] (Section 7.3). If $d=3$ and $\lambda>1$, assume also condition (H) of Section 7.3, which holds for all $\lambda$ outside a countable set. Let $D_1(\tau,\varepsilon),D_2(\tau,\varepsilon)$, $\varepsilon=q^{-1/2}$, be the branch of [WY, Theorem 4.6]; the real parameter $\tau$ is the mean value of the displacement of the inner sphere in the variables of [WY]. As in [WY], these domains are given in the scaled units $1/(k\sqrt q)$, and the statements (a) and (b) refer to scaled domains.
(a) For every $S>1$ there are $\delta,\tau_0,\varepsilon_0>0$ such that for $|\tau|<\tau_0$, $0<\varepsilon<\varepsilon_0$: a domain that is $\delta$-close to a sphere with radius in $[1/S,S]$ and any centre and has the same far field as $D_1(\tau,\varepsilon)$ is $D_1(\tau,\varepsilon)$ or $D_2(\tau,\varepsilon)$.
(b) Let $\lambda=1$. For every $S>1$, $\eta_0>0$ there are $\tau_0,\varepsilon_0>0$ such that for $|\tau|<\tau_0$, $0<\varepsilon<\varepsilon_0$: a domain in the class $\mathcal K(S,\eta_0)$ (not assumed to be close to a sphere) that has the same far field as $D_1(\tau,\varepsilon)$ is $D_1(\tau,\varepsilon)$ or $D_2(\tau,\varepsilon)$.

**Theorem C (static count).** For all $\lambda>0$ and all $(A,C)$, at most three concentric balls share the static exterior fields with parameters $(A,C)$ (Section 1.3). Three occur only if $\lambda<1$ and $C>0$. In the regime of [WY] ($C=-M<0$) and for $\lambda\ge1$ there are at most two.

**Theorem D (what is missing).** At three concentric balls with non-resonant radii and common static fields, the linearization of "the three domains have the same exterior fields" in the limit problem $q=\infty$ has a range whose closure has infinite codimension, also after adding finitely many parameters ($q,k,\lambda$, translations, mean radii). For axisymmetric shapes the range is closed, and the defect is, up to finitely many numbers, exactly one real number for every angular order, i.e. one real function of the polar angle (Proposition 8.1).

### 0.3 Status of each part

| statement | status |
|---|---|
| Theorem A(a) except for its last sentence, (c); Theorem A(b) if $\mathcal R$ contains no $\lambda\in\Lambda_3$; Theorems B, C, D; Theorem 4.1 (local obstruction); Propositions 6.1, 7.7 and 8.1; all lemmas and remarks (numerical remarks are marked as such) | proved analytically (Theorem B uses the construction of [WY]) |
| Proposition 5.1 (the hypotheses of Theorem 4.1 hold for *all* matched triples, i.e. triples of concentric balls with common static fields, with radii below the 16th positive zero $z_{16}$ of $b_1$, which is $51.04\ldots$ for $d=2$ and $51.81\ldots$ for $d=3$), hence the last sentence of Theorem A(a) and Theorem A(b) for $\lambda\in\Lambda_3$ | proved with interval arithmetic (Arb) |
| $\Lambda_3\neq\emptyset$ (not used in any proof) | proved with interval arithmetic (`code/cert_existence.py`) |
| absence of three such domains (i) for $\lambda\ne1$, as soon as one of the three is not near-spherical; (ii) for $\lambda=1$, if none of the three is close to a sphere of non-resonant radius (apart from the case settled in Proposition 7.7), or if one of the other two is neither near-spherical nor in $\mathcal K(S,\eta_0)$; (iii) for three near-spherical domains, if each of the three radii is close to a resonant value or to one of the finitely many $r$ with $(\lambda,r)\in\mathcal E(S)$, except for the cases settled in Theorem A(b) (all three radii regular and not close to a matched triple with a radius $>51$) and in Proposition 7.7 (far field symmetric about the incident direction, the domains not all close to one and the same sphere, $\lambda$ outside a finite set); (iv) uniformly in $\lambda$ beyond (a) and (b), in particular for $\lambda\to1$ $(\lambda\neq1)$, $\lambda\to0$, $\lambda\to\infty$; (v) for bounded $q$ at parameters not covered by Proposition 6.1; (vi) for near-spherical domains whose rescaled radii $k\sqrt q\,s$ do not stay in a fixed compact subset of $(0,\infty)$, for example three inclusions of fixed size with $q\to\infty$ | **not** proved |
| numerical illustrations (Section 10) | floating point, not part of any proof |

Every threshold ($\delta$, $q_0$, $\tau_0$, $\varepsilon_0$) comes from a compactness argument; no explicit value is claimed.

### 0.4 Which result uses what

| result | proof | uses |
|---|---|---|
| Theorem C | Section 2 | elementary calculus and Descartes' rule |
| Theorem A(b) | Section 6 | Lemmas 3.1–3.3; for $\lambda\in\Lambda_3$ also Theorem C, Theorem 4.1 and Proposition 5.1 (which uses Lemma 5.2 and the computation of Section 5.3) |
| Theorem A(a) | Section 7.2 | Lemmas 3.1–3.5, 7.1, 7.2, Theorem C and Lemma 5.3 (which uses Lemma 5.2); for its last sentence also Theorem 4.1 and Proposition 5.1 |
| Theorem A(c) | Section 7.2 | Lemmas 3.1–3.4, 7.1–7.3, Theorem C |
| Theorem B | Section 7.5 | [WY, Theorem 4.6] and facts from its proof (Section 7.3), Lemmas 3.1–3.4, 7.1, 7.2, 7.4, Theorems C and A(c) |
| Proposition 7.7 | Section 7.6 | Theorem A(a) without its last sentence, Lemmas 3.3, 3.5, 5.3 and 7.6, the proofs of Lemmas 3.1 and 7.1 |
| Theorem 4.1 | Section 4 | Lemma 3.1, Section 1.2 |
| Theorem D | Section 8 | formulas (1.3), (1.4), Theorem C (for $\lambda<1$, $C>0$); only the parenthesis in Proposition 8.1(ii) uses Proposition 5.1 |
| Proposition 6.1 | Section 6.1 | the proof of (3.6), pseudodifferential operators on the sphere |

Shortest path to Theorem A(a) without its last sentence: Sections 1, 2, 3, 5.1, 5.2, 7.1 and 7.2. No computation is used there.
For $\lambda=1$ there is a short self-contained proof (about three pages) in `solution/short_proof_lambda1.md`: Theorem B(b), and Theorem A(c) in the case $k\sqrt q\,D_2,\,k\sqrt q\,D_3\in\mathcal K(S,\eta_0)$. The main text does not use it.

### 0.5 Idea of the proof of Theorem A(a) (informal)
1. For $q\to\infty$ the far field of a domain near a ball with a non-resonant radius $r$ determines two real exterior fields. They converge to the static fields $E_0$ (order 0) and $E_1$ (order 1) of the ball $B_r$ (Lemma 3.1).
2. A second domain with the same far field has the same two exterior fields. If it converges to a ball $B_s(a)$, then $E_0$ and $E_1$ must extend into $B_s(a)$ as solutions of the static transmission problem. If $a\neq0$, then $E_0$ has non-zero parts of every order about $a$, and infinitely many orders would have to be resonant for one radius $s$, which is impossible. So $a=0$, and $s$ is compatible with the parameters $(A,C)$ of $B_r$ (Lemmas 7.1, 7.2).
3. At most three radii are compatible with the same $(A,C)$ (Theorem C), and in $[1/S,S]$ there are only finitely many triples of this kind, each for one value of $\lambda$ (Lemma 5.3). Apart from these triples, two of the three domains converge to the same ball $B_s$.
4. The difference of the radial functions of these two domains, divided by its norm, has a limit $\kappa_*\neq0$, because high angular orders are controlled by the monopole field $E_0$. As the exterior fields are equal, the displacement $\kappa_*$ of the sphere $|x|=s$ changes neither $E_0$ nor $E_1$ to first order (Lemma 3.3). Apart from finitely many pairs $(\lambda,s)$ this implies $\kappa_*=0$ (Lemmas 3.4, 3.5): a contradiction.

Near three different concentric balls with common static fields step 4 is not available. There the missing real function of Theorem D is the reason why no third domain exists (Theorem 4.1).

---

## 1. Setting

### 1.1 Rescaling and notation
Multiply lengths by $k\sqrt q$, rotate $e$ to $e_1$, put $\varepsilon=q^{-1/2}$, $p=d-2$, $\eta=\lambda-1$. The problem becomes
$$(\Delta+1)v=0\ \text{in }D,\qquad(\Delta+\varepsilon^2)u=0\ \text{outside},\qquad u=v,\ \ \partial_\nu u=\lambda\partial_\nu v\ \text{on }\partial D,\qquad u=e^{i\varepsilon x_1}+\text{outgoing}.\tag{1.1}$$
The wave number $k$ does not appear in (1.1); in the proofs, $k$ is used as a sequence index. $U_D$ denotes the total field ($u$ outside, $v$ inside). $\rho=|x|$, $\omega=x/|x|$, $\cos\theta=\omega_1$; $\mathcal H_n$ is the space of spherical harmonics of order $n$ ($d=2$: span of $e^{\pm in\theta}$), $\Pi_n$ the $L^2(S^{d-1})$-projection onto $\mathcal H_n$.
The functions $d_n(s)\in\mathbb R\cup\{\infty\}$ satisfy
$$b_0'=-b_1,\qquad b_1'=b_0-\tfrac{d-1}{s}b_1,\qquad (n-d_n)(d_{n+1}+n+d-1)=s^2,\qquad -d_0(d_1+d-1)=s^2.\tag{1.2}$$
We write $d_n=n-u_n$, $u_n=s\,b_{n+1}/b_n=s^2/(2n+d-u_{n+1})$. If $4s^2\le(2n+d)(2n+d+2)$ then $0<u_m\le 2s^2/(2m+d)$ for all $m\ge n$ (downward induction from $m=\infty$). So $d_n=n+O(1/n)$. If $b_n(s)\neq0$ for all $n$, $\Lambda_s$ denotes the Dirichlet-to-Neumann map of $\Delta+1$ in $B_s$; it multiplies $\mathcal H_n$ by $d_n(s)/s$. (The sets $\Lambda(S),\Lambda_1,\Lambda_1(S),\Lambda_3,\Lambda_3(S),\Lambda_4(S)$ of exceptional $\lambda$ have nothing to do with this operator.)
For a radius $s$ put
$$F=\frac1{\mu_0},\quad X=\frac{ds}{\mu_1},\quad Y_0=\lambda d_0F=1-pF,\quad Y_1=\lambda d_1X=ds-(d-1)X,$$
$$G_n=\frac{s^{n+p-1}}{\mu_n}\big[\lambda s^2F-\eta Y_0d_n\big],\qquad D_n=s^{2n+p}\,\frac{n-\lambda d_n}{\mu_n},$$
$$K_n^-=\frac{s^{n+p-1}}{\mu_n}\big[\lambda s^2X-\eta(Y_1d_n+(n+p)X)\big],\qquad K_n^+=\frac{s^{n+p-1}}{\mu_n}\big[\lambda s^2X-\eta(Y_1d_n-nX)\big],\qquad U_n=\frac{K_n^-}{G_{n-1}},\quad V_n=\frac{K_n^+}{G_{n+1}}.$$
If $b_n(s)=0$, then $d_n=\mu_n=\infty$, $1/\mu_n=0$, and $\lambda d_0F$, $\lambda d_1X$, $G_n$, $D_n$, $K_n^\pm$ stand for their limits as $d_n\to\infty$.

### 1.2 First-order response of a ball [WY, Lemma 4.1]
Let $E$ be a static exterior field (harmonic for $\rho\ge s$) that solves the static transmission problem of $B_s$. If $\partial B_s$ is displaced radially by a small $h=\sum h_n$, $h_n\in\mathcal H_n$, and the growing part of $E$ is kept fixed, then to first order the coefficient of $\rho^{-(n+p)}$ in the exterior field changes by
$$G_n\,h_n\ \ (E=E_0),\qquad K_n^-\,\Pi_n(\cos\theta\,h_{n-1})+K_n^+\,\Pi_n(\cos\theta\,h_{n+1})\ \ (E=E_1),\tag{1.3}$$
with $E_0,E_1$ from 1.3; and an added growing multipole $P\rho^n$, $P\in\mathcal H_n$, produces the response $D_nP$ ($n\geq1$; also $n=0$ if $d=3$). For $d=2$, $n=0$ the growing solution is $\log\rho$ and the "decaying" one is the constant. ($G_n$, $K_n^-$, $K_n^+$ are $s^{n+p}$ times the multipliers $G_{0,n}$, $G_{+,n}$, $G_{-,n}$ of [WY], where axisymmetric displacements are treated.)

*Derivation (all harmonics, $n\ge0$).* Let $e$ (decaying) and $w$ (with $(\Delta+1)w=0$) be the first-order changes outside and inside. Expand $u=v$ and $\partial_\nu u=\lambda\partial_\nu v$ on $\rho=s+h$ to first order. The superscripts $+$ and $-$ denote values on $\rho=s$ taken from outside and from inside. With $\partial_\rho E^+=\lambda\partial_\rho E^-$, $\partial_\rho^2E^+=-\frac{d-1}s\partial_\rho E^+-\Delta_tE$ and $\partial_\rho^2E^-=-\frac{d-1}s\partial_\rho E^--\Delta_tE-E$ one gets on $\rho=s$
$$e-w=-\tfrac\eta\lambda\,h\,\partial_\rho E^+,\qquad \partial_\rho e-\lambda\,\partial_\rho w=-\eta\operatorname{div}_t(h\nabla_tE)-\lambda hE .$$
On $\mathcal H_n$, $\partial_\rho e=-\frac{n+p}se$ and $\partial_\rho w=\frac{d_n}sw$ (if $b_n(s)=0$: $w=0$, and the following formula holds as a limit). So the order-$n$ part of $e$ on $\rho=s$ is
$$e_n=\frac s{\mu_n}\,\Pi_n\Big[\lambda hE+\eta\operatorname{div}_t(h\nabla_tE)-\tfrac{\eta d_n}s\,h\,\partial_\rho E^+\Big].$$
For $E=E_0$ the middle term is $0$. For $E=E_1$ use $\Pi_n\operatorname{div}_\omega(h_{n\mp1}\nabla_\omega\cos\theta)=c\,\Pi_n(\cos\theta\,h_{n\mp1})$ with $c=-(n+p)$ for $h_{n-1}$ and $c=n$ for $h_{n+1}$; this follows from $\operatorname{div}(h\nabla f)=\frac12[\Delta(hf)+h\Delta f-f\Delta h]$. (`code/check_response.py`.)

In particular $A'(s)=\mp G_0(s)$ ($-$ for $d=2$, $+$ for $d=3$) and $C'(s)=K_1^-(s)$.
Since $d_n=n+O(1/n)$, for $\lambda\ne1$ and $Y_0\neq0$, as $n\to\infty$,
$$s^{-(n+p)}G_n(s)\to\frac{(1-\lambda)Y_0}{(1+\lambda)s}\neq0,\qquad U_n(s)\to\frac{s(Y_1+X)}{Y_0},\qquad V_n(s)\to\frac{Y_1-X}{s\,Y_0},\qquad D_n(s)=O(s^{2n}),\tag{1.4}$$
locally uniformly in $(\lambda,s)$.

### 1.3 Static fields and compatible radii
$$E_0(\rho)=\log\rho-A\ \ (d=2),\qquad E_0(\rho)=1+\frac A\rho\ \ (d=3),\qquad E_1=X(\rho)\cos\theta,\ \ X(\rho)=\rho+C\rho^{1-d}.$$
A radius $s$ is *compatible with $(A,C)$* if both fields, restricted to $\rho\ge s$, extend into $B_s$ as solutions of the static ($\varepsilon=0$) transmission problem, i.e. there are real $c_0,c_1$ with
$$E_0(s)=c_0b_0(s),\ E_0'(s)=\lambda c_0b_0'(s);\qquad X(s)=c_1b_1(s),\ X'(s)=\lambda c_1b_1'(s).$$
If $\mu_0(s),\mu_1(s)\ne0$ this means $A=A(s)$, $C=C(s)$, where
$$A(s)=\log s-F\ (d=2),\quad A(s)=s(F-1)\ (d=3),\qquad C(s)=s^{d-1}(X-s)=D_1(s),$$
and then $F,X,Y_0,Y_1$ are the values of $E_0,X,\rho E_0',\rho X'$ at $\rho=s$. Three radii compatible with the same $(A,C)$ (for the same $\lambda$) are called a **matched triple**. The pairs of [WY] are built on two radii $r<R$ compatible with the same $(A,C)$ with $C=-M$, $M>R^d$.

### 1.4 Standard facts used without proof
Rellich's lemma and unique continuation; existence and uniqueness for (1.1); Schauder estimates up to the interface for two-phase transmission problems with $C^{1,\alpha}$ coefficients and $C^{2,\alpha}$ interface, and for the Dirichlet and the Robin problem in a domain, with constants that are uniform for domains $C^{2,\alpha}$-close to a ball; the local bound of the supremum of a solution by its $L^2$ norm (De Giorgi–Nash–Moser); compactness in $C^{2,\alpha'}$, $\alpha'<\alpha$, of classes of bounded domains with uniform $C^{2,\alpha}$ bounds; continuity of Dirichlet eigenvalues under $C^2$ convergence of domains; Whitney extension;
the boundary of a bounded domain with connected exterior is connected, and the complement of two disjoint closed sets, each with connected complement, is connected (Alexander duality); the analytic implicit function theorem in Banach spaces; Brouwer's theorem; Schur's lemma; pseudodifferential operators on the sphere, in particular that $\Lambda_s$ is one of order 1 with principal symbol $|\xi|$ (used in Section 4.5 and in Proposition 6.1(c)).
(RN) Let $\beta\in\mathbb R$ be such that the Robin problem $(\Delta+1)w=0$, $\partial_\nu w+\frac\beta sw=\psi$ is uniquely solvable in $B_s$. If $D'\to B_s$ in $C^{2,\alpha}$, then it is uniquely solvable in $D'$ as soon as $D'$ is close to $B_s$, and the maps $\psi\mapsto w|_{\partial D'}$, written as maps between functions of $\omega$, converge to that of $B_s$ in $\mathcal L(L^2,H^1)$ and in $\mathcal L(H^{-1},L^2)$. (Pull back to $B_s$; the coefficients converge in $C^1$; the difference is $o(1)$ from $H^{-1/2}$ to $H^{1/2}$ by the weak form and from $H^{1/2}$ to $H^{3/2}$ by $H^2$ regularity; interpolation gives the first statement. The second follows by duality, because the maps are symmetric with respect to the surface measures, whose densities converge in $C^1$.)

---

## 2. How many concentric balls share the static fields? (Theorem C)

Let $S(A,C)$ be the set of radii compatible with $(A,C)$, $(A,C)\in\mathbb R^2$. We show: $|S(A,C)|\le3$; if $|S(A,C)|=3$ then $\lambda<1$, $C>0$, and $A<0$ when $d=3$.

### 2.1 An algebraic equation
**Lemma 2.1.** Let $s$ be compatible with $(A,C)$, and let $F,Y_0,X,Y_1$ be the values of $E_0,\rho E_0',X,\rho X'$ at $\rho=s$. Then
$$Y_0\,\big(Y_1+\lambda(d-1)X\big)=-\lambda^2s^2FX.\tag{2.1}$$
*Proof.* $F=c_0b_0$, $Y_0=-\lambda c_0s\,b_1$, $X=c_1b_1$, $Y_1=\lambda c_1s\,b_1'=\lambda c_1(s\,b_0-(d-1)b_1)$ by (1.2). So $Y_1+\lambda(d-1)X=\lambda c_1s\,b_0$, and the left side is $-\lambda^2s^2c_0c_1b_0b_1$. ∎

*$d=2$* ($F=\log s-A$, $Y_0=1$, $X=s+C/s$, $Y_1=s-C/s$, $x=s^2$). (2.1) times $s$ is $(1+\lambda)x-(1-\lambda)C=-\lambda^2x(x+C)(\tfrac12\log x-A)$. If $x=-C$ the left side is $2x>0$, a contradiction; so $x\ne-C$ and
$$\psi(x)=A,\qquad \psi(x):=\tfrac12\log x+\frac1{\lambda^2}\Big[\frac2{x+C}+\frac{\lambda-1}{x}\Big].\tag{2.2}$$
*$d=3$* ($F=1+A/s$, $Y_0=-A/s$, $X=s+C/s^2$, $Y_1=s-2C/s^2$). (2.1) times $s^3$ is
$$P(s):=\lambda^2s^6+\lambda^2As^5+[\lambda^2C-(1+2\lambda)A]s^3+\lambda^2ACs^2+2(1-\lambda)AC=0.\tag{2.3}$$
If $A=0$, then $s^3=-C$. If $A\ne0$, then $s^3\neq-C$ (otherwise $P(s)=-3As^3\ne0$) and (2.3) is equivalent to
$$H(s)=-\frac1A,\qquad H(s):=\frac1s-\frac1{\lambda^2}\Big[\frac3{s^3+C}+\frac{2(\lambda-1)}{s^3}\Big].\tag{2.4}$$

### 2.2 Two lemmas
**Lemma 2.2.** On every interval where $b_1\neq0$: $\;d_1'(s)=-2s^{1-d}b_1(s)^{-2}\int_0^st^{d-1}b_1(t)^2\,dt<0$.
*Proof.* Let $R=s^p[(s^2-d+1)b_1^2+ps\,b_1b_1'+s^2b_1'^2]$. Where $b_1\ne0$, $R=s^pb_1^2W$ with $W=s^2-(d-1)+pd_1+d_1^2$, and the radial equation gives $s\,d_1'=-W$. Hence $R'=ps^{p-1}b_1^2W+2s^{p-1}b_1^2d_1W+s^pb_1^2(2s+(p+2d_1)d_1')=2s^{d-1}b_1^2$, by continuity also at zeros of $b_1$. As $b_1\sim c\,s$, $d_1\to1$ for $s\to0$, $R(0+)=0$. So $R=2\int_0^st^{d-1}b_1^2$ and $d_1'=-R/(s^{d-1}b_1^2)$. ∎

**Lemma 2.3.** Let $s$ be compatible with $(A,C)$.
(i) If $s^d+C<0$, then $s>\sigma_d$, $\sigma_2=1$, $\sigma_3=\sqrt3$.
(ii) If $C\ge0$, then $b_1(s)\neq0$ and $\mu_1(s)=d\,s^d/(s^d+C)\in(0,d]$. On an interval on which $b_1\neq0$ there is at most one radius compatible with a given $C\ge0$ (for any $A$).
*Proof.* (i) $X=s^{1-d}(s^d+C)<0$, so $c_1\ne0\neq b_1(s)$; $Y_1=s-(d-1)Cs^{1-d}>0$ because $C<0$. So $b_1'(s)/b_1(s)=X'/(\lambda X)<0$. But $b_1,b_1'>0$ on $(0,\sigma_d]$: $J_1'(s)\ge\frac12-\frac{3s^2}{16}>0$ for $s\le1$, $j_1'(s)\ge\frac13-\frac{s^2}{10}>0$ for $s^2\le3$ (alternating series with decreasing terms).
(ii) $X>0$, so $b_1(s)\ne0$, and $\lambda d_1(s)=Y_1/X=(s^d-(d-1)C)/(s^d+C)$ gives the formula for $\mu_1=d-1+\lambda d_1$, i.e. $C=s^d(d/\mu_1(s)-1)$. If $s<s'$ in the interval were both compatible with $C$, then $0<\mu_1(s')<\mu_1(s)\le d$ by Lemma 2.2, so $C=s'^d(d/\mu_1(s')-1)>s^d(d/\mu_1(s)-1)=C$, absurd. ∎

### 2.3 Proof of Theorem C, $d=2$
Radii are $s$ with $x=s^2\ne-C$, $\psi(x)=A$.

**$C<0$**, $M=-C$. Put $\phi(x)=\frac12\log x+\frac{\lambda-1}{\lambda^2x}$, so $\psi=\phi-\frac{2}{\lambda^2(M-x)}$; note $(\lambda-1)/\lambda^2\le\frac14$.
*Inner radii ($x<M$).* $x>1$ by Lemma 2.3(i). $\psi''=-\frac1{2x^2}+\frac{2(\lambda-1)}{\lambda^2x^3}-\frac{4}{\lambda^2(M-x)^3}<0$, because for $\lambda>1$, $x>1$ the second term is $\le\frac1{2x^3}<\frac1{2x^2}$. So there are at most two inner radii.
*Outer radii ($x>M$).* $x^2\psi'(x)=\frac x2-\frac1{\lambda^2}\big[\frac{2x^2}{(x-M)^2}+\lambda-1\big]$ is strictly increasing: at most two outer radii.
*Not both kinds.* $\phi'(x)=\frac1{2x}-\frac{\lambda-1}{\lambda^2x^2}>0$ for $x\ge1$. If $x<M<y$ both solve $\psi=A$, then $x>1$ and $A=\psi(x)<\phi(x)<\phi(y)<\psi(y)=A$, absurd. So $|S(A,C)|\le2$.

**$C=0$.** $\psi=\frac12\log x+\frac{\lambda+1}{\lambda^2x}$ has one critical point: at most two radii.

**$C>0,\ \lambda\ge1$.** $2\lambda^2x^2(x+C)^2\psi'(x)=(x+C)^2[\lambda^2x-2(\lambda-1)]-4x^2$. For $x>x_c:=2(\lambda+1)/\lambda^2$ the bracket exceeds 4, so the expression is $\geq x^2[\lambda^2x-2(\lambda+1)]>0$: at most one radius has $s^2\ge x_c$. The others have $s^2<x_c\le4$; $J_1(s)\ge\frac s2(1-\frac{s^2}8)>0$ on $(0,2]$, so by Lemma 2.3(ii) there is at most one of them. Total at most two.

**$C>0,\ \lambda<1$.**
$$2\lambda^2x^2(x+C)^2\psi'(x)=\lambda^2x^3+[2\lambda^2C-2-2\lambda]x^2+[\lambda^2C^2+4(1-\lambda)C]x+2(1-\lambda)C^2\tag{2.5}$$
has at most two sign changes, so at most two positive zeros: at most three radii. ∎

### 2.4 Proof of Theorem C, $d=3$
$A=0$ gives at most one radius. Let $A\neq0$.

**$C<0$, $M=-C$, $\lambda\le1$.** The coefficients of $P$ (degrees 6,5,3,2,0) are $\lambda^2$, $\lambda^2A$, $-(\lambda^2M+(1+2\lambda)A)$, $-\lambda^2AM$, $-2(1-\lambda)AM$. For $A>0$ the signs are $+\,+\,-\,-\,(-\text{ or }0)$: one change. For $A<0$: $+\,-\,?\,+\,(+\text{ or }0)$: two changes. At most two radii.

**$C<0$, $\lambda>1$.** *Inner ($s^3<M$):* $s>\sqrt3$. Here $-3/(s^3+C)=3/(M-s^3)$ is convex and $\big(\frac1s-\frac{2(\lambda-1)}{\lambda^2s^3}\big)''=\frac2{s^5}\big(s^2-\frac{12(\lambda-1)}{\lambda^2}\big)\ge\frac2{s^5}(s^2-3)>0$. So $H$ is strictly convex: at most two inner radii.
*Outer ($s^3>M$):* $s^4H'(s)=-s^2+\frac1{\lambda^2}\big[\frac{9s^6}{(s^3-M)^2}+6(\lambda-1)\big]$ is strictly decreasing: at most two outer radii.
*Not both kinds.* $\chi(s)=\frac1s-\frac{2(\lambda-1)}{\lambda^2s^3}$ is decreasing for $s^2>\frac32$. If $r$ is inner and $s>r$ outer, then $r>\sqrt3$ and $-1/A=H(r)>\chi(r)>\chi(s)>H(s)=-1/A$, absurd. At most two radii.

**$C=0$.** $P/s^3=\lambda^2s^3+\lambda^2As^2-(1+2\lambda)A$ has at most two sign changes.

**$C>0$, $\lambda\ge1$.** $s^4H'(s)=-s^2+\frac1{\lambda^2}\big[\frac{9s^6}{(s^3+C)^2}+6(\lambda-1)\big]<-s^2+s_c^2$, $s_c^2:=(6\lambda+3)/\lambda^2\le9$: at most one radius has $s\ge s_c$, and the others lie in $(0,3)$, where $j_1>0$; by Lemma 2.3(ii) there is at most one of them.

**$C>0$, $\lambda<1$.** Signs of $P$ for $A>0$: $+\,+\,?\,+\,+$, at most two radii. For $A<0$: $+\,-\,+\,-\,-$, at most three. ∎

*Remarks.* (1) The bound is sharp: matched triples exist for $\lambda<1$, $C>0$, e.g. $d=2$: $(1.65947,4.71007,8.08010)$, $\lambda=0.230335$, $C=2.49295$; $d=3$: $(2.48087,5.48684,8.87021)$, $\lambda=0.305846$, $C=9.66171$ (existence proved with interval arithmetic, `code/cert_existence.py`).
(2) The degenerate static fields $E_0=1$ ($d=2$), $1/\rho$ ($d=3$) or $E_1=\rho^{1-d}\cos\theta$ occur only at radii with $b_1(s)=0$, $\mu_0(s)=0$ or $\mu_1(s)=0$, respectively. One such field alone is shared by infinitely many radii (see Section 6). A *pair* $(E_0,E_1)$ with one or two degenerate fields is again shared by at most two radii (`solution/notes/M2_count_and_linear_map.md`, 1.6); this is not needed below.
(3) Checks: `code/check_T1.py` (identities), `code/check_T1_shape.py` (turning points for random parameters).

---

## 3. From the scattering problem to static fields

### 3.1 Real fields attached to a far field
Let $p_n(\rho),q_n(\rho)$ be the real radial solutions of $(\Delta+\varepsilon^2)u=0$ of angular order $n$, regular resp. singular at $0$, with $p_n\to\rho^n$, $q_n\to\rho^{-(n+p)}$ as $\varepsilon\to0$, except $q_0\to\log\rho$ for $d=2$:

* $d=3$: $p_n=(2n+1)!!\,\varepsilon^{-n}j_n(\varepsilon\rho)$, $\;q_n=-\varepsilon^{n+1}y_n(\varepsilon\rho)/(2n-1)!!$;
* $d=2$: $p_n=2^nn!\,\varepsilon^{-n}J_n(\varepsilon\rho)$, $\;q_n=-\frac{\pi\varepsilon^n}{2^n(n-1)!}Y_n(\varepsilon\rho)$ $(n\ge1)$, $\;q_0=\frac\pi2Y_0(\varepsilon\rho)-\ell\,p_0$, $\;\ell:=\log(\varepsilon/2)+\gamma_E$.

Let $Y_{nm}$ be real orthogonal spherical harmonics ($d=2$: $\cos,\sin$) with $Y_{00}=1$, $Y_{11}=\cos\theta$. A solution of $(\Delta+\varepsilon^2)u=0$ for large $|x|$ is $u=\sum(P_{nm}p_n+Q_{nm}q_n)Y_{nm}$. Its *data* are
$$a_{00}(u)=P_{00}\ (d=3),\qquad a_{00}(u)=Q_{00}\ (d=2),\qquad a_{nm}(u)=P_{nm}\ (n\ge1);$$
the other coefficients are the *response*. For a domain $D$ let $E_0^D,E_1^D$ be the real linear combinations of $\operatorname{Re}U_D,\operatorname{Im}U_D$ with $(a_{00},a_{11})=(1,0)$ and $(0,1)$, whenever they exist and are unique ("canonical fields"). They are real solutions of the transmission problem of $D$ (without radiation condition) and depend only on $U_D$ near infinity.
If $D,D'$ have the same far field, then $U_D=U_{D'}$ in the unbounded component of the complement of $\overline D\cup\overline{D'}$ (Rellich), hence $E_i^D=E_i^{D'}$ there.

**Lemma 3.1 (static limit).** Let $\lambda_k\to\lambda_*>0$, $\varepsilon_k\to0$ $(\varepsilon_k>0)$, let $\mu_n(s)\neq0$ for all $n\ge0$ at $\lambda_*$ ($\mu_n=\infty$ is allowed when $b_n(s)=0$), and let $\partial D^k=\{(s+h_k(\omega))\omega\}$ with $\|h_k\|_{C^{2,\alpha}}\to0$. Then for large $k$ the fields $E_i^{D^k}$ exist and converge to the static fields $E_i$ of $B_s$ (parameters $A(s),C(s)$ for $\lambda_*$): locally uniformly, and, after pulling back by diffeomorphisms $\Theta_k\to\mathrm{id}$ in $C^{2,\alpha}$ with $\Theta_k(B_s)=D^k$, in $C^2$ on each closed side of the interface, with bounded $C^{2,\alpha}$ norms. Moreover $U_{D^k}=a_{00}E_0^{D^k}+a_{11}E_1^{D^k}$ with
$$d=3:\ a_{00}=1+i\varepsilon(A(s)+o(1)),\ a_{11}=i\varepsilon+O(\varepsilon^3);\qquad d=2:\ \tfrac1{a_{00}}=\big(|\ell|-A(s)+\tfrac{i\pi}2+o(1)\big)(1+O(\varepsilon)),\ a_{11}=i\varepsilon+O(\varepsilon^2).\tag{3.1}$$

*Proof.* (1) Fix $T>s+1$. For data $a$ with $\sum(1+n)T^{2n}|a_{nm}|^2<\infty$ consider in $B_T$ the real problem $\operatorname{div}(a_D\nabla\Psi)+b_D\Psi=0$, $a_D=b_D=\lambda_k$ in $D$, $a_D=1$, $b_D=\varepsilon^2$ outside, with $\partial_\rho\Psi=N_\varepsilon\Psi+J_\varepsilon a$ on $|x|=T$, where $N_\varepsilon$ multiplies order $n$ by $q_n'(T)/q_n(T)$ (by $p_0'(T)/p_0(T)$ if $d=2$, $n=0$) and $J_\varepsilon a$ has the coefficients $a_{nm}(p_n'q_n-p_nq_n')(T)/q_n(T)$ (resp. $a_{00}(q_0'p_0-q_0p_0')(T)/p_0(T)$).
Its solutions are the solutions in $B_T$ whose Cauchy data on $|x|=T$ are those of the series with data $a$. As $\varepsilon\to0$ the multipliers tend to $-(n+p)/T$ and $(2n+p)T^{n-1}$ (to $0$ and $1/T$ if $d=2$, $n=0$) with errors $o(1)(1+n)$, resp. relative errors $o(1)$, uniformly in $n$.
The weak form on $H^1(B_T)$ satisfies a Gårding inequality. For $D=B_s$, $\varepsilon=0$ its kernel is trivial: an order-$n$ element is $c\rho^{-(n+p)}$ outside and $c'b_n$ inside; if $b_n(s)\ne0$, then $\mu_n(s)c=0$; if $b_n(s)=0$, then $c=0$ and $c'b_n'(s)=0$, so $c'=0$. Pulled back by $\Theta_k$ (identity near $|x|=T$) the forms converge in operator norm. So the problem is uniquely solvable for large $k$, and $\Psi^k_{a^k}\circ\Theta_k\to\Psi_a$ in $H^1(B_T)$ if $a^k\to a$. Schauder estimates on both sides of the fixed interface $\partial B_s$ bound the $C^{2,\alpha}$ norms, so convergence holds in $C^2$ on each side.

(2) Outgoing solutions are $q_n+i\gamma_np_n$ with $\gamma_n=\frac{\varepsilon^{2n+1}}{(2n-1)!!(2n+1)!!}$ ($d=3$), $\gamma_n=\frac{\pi\varepsilon^{2n}}{4^nn!(n-1)!}$ ($d=2$, $n\ge1$), and $q_0+(\ell-\frac{i\pi}2)p_0$ for $d=2$, $n=0$. The incident wave is $\sum i_{nm}p_nY_{nm}$ with $i_{00}=1$, $i_{11}=i\varepsilon$, $|i_{nm}|\le c^n\varepsilon^n/n!$. Hence $U_{D^k}=\Psi_a$ with $a_{nm}=i_{nm}+i\gamma_nQ_{nm}$ ($n\ge1$, or $d=3$), and for $d=2$: $P_{00}=1+(\ell-\frac{i\pi}2)a_{00}$. The response depends linearly, boundedly and with real coefficients on $a$.

*$d=3$.* $|a-i|\le c\,\varepsilon|a|$, hence $a_{00}=1+i\varepsilon(A(s)+o(1))$, $a_{11}=i\varepsilon+O(\varepsilon^3)$, all other $a_{nm}=O(\varepsilon^2)$. Solving for the real combinations,
$$E_0=(1+o(1))\operatorname{Re}U+O(\varepsilon^2)\operatorname{Im}U,\qquad E_1=(-A(s)+o(1))\operatorname{Re}U+\varepsilon^{-1}(1+o(1))\operatorname{Im}U\tag{3.2}$$
have data $(1,0;O(\varepsilon^2))$ and $(0,1;O(\varepsilon))$.

*$d=2$.* For the static ball $P_{00}=-A(s)a_{00}$; so $P_{00}=(-A(s)+o(1))a_{00}+O(\varepsilon(1+|a_{00}|))$, while $a_{11}=i\varepsilon+O(\varepsilon^2(1+|a_{00}|))$ and the other $a_{nm}$ are $O(\varepsilon^2(1+|a_{00}|))$. This gives (3.1). With $\zeta=1/a_{00}$, the field $\zeta U$ has data $(1,\,i\varepsilon\zeta+O(\varepsilon^2|\ell|);\,O(\varepsilon^2|\ell|))$, so $\operatorname{Im}a_{11}(\zeta U)=\varepsilon|\ell|(1+o(1))$, $\operatorname{Re}a_{11}(\zeta U)=O(\varepsilon)$, and
$$E_1=\frac{\operatorname{Im}(\zeta U)}{\operatorname{Im}a_{11}(\zeta U)},\qquad E_0=\operatorname{Re}(\zeta U)-\frac{\operatorname{Re}a_{11}(\zeta U)}{\operatorname{Im}a_{11}(\zeta U)}\operatorname{Im}(\zeta U)\tag{3.3}$$
have data $(0,1;O(\varepsilon))$ and $(1,0;O(\varepsilon^2|\ell|))$.
In both cases the data converge to those of the static fields, and (1) gives the claim. ∎

### 3.2 Domains with the same far field have the same static limit
**Lemma 3.2.** Let $\lambda_k\to\lambda_*>0$, $\varepsilon_k\to0$, let $s,s'$ be non-resonant for $\lambda_*$, and let $D^k,D'^k$ be domains with the same far field for $(\lambda_k,\varepsilon_k)$ such that $D^k-a^k\to B_s$, $D'^k-a'^k\to B_{s'}$ (in the sense of Lemma 3.1). Then the far field is not zero for large $k$, $a^k-a'^k\to0$, and $A(s)=A(s')$, $C(s)=C(s')$.

*Proof.* Translating a domain by $-b$ multiplies its total field by a phase and translates it. So Lemma 3.1 applies to $D^k-a^k$. The order-0 decaying coefficient of its total field is $A(s)+o(1)$ for $d=3$, with $A(s)=-\lambda_* s\,d_0(s)F\neq0$ because $b_1(s)\ne0$, and $a_{00}\neq0$ for $d=2$. So the far field is not zero. If $\overline{D^k}\cap\overline{D'^k}=\emptyset$, the common scattered field would extend to an entire radiating solution, i.e. to $0$. So the closures intersect, $a^k-a'^k$ is bounded, and we may assume $a^k=0$, $a'^k\to a'$ (subsequence).
$d=3$: by (3.1) and Lemma 3.1, $U\to1+A(s)/|x|$ and $U\to1+A(s')/|x-a'|$ for large $|x|$; so $A(s)=A(s')\ne0$, $a'=0$. $d=2$: $U/a_{00}\to\log|x|-A(s)$ and $U/a_{00}'\to\log|x-a'|-A(s')$, where by (3.1) $a_{00}/a_{00}'\to1$; again $a'=0$, $A(s)=A(s')$.
The canonical fields $E_1$ of $D^k$ and of $D'^k-a'^k$ then have the same limit near infinity (they are combinations of $U$ and $U(\cdot+a'^k)$, $a'^k\to0$, with the normalization of 3.1), i.e. $(\rho+C(s)\rho^{1-d})\cos\theta=(\rho+C(s')\rho^{1-d})\cos\theta$. ∎

### 3.3 Two different domains near the same sphere have different far fields
Let $s$ be compatible with $(A,C)$ for $\lambda$ (Section 1.3) and let $b_1(s)\neq0$. Let $E_0,E_1$ be the static fields with these parameters, continued into $B_s$, and let $F,Y_0,X,Y_1$ be the values of $E_0,\rho E_0',X,\rho X'$ at $\rho=s$, taken from outside. We do not exclude $\mu_n(s)=0$ for $n\geq2$ or $b_n(s)=0$ for $n\neq1$. We have
$$Y_0\neq0,\qquad (d-1)b_1(s)+\lambda s\,b_1'(s)\neq0,\qquad F\neq0\ \text{ if }\lambda=1.$$
Indeed, $F=c_0b_0(s)$ and $Y_0=-\lambda c_0s\,b_1(s)$ with $c_0\neq0$, because $E_0(s)$ and $E_0'(s)$ are not both $0$; $c_1$ times the second number is $(d-1)X+Y_1=ds$; and for $\lambda=1$ the second number is $s\,b_0(s)$ by (1.2).

Let $\mathcal W_s$ be the space of all real solutions of $(\Delta+1)w=0$ in $B_s$ that are smooth up to $|x|=s$. Superscripts $+$ and $-$ denote values taken from outside and from inside, and $(\cdot,\cdot)$ is the inner product of $L^2(S^{d-1})$. For real $\kappa\in L^2(S^{d-1})$ and $w\in\mathcal W_s$ put
$$B_i(\kappa,w)=\int_{S^{d-1}}\kappa\,\big\{\eta\,[\partial_\rho E_i^+\,\partial_\rho w+\nabla_tE_i\cdot\nabla_tw]-\lambda E_iw\big\}\,d\omega\qquad(\text{values on }|x|=s),$$
$$(I_s):\qquad B_0(\kappa,w)=B_1(\kappa,w)=0\ \text{ for all }w\in\mathcal W_s\ \Longrightarrow\ \kappa=0 .$$
For $w=b_n(\rho)Y$, $Y\in\mathcal H_n$, one integration by parts and the formula for $\Pi_n\operatorname{div}_\omega(h_{n\mp1}\nabla_\omega\cos\theta)$ in Section 1.2 give (with $b_n,b_n'$ taken at $s$)
$$B_0(\kappa,w)=-\frac{\mathsf g_n}{s^2}\,(\kappa,Y),\qquad B_1(\kappa,w)=-\frac1{s^2}\big[\mathsf k_n^-\,(\cos\theta\,\Pi_{n-1}\kappa,Y)+\mathsf k_n^+\,(\cos\theta\,\Pi_{n+1}\kappa,Y)\big],\tag{3.4}$$
$$\mathsf g_n=\lambda s^2Fb_n-\eta Y_0s\,b_n',\qquad\mathsf k_n^-=\lambda s^2Xb_n-\eta\big(Y_1s\,b_n'+(n+p)Xb_n\big),\qquad\mathsf k_n^+=\lambda s^2Xb_n-\eta\big(Y_1s\,b_n'-nXb_n\big).$$
If $b_n(s)\mu_n(s)\neq0$, these numbers are $b_n\mu_ns^{-(n+p-1)}$ times $G_n$, $K_n^-$, $K_n^+$. So if $b_n(s)\mu_n(s)\ne0$ for all $n$, then $(I_s)$ says: a displacement $\kappa$ of the sphere to which neither $E_0$ nor $E_1$ responds in the sense of (1.3) is zero; and it holds if $G_n(s)\neq0$ for all $n$. (Checks: `code/check_resonant_forms.py`, `code/check_H.py`; non-zonal harmonics: `reviews/scratch_T2/d_nonaxi.py`.)

*Test functions.* Fix $\beta\in\mathbb R$ with $s\,b_n'(s)+\beta b_n(s)\neq0$ for all $n\geq0$; this is possible because $d_n(s)\to\infty$. Then the Robin problem $(\Delta+1)w=0$ in $B_s$, $\partial_\rho w+\frac\beta sw=\psi$ on $|x|=s$, has a unique solution $w=w_\psi$, and $\mathcal W_s=\{w_\psi:\psi\in C^\infty(S^{d-1})\}$.

**Lemma 3.3.** Let $\lambda_k\to\lambda_*$, where either $\lambda_k=1$ for all $k$ or $\lambda_*\neq1$; let $\varepsilon_k\to0$. Let $s$ be compatible with $(A,C)$ for $\lambda_*$, let $b_1(s)\neq0$, and assume $(I_s)$ for $\lambda_*$. Let $D^k,D'^k$ be domains with boundaries $\{(s+h_k)\omega\}$, $\{(s+h_k')\omega\}$, $h_k,h_k'\to0$ in $C^{2,\alpha}$, with the same far field for $(\lambda_k,\varepsilon_k)$, whose canonical fields exist for large $k$ and converge uniformly on $B_{s+1}$ to $E_0,E_1$. Then $D^k=D'^k$ for all large $k$.

If $s$ is regular for $\lambda_*$, then by Lemma 3.1 the assumptions on $s$ and on the canonical fields are satisfied with $(A,C)=(A(s),C(s))$.

*Proof.* Otherwise $\kappa=h-h'\ne0$ for infinitely many $k$; we drop $k$. Put $U=E_i^D$, $U'=E_i^{D'}$, $a=1+\eta\chi_D$, $b=\varepsilon^2+(\lambda-\varepsilon^2)\chi_D$, and $a',b'$ with $D'$. By Schauder estimates up to the interface, $U$ and $U'$ converge to $E_i$ also in $C^2$ on each closed side of the interface (after pulling back as in Lemma 3.1), with bounded $C^{2,\alpha}$ norms. $D,D'$ are star-shaped about $0$, so the complement of $D\cup D'$ is connected and $W:=U-U'=0$ there.

*Identity.* Let $w$ be continuous near $\overline{D\cup D'}$, $C^2$ up to $\partial D'$ from both sides, $(\Delta+1)w=0$ in $D'$, $\lambda\partial_\nu w^-=\partial_\nu w^+$ on $\partial D'$, and $r_w=(\Delta+\varepsilon^2)w$ outside $D'$. Subtract the weak equations of $U$ and $U'$ tested with $w$ (cut off where $W=0$) and integrate by parts on both sides of $\partial D'$:
$$\int(a-a')\nabla U\cdot\nabla w-(b-b')Uw=-\int(a'\nabla W\cdot\nabla w-b'Ww)=\int_{D\setminus D'}W\,r_w .\tag{3.5}$$
*Main term.* On the ray through $\omega$ the set $D\setminus D'$ (if $\kappa(\omega)>0$) or $D'\setminus D$ (if $\kappa(\omega)<0$) has length $|\kappa(\omega)|$ and touches $x'=(s+h'(\omega))\omega\in\partial D'$. $\nabla U$ at $x'$ is $\nabla E_i^-(s\omega)+o(1)$ if $\kappa>0$ and $\nabla E_i^+(s\omega)+o(1)$ if $\kappa<0$; second derivatives are bounded; and $\partial_\nu E^-\partial_\nu w^+=\partial_\nu E^+\partial_\nu w^-$ since $\lambda\partial_\nu E^-=\partial_\nu E^+$, $\partial_\nu w^+=\lambda\partial_\nu w^-$. With $\varphi(\omega)=w(x')$ the left side of (3.5) equals
$$s^{d-1}\int\kappa\,\{\eta[\partial_\rho E_i^+\,\partial_\nu w^-+\nabla_tE_i\cdot\nabla_t\varphi]-\lambda E_i\varphi\}\,d\omega+\mathrm{Err},\quad |\mathrm{Err}|\le o(1)\int|\kappa|(|\varphi|+|\eta||\nabla w^-|)+c\int\kappa^2\|w\|_{C^2}.$$
$W=0$ on $\partial D$ and $\nabla W$ is bounded, so $|W|\le c|\kappa|$ in $D\setminus D'$ and the right side of (3.5) is $\le c\int\kappa^2\|w\|_{C^2}$.

*Choice of $w$.* Given $\psi\in C^{1,\alpha}(S^{d-1})$ let $w^-$ solve $(\Delta+1)w^-=0$ in $D'$, $\partial_\nu w^-+\frac\beta sw^-=\psi$ on $\partial D'$ ($\psi$ as a function of $\omega=x/|x|$); for large $k$ this problem is uniquely solvable, because it is for $B_s$. Let $w^+$ be a $C^{2,\alpha}$ extension with $w^+=w^-$, $\partial_\nu w^+=\lambda\partial_\nu w^-$ on $\partial D'$ (Whitney extension with the $C^{1,\alpha}$ gradient field $\nabla w^-+\eta(\partial_\nu w^-)\nu$). Then $\|w\|_{C^2}\le c\|\psi\|_{C^{1,\alpha}}$. By (RN) in Section 1.4 the function $\varphi(\omega)=w^-(x')$ differs from $w_\psi|_{|x|=s}$ by at most $o(1)\|\psi\|_{L^2}$ in $H^1$ and by at most $o(1)\|\psi\|_{H^{-1}}$ in $L^2$; and $\partial_\nu w^-=\psi-\frac\beta s\varphi$. Hence, with $B_i$ formed for $\lambda_*$ (if $\lambda_*\neq1$ the change from $\lambda_k$ to $\lambda_*$ is absorbed in the first term),
$$|B_i(\kappa,w_\psi)|\le o(1)\,\|\kappa\|_{L^2}\,N(\psi)+c\,\|\kappa\|_{L^2}^2\,\|\psi\|_{C^{1,\alpha}},\qquad N(\psi)=\|\psi\|_{L^2}\ (\lambda_*\neq1),\quad N(\psi)=\|\psi\|_{H^{-1}}\ (\lambda_k=1);\tag{3.6}$$
for $\lambda_k=1$ the terms with derivatives of $w$ are absent because $\eta=0$.

*Case $\lambda_k=1$.* Here $B_0(\kappa,w)=-F\int\kappa w$, $F\neq0$. Let $Z=\{n:b_n(s)=0\}$, a finite set, and let $\Pi_Z$ be the projection onto $\bigoplus_{n\in Z}\mathcal H_n$. Let $w$ be the solution of $(\Delta+1)w=0$ in $B_s$ with $w=-F^{-1}(\kappa-\Pi_Z\kappa)$ on $|x|=s$ and without components of order $n\in Z$, and let $\psi=\partial_\rho w+\frac\beta sw$, so $w=w_\psi$. Then $\|\psi\|_{H^{-1}}\le c\|\kappa\|_{L^2}$ and $\|\psi\|_{C^{1,\alpha}}\le c\|\kappa\|_{C^{2,\alpha}}\to0$. So (3.6) with $i=0$ gives $\|\kappa-\Pi_Z\kappa\|^2_{L^2}\le o(1)\|\kappa\|^2_{L^2}$.

*Case $\lambda_*\ne1$.* Here $B_0(\kappa,w)=\int\kappa\,\big(\eta\frac{Y_0}s\partial_\rho w-\lambda Fw\big)$, and the operator $w\mapsto\eta\frac{Y_0}s\partial_\rho w-\lambda Fw$ maps $b_n(\rho)Y$ to $-\frac{\mathsf g_n}{s^2}Y$. As $\eta Y_0\neq0$ and $d_n(s)\to\infty$, the set $Z=\{n:\mathsf g_n=0\}$ is finite; let $\Pi_Z$ be the projection onto $\bigoplus_{n\in Z}\mathcal H_n$. Let $w$ be the solution of the Robin problem $(\Delta+1)w=0$ in $B_s$, $\eta\frac{Y_0}{s}\partial_\rho w-\lambda Fw=\kappa-\Pi_Z\kappa$ on $|x|=s$, without components of order $n\in Z$, and let $\psi=\partial_\rho w+\frac\beta sw$. Then $\|\psi\|_{L^2}\le c\|\kappa\|_{L^2}$ and $\|\psi\|_{C^{1,\alpha}}\le c\|\kappa\|_{C^{1,\alpha}}\to0$. Again (3.6) with $i=0$ gives $\|\kappa-\Pi_Z\kappa\|^2_{L^2}\le o(1)\|\kappa\|^2_{L^2}$.

*Conclusion.* In both cases a subsequence of $\kappa/\|\kappa\|_{L^2}$ converges in $L^2$ to some $\kappa_*$ in the range of $\Pi_Z$ with $\|\kappa_*\|_{L^2}=1$. Dividing (3.6) by $\|\kappa\|_{L^2}$ for fixed smooth $\psi$ and $i=0,1$ gives $B_0(\kappa_*,w)=B_1(\kappa_*,w)=0$ for all $w\in\mathcal W_s$. So $\kappa_*=0$ by $(I_s)$: a contradiction. ∎

**Lemma 3.4 ($(I_s)$ holds for almost all $\lambda$).** There is a countable set $\Lambda_1\subset(0,\infty)\setminus\{1\}$ such that for every $\lambda\in(0,\infty)\setminus\Lambda_1$ (in particular for $\lambda=1$) the following holds: if $s$ is compatible with some $(A,C)$ for $\lambda$ and $b_1(s)\neq0$, then $(I_s)$ is satisfied. In particular, for these $\lambda$ every non-resonant radius is regular.

*Proof.* Suppose that $0\neq\kappa$ satisfies $B_0(\kappa,\cdot)=B_1(\kappa,\cdot)=0$. By (3.4), $\mathsf g_n\Pi_n\kappa=0$ for all $n\geq0$. We use: for $0\ne Y\in\mathcal H_N$, $\Pi_{N+1}(\cos\theta\,Y)\neq0$, because the polynomial $x_1Y(x)$ is not divisible by $|x|^2$.

*$\lambda=1$.* $\mathsf g_n=s^2Fb_n(s)$ with $F\neq0$. So $\Pi_n\kappa\neq0$ only for the finitely many $n$ with $b_n(s)=0$. Let $N$ be the largest $n$ with $\Pi_n\kappa\neq0$. Then $b_N(s)=0$, hence $b_{N+1}(s)\neq0$, and $X\neq0$ as $b_1(s)\ne0$. For $n=N+1$ the second formula in (3.4) gives $s^2Xb_{N+1}(s)\,\Pi_{N+1}(\cos\theta\,\Pi_N\kappa)=0$: a contradiction.

*$\lambda\neq1$.* $\mathsf g_n\neq0$ for large $n$. So again only finitely many $\Pi_n\kappa$ are non-zero; let $N$ be the largest $n$ with $\Pi_n\kappa\neq0$. Then $\mathsf g_N=0$, and (3.4) for $B_1$ with $n=N+1$ gives $\mathsf k_{N+1}^-=0$. Insert $F=c_0b_0$, $Y_0=-\lambda c_0s\,b_1$, $X=c_1b_1$, $Y_1=\lambda c_1s\,b_1'$ ($c_0,c_1\neq0$):
$$b_0b_N+(\lambda-1)b_1b_N'=0,\qquad \lambda s^2b_1b_{N+1}-(\lambda-1)\big(\lambda s^2b_1'b_{N+1}'+(N+1+p)b_1b_{N+1}\big)=0\qquad(\text{at }s).\tag{3.7}$$
$N\neq1$: for $N=1$ the first expression is $\frac{b_1}s\big((d-1)b_1+\lambda s\,b_1'\big)\neq0$ by (1.2). We show that for $N=0$ and for each $N\geq2$ the system (3.7) has only countably many solutions $(\lambda,s)$ with $b_1(s)\neq0$, $\lambda\neq1$; then $\Lambda_1$ is countable.
If $b_N'(s)\ne0$, the first equation gives $\lambda=1-\frac{b_0b_N}{b_1b_N'}=1+\frac{s^2}{d_0(s)d_N(s)}$. The second expression, divided by $b_1b_{N+1}$, is then the meromorphic function $f_N(s)=\lambda s^2-(\lambda-1)(\lambda d_1d_{N+1}+N+1+p)$ on $(0,\infty)$. As $s\to0$, $d_0\sim-s^2/d$ and $d_n\to n$ $(n\geq1)$, so $f_N\to d(2N^2-d)/N^2\neq0$ for $N\geq2$, and $f_0\to-\infty$. So $f_N\not\equiv0$, and the zeros of $f_N$ together with the zeros of $b_{N+1}$ form a countable set of radii $s$, each with one $\lambda$.
If $b_N'(s)=0$ (countably many $s$; $N\geq2$ because $b_0'=-b_1$), then $b_N(s)\neq0$, so $b_0(s)=0$. The second expression is a polynomial in $\lambda$ of degree $\le2$. It is not identically zero: at $\lambda=1$ it is $s^2b_1b_{N+1}$, and if $b_{N+1}(s)=0$ it is $-\lambda(\lambda-1)s^2b_1'b_{N+1}'$ with $b_{N+1}'(s)\neq0$ and $b_1'(s)=-\frac{d-1}sb_1(s)\neq0$. So there are at most two $\lambda$ for each such $s$. ∎ (`code/check_T3.py`, (f); `code/check_resonant_forms.py`.)

**Lemma 3.5 (bounded radii).** For every $S>1$ there are only finitely many pairs $(\lambda,s)$, $\lambda>0$, $s\in[1/S,S]$, such that $s$ is compatible with some $(A,C)$ for $\lambda$, $b_1(s)\neq0$, and $(I_s)$ fails. None of them has $\lambda=1$. We denote by $\Lambda_1(S)$ the finite set of the $\lambda$ that occur in these pairs.

*Proof.* $\lambda\neq1$ by Lemma 3.4. By its proof, every such pair $(\lambda,s)$ satisfies (3.7) with $N=0$ or some $N\geq2$. For fixed $N$ there are finitely many solutions $(\lambda,s)$ of (3.7) with $s\in[1/S,S]$ and $b_1(s)\neq0$, because the zeros of $f_N\not\equiv0$, $b_{N+1}$ and $b_N'$ do not accumulate in $(0,\infty)$ and each of these $s$ belongs to at most two $\lambda$. Suppose that there are solutions $(\lambda,s)\in(0,\infty)\times[1/S,S]$, $\lambda\neq1$, with $N\to\infty$. By Section 1.1, $d_N=N+O(1/N)$ uniformly for $s\le S$, so $b_N,b_N',b_{N+1}\neq0$ at $s$ for large $N$. The first equation in (3.7) shows $b_0(s)\neq0$, so $d_0=d_0(s)$ is finite and $\neq0$, and
$$\lambda=1+\frac{s^2}{d_0d_N}.\tag{3.8}$$
Insert this for the factor $\lambda-1$ and $d_1=-\frac{s^2}{d_0}-(d-1)$ in $f_N(s)=0$ and multiply by $d_0^2/s^2$:
$$\lambda\big[d_0^2+\varrho\,(s^2+(d-1)d_0)\big]=\varrho'd_0,\qquad\varrho=\frac{d_{N+1}}{d_N}\to1,\quad\varrho'=\frac{N+1+p}{d_N}\to1.\tag{3.9}$$
For a subsequence $s\to s_*\geq1/S$ and $d_0\to\delta\in[-\infty,\infty]$. If $\delta=\pm\infty$, then $\lambda\to1$ by (3.8), while (3.9) divided by $d_0^2$ gives $\lambda\to0$: a contradiction. If $\delta=0$, the bracket in (3.9) tends to $s_*^2>0$; so $\lambda\to0$, and $d_0>0$ because $\lambda>0$; but then $\lambda>1$ by (3.8): a contradiction. If $\delta$ is finite and not $0$, then $\lambda\to1$ by (3.8), because $d_N\to\infty$, and (3.9) gives $\delta^2+(d-2)\delta+s_*^2=0$. This is impossible for $d=2$, and for $d=3$ because $\delta=s_*\cot s_*-1$ and $\delta^2+\delta+s_*^2=\frac{s_*(s_*-\frac12\sin2s_*)}{\sin^2s_*}>0$. ∎

*Remark.* `code/check_exceptional.py` checks the algebra of this proof and lists, in floating point, the solutions of (3.7) with $0.3\le s\le12$ and $N\le40$: there are $27$ for $d=2$ and $27$ for $d=3$, and the largest order that occurs is $N=9$. (3.7) is necessary for a violation of $(I_s)$. For $N=0$ and for $d=3$ it is also sufficient: take $\kappa=1$, resp. $\kappa=\operatorname{Re}Y_{NN}$, for which $\cos\theta\,\kappa\in\mathcal H_{N+1}$. For $d=2$, $N\geq2$ one needs in addition $\mathsf k^+_{N-1}=0$ or a second order $n\neq N$ with $\mathsf g_n=0$; numerically neither occurs, so for $d=2$ only the $7$ solutions with $N=0$ violate $(I_s)$. For none of the $54$ pairs we found a second radius in $[1/12,12]$ with the same $(A,C)$ (`code/list_exceptional_pairs.py`, floating point); so in this range the pairs of type (i) in Theorem A(a) are pairs $(\lambda,r)$ for which $r$ itself is not regular. For unbounded radii the exceptional values of $\lambda$ accumulate, for example, at $\lambda=2$: for $N=0$ and $t=s/d_0(s)=-b_0(s)/b_1(s)$, (3.7) is equivalent to $\lambda=1+t^2$ and $1=t^2\big(t+\frac{d-1}s\big)^2+\frac{(d-1)t^2}{s^2\lambda}$, so $t\to\pm1$ as $s\to\infty$; and $t$ takes all real values between two consecutive zeros of $b_1$.

---

## 4. The local obstruction near a matched triple

### 4.1 Statement
For $0<r_2<r_3$ and $C>0$ let $g>0$ be given by
$$g^2=\frac{r_2^2r_3^2}{C}\ \ (d=2),\qquad g^2=\frac{2\,r_2^2r_3^2\,(r_2^2+r_2r_3+r_3^2)}{3\,C\,(r_2+r_3)}\ \ (d=3).\tag{4.1}$$

**Theorem 4.1.** Let $0<\lambda_*<1$ and let $r_1<r_2<r_3$ be a matched triple for $\lambda_*$ with parameters $(A,C)$ (so $C>0$, and $A<0$ if $d=3$). Assume that at $\lambda_*$

* (N1) $b_n(r_j)\neq0$ and $\mu_n(r_j)\neq0$ for all $n\geq0$ and $j=1,2,3$;
* (N2) $G_n(r_2)\neq0$ and $G_n(r_3)\neq0$ for all $n\ge0$;
* (N3) $U_n(r_2)\neq U_n(r_3)$ for $n=1$ and for all $n\geq3$;
* (N4) $D_2(r_2)\neq D_2(r_3)$;
* (N5) $g>r_1$.

Let $\lambda_k\to\lambda_*$, $\varepsilon_k\to0$ $(\varepsilon_k>0)$, and let $D_1^k,D_2^k,D_3^k$ be domains whose boundaries converge in $C^{2,\alpha}$ to the spheres $|x|=r_1,r_2,r_3$. Then for all large $k$ the three domains do not all have the same far field for $(\lambda_k,\varepsilon_k)$.

*Idea.* The common exterior field is defined outside $D_1$, so near $\partial D_2$ and $\partial D_3$ it is analytic with uniform bounds. $D_2$ and $D_3$ give two equations for each angular order. Eliminating the field $E_1$ leaves a two-term recursion for the field $E_0$ whose solutions either grow like $g^n$, which is impossible because the field exists down to radius $r_1<g$, or are of the size of the forcing. The forcing is the part of the plane wave of order 2. At this order the two equations then contradict each other.

*Conventions for the proof.* Suppose that the far fields are equal for a sequence $k\to\infty$. We drop $k$. $o(1)$ and $O(\cdot)$ refer to $k\to\infty$; $a\lesssim b$ means $a\le cb$ with $c$ independent of $k$ and of the angular order $n$. $|\cdot|$ on $\mathcal H_n$ is the $L^2(S^{d-1})$ norm. *Zonal* means invariant under rotations about $e_1$ ($d=2$: even in $\theta$).
For large $k$ the closure of $D_j$ lies in $D_{j+1}$. By Rellich's lemma and unique continuation the total field of $D_1$ equals that of $D_2$ outside $D_2$ and that of $D_3$ outside $D_3$. So there is one field $U$ outside $D_1$, and the canonical fields $E_i:=E_i^{D_1}$ $(i=0,1)$ are real solutions of $(\Delta+\varepsilon^2)E_i=0$ outside $D_1$, for which $D_2$ and $D_3$ both solve the transmission problem. Nothing else about $D_1$ is used.
By Lemma 3.1, $E_i$ tends to the static field with parameters $(A,C)$, uniformly on compact subsets of $\{|x|>r_1\}$. For $|x|>r_1+o(1)$ write
$$E_i=\sum_n\big[p_n(\rho)P_n^{(i)}(\omega)+q_n(\rho)Q_n^{(i)}(\omega)\big],\qquad P_n^{(i)},Q_n^{(i)}\in\mathcal H_n .$$

### 4.2 Step 0: choice of the origin
*After translating the three domains by a common vector $o(1)$ we have $Q_1^{(0)}=0$.*
The total field of $D-b$ is $e^{-i\varepsilon b\cdot e_1}U(\cdot+b)$. So the canonical fields $E_i^b$ of $D_1-b$ are the elements with data $(1,0)$, $(0,1)$ in the real span of $E_0(\cdot+b),E_1(\cdot+b)$. For the static fields, $E_0(\cdot+b)$ has data $(1,0)$ and $E_1(\cdot+b)$ has data $(b_1,1)$ ($d=3$), $(0,1)$ ($d=2$). Hence $E_0^b=E_0(\cdot+b)+o(1)$, uniformly for $|b|\le\beta_0$ ($\beta_0$ small) and on compact subsets of $|x|>r_1+\beta_0$. Identify $\mathcal H_1$ with $\mathbb R^d$ by $v\mapsto v\cdot\omega$. The decaying coefficient of order 1 of $E_0^b$ is $b+o(1)$ for $d=2$ and $-Ab+o(1)$ for $d=3$, uniformly and continuously in $b$. By Brouwer's theorem it vanishes for some $b=o(1)$. The translated domains still converge to the spheres $|x|=r_j$. From now on $Q_1^{(0)}=0$.

### 4.3 Step 1: size of the data
Put $\varpi=\varepsilon^2$ for $d=3$, $\varpi=\varepsilon/|\log\varepsilon|$ for $d=2$. By definition $P_0^{(0)}=1$, $P_0^{(1)}=0$ ($d=3$), $Q_0^{(0)}=1$, $Q_0^{(1)}=0$ ($d=2$), and the $\cos\theta$-components of $P_1^{(0)},P_1^{(1)}$ are $0$ and $1$. For $n\ge1$ let $\dot P_n^{(i)}=P_n^{(i)}$, except $\dot P_1^{(1)}=P_1^{(1)}-\cos\theta$. Let $Z_n=P_n(\cos\theta)$ ($d=3$), $Z_n=\cos n\theta$ ($d=2$).
*For every $T>1$ and all $n\ge1$, with constants depending on $T$:*
$$|\dot P_n^{(i)}|\lesssim\varpi T^{-n};\qquad\text{zonal part of }P_2^{(1)}=\varpi(\kappa_*+o(1))Z_2,\quad\kappa_*=\tfrac A3\ (d=3),\ \ \kappa_*=-\tfrac\pi8\ (d=2);\tag{4.2}$$
$$|P_n^{(1)}|\le o(1)\,\varpi T^{-n}\ (n\ge4\text{ even}),\qquad|\dot P_n^{(0)}|\le o(1)\,\varpi T^{-n}\ (n\geq1\text{ odd}).\tag{4.3}$$

*$d=3$.* The growing part of order $n$ of $U$ is $P_n(U)=i_n+i\gamma_nQ_n(U)$ with $i_n=\frac{i^n\varepsilon^n}{(2n-1)!!}Z_n$, $\gamma_n=\frac{\varepsilon^{2n+1}}{(2n-1)!!(2n+1)!!}$, and $|Q_n(U)|\lesssim t^n$ for a fixed $t>r_1$. $i_n$ is real for even $n$ and imaginary for odd $n$. Insert this in (3.2).
$n=2$: $P_2^{(1)}=(-A+o(1))(-\frac{\varepsilon^2}3)Z_2+O(\varepsilon^4)$ and $P_2^{(0)}=O(\varepsilon^2)$.
$n\ge3$: $P_n^{(1)}=O(\varepsilon^n)$ for even $n$ and $O(\varepsilon^{n-1})$ for odd $n$; $P_n^{(0)}=O(\varepsilon^n)$ for even $n$ and $O(\varepsilon^{n+2})$ for odd $n$.
$n=1$: the components orthogonal to $\cos\theta$ come only from $i\gamma_1Q_1(U)$. In $E_1$ the largest term is $\varepsilon^{-1}\gamma_1\operatorname{Re}Q_1(U)$; since $\operatorname{Re}U=(1+o(1))E_0+O(\varepsilon^3)E_1$ and $Q_1^{(0)}=0$, it is $O(\varepsilon^2\cdot\varepsilon^3)$. The other terms are $O(\varepsilon^4)$.
The factors $1/(2n-1)!!$ give the decay $T^{-n}$.

*$d=2$.* With $\zeta=1/a_{00}$ write $\zeta U=E_0+(\varrho+i)\nu E_1$, $\nu=\operatorname{Im}a_{11}(\zeta U)$, $\varrho=\operatorname{Re}a_{11}(\zeta U)/\nu$; by (3.1) and the lines after it $\nu=\varepsilon|\ell|(1+o(1))$, $\varrho=O(1/|\ell|)$, and $|\ell|=|\log\varepsilon|(1+o(1))$. The growing part of order $n\geq1$ of $\zeta U$ is $P_n(\zeta U)=\zeta i_n+i\gamma_n\big[Q_n^{(0)}+(\varrho+i)\nu Q_n^{(1)}\big]$ with $i_n=\frac{2i^n\varepsilon^n}{2^nn!}Z_n$, $\gamma_n=\frac{\pi\varepsilon^{2n}}{4^nn!(n-1)!}$. By (3.3)
$$P_n^{(1)}=\tfrac1\nu\operatorname{Im}P_n(\zeta U),\qquad P_n^{(0)}=\operatorname{Re}P_n(\zeta U)-\varrho\operatorname{Im}P_n(\zeta U).$$
$n=2$: $\operatorname{Im}(\zeta i_2)=-\frac{\varepsilon^2}4(\frac\pi2+o(1))Z_2$, so $P_2^{(1)}=-\frac\pi8\frac{\varepsilon}{|\ell|}(1+o(1))Z_2+O(\varepsilon^3)$. $n\geq3$: $P_n^{(1)}=O(\varepsilon^{n-1})$. $n=1$, component $\sin\theta$: $P_1^{(1)}=\frac{\gamma_1}\nu(Q_1^{(0)}+\varrho\nu Q_1^{(1)})=O(\varepsilon^2)$ because $Q_1^{(0)}=0$. Finally $P_n^{(0)}=O(|\ell|\varepsilon^n)$ for $n\geq2$, and the $\sin\theta$-component of $P_1^{(0)}$ is $O(\varepsilon^3|\ell|)$. So for $d=2$ all data except $P_2^{(1)}$ are $o(\varpi)T^{-n}$. ∎(Step 1)

### 4.4 Reference radii and unknowns
$A(s)$ and $C(s)$ depend on $\lambda$. Because $A'=\mp G_0$, $C'=K_1^-$, the Jacobian of $(a,b)\mapsto(A(a)-A(b),C(a)-C(b))$ at $(r_2,r_3)$ is $\mp G_0(r_2)G_0(r_3)(U_1(r_2)-U_1(r_3))\ne0$. So for $\lambda$ near $\lambda_*$ there are radii $r_2(\lambda),r_3(\lambda)$, continuous in $\lambda$ and equal to $r_2,r_3$ at $\lambda_*$, that are compatible for $\lambda$ with common parameters $(A_\lambda,C_\lambda)\to(A,C)$. From now on $r_2,r_3$ denote $r_2(\lambda_k),r_3(\lambda_k)$ and $E_i^0$ the static fields with parameters $(A_{\lambda_k},C_{\lambda_k})$.
Put $\delta U_n=U_n(r_2)-U_n(r_3)$, $\delta V_n=V_n(r_2)-V_n(r_3)$. With the values of 2.1, (1.4) gives the limits $2(r_2^2-r_3^2)$ and $-2C(r_2^{-2}-r_3^{-2})$ for $d=2$, $-\frac2A(r_2^3-r_3^3)$ and $\frac{3C}A(r_2^{-2}-r_3^{-2})$ for $d=3$. Hence $|\delta V_n/\delta U_n|$ tends for $n\to\infty$, locally uniformly in $\lambda$, to $g_\lambda^{-2}$, where $g_\lambda$ is given by (4.1) with $r_2(\lambda),r_3(\lambda),C_\lambda$; and $g_{\lambda_k}\to g$. Together with (N2)–(N4) this gives for all large $k$, with bounds independent of $k$,
$$|\delta U_n|\gtrsim1\ (n=1,\ n\geq3),\qquad |U_n(r_j)|+|V_n(r_j)|\lesssim1,\qquad|D_2(r_2)-D_2(r_3)|\gtrsim1,\qquad|\delta V_n/\delta U_n|\le g'^{-2}\ \ (n\ge n(g'))\tag{4.4}$$
for every fixed $g'<g$, with $n(g')$ independent of $k$.
By (N5) we can fix $r_1<t_0<t_1<t_2<t_3<\min(r_2,g)$ with $t_1=t_0^{1/4}t_3^{3/4}$.

Let $x_n^{(i)}\in\mathcal H_n$ be the deviation of the response of $E_i$ from that of $E_i^0$: $x_n^{(i)}=Q_n^{(i)}$, except $x_0^{(0)}=Q_0^{(0)}-A_\lambda$ ($d=3$), $x_0^{(0)}=P_0^{(0)}+A_\lambda$, $x_0^{(1)}=P_0^{(1)}$ ($d=2$), and $x_1^{(1)}=Q_1^{(1)}-C_\lambda\cos\theta$. For $t>r_1$ put $|x|_t=\sup_{n,i}t^{-n}|x_n^{(i)}|$. Since $e_i:=E_i-E_i^0\to0$ uniformly on $|x|=t_0$, $|x|_{t_0}\to0$. By Step 0, $x_1^{(0)}=0$.

### 4.5 Step 2: compatibility maps
Let $s\in\{r_2,r_3\}$, $\sigma>0$ small, and let $\mathcal Z$ be the space of bounded holomorphic functions on $\mathcal U=\{z\in\mathbb C^d:\operatorname{dist}(z,\{|x|=s\})<\sigma\}$ with the sup norm. For small $h\in C^{2,\alpha}(S^{d-1};\mathbb C)$ let $\Theta_h(y)=y+\chi(|y|)h(y/|y|)\,y/|y|$ on $\overline{B_s}$, $\chi$ a cut-off, $\chi=1$ near $s$ and $\chi=0$ near $0$. For real $h$ it maps $B_s$ onto $D_h=\{\rho<s+h(\omega)\}$.
The problem $(\Delta+1)v=0$ in $D_h$, $v=E$ on $\partial D_h$ becomes $L_hw+w=0$ in $B_s$, $w=E\circ\Theta_h$ on $\partial B_s$ for $w=v\circ\Theta_h$. The coefficients of $L_h$ are analytic in $(h,\partial h,\partial^2h)$, so the problem makes sense for complex $h$. $L_h-\Delta$ is small from $C^{2,\alpha}$ to $C^{0,\alpha}$, and $\Delta+1$ with Dirichlet data is an isomorphism because $b_n(s)\ne0$ for all $n$. So $w$ is an analytic function of $(E,h)\in\mathcal Z\times C^{2,\alpha}$, linear in $E$. Put
$$\mathcal N(E,h)=\big[(\nabla E)\circ\Theta_h-\lambda(D\Theta_h)^{-T}\nabla w\big]\cdot(D\Theta_h)^{-T}\tfrac{y}{|y|}\Big|_{|y|=s},\qquad\mathcal N:\mathcal Z\times\{\|h\|_{C^{2,\alpha}}<c\}\to C^{1,\alpha}(S^{d-1};\mathbb C).$$
$\mathcal N$ is analytic, linear in $E$, and equivariant under rotations. For real $h$, $\mathcal N(E,h)=0$ if and only if $D_h$ solves the transmission problem with exterior field $E$.

*Linear parts.* For a field $e$ with order-$n$ part $e_n(\rho)Y$ put $\hat q_n[e]=-\frac{s^{n+p+1}}{\mu_n}\big(e_n'(s)-\frac{\lambda d_n}se_n(s)\big)Y$. Then $\mathcal N(e,0)$ has the order-$n$ part $-\frac{\mu_n}{s^{n+p+1}}\hat q_n[e]$, and
$$\hat q_n[P\rho^n+Q\rho^{-(n+p)}]=Q-D_nP.$$
By (1.3), $\partial_h\mathcal N(E_0^0,0)$ multiplies $\mathcal H_n$ by $\frac{\mu_n}{s^{n+p+1}}G_n=\lambda F-\eta\frac{Y_0}{s^2}d_n$, i.e. $\partial_h\mathcal N(E_0^0,0)\kappa=\lambda F\kappa-\eta\frac{Y_0}s\Lambda_s\kappa$; and the order-$n$ part of $\partial_h\mathcal N(E_1^0,0)\kappa$ is $\frac{\mu_n}{s^{n+p+1}}\big[K_n^-\Pi_n(\cos\theta\,\kappa_{n-1})+K_n^+\Pi_n(\cos\theta\,\kappa_{n+1})\big]$.
$\Lambda_s$ is a first-order elliptic operator, $\eta Y_0\neq0$ and $G_n(s)\neq0$ for all $n$. So $\partial_h\mathcal N(E_0^0,0):C^{2,\alpha}\to C^{1,\alpha}$ is an isomorphism. By the analytic implicit function theorem there is an analytic map $\mathcal S$ from $\{\|E-E_0^0\|_{\mathcal Z}<c_0\}$ to $C^{2,\alpha}$ such that for small $h$: $\mathcal N(E,h)=0\iff h=\mathcal S(E)$.

By continuity of $d_n,\mu_n,G_n$ in $(\lambda,s)$ and the locally uniform limits (1.4), $c$, $c_0$ and all constants in 4.5–4.7 can be chosen uniformly for $\lambda$ near $\lambda_*$ and $s$ near the radii $r_2,r_3$ of $\lambda_*$, i.e. independently of $k$.
For $s=r_j$, $j=2,3$, the boundary of $D_j$ is $\{(s+h_j)\omega\}$ with $h_j\to0$ in $C^{2,\alpha}$, and $E_0,E_1\in\mathcal Z$ because their expansions converge for $|x|>r_1+o(1)$. So $h_j=\mathcal S(E_0)$ and $\mathcal N(E_1,\mathcal S(E_0))=0$. Since $\mathcal N(E_1^0,0)=0$ and $\mathcal S(E_0^0+e_0)=\kappa+O(\|e_0\|^2_{\mathcal Z})$ with $\kappa_n=\hat q_n[e_0]/G_n$, this reads
$$0=\mathcal N(e_1,0)+\partial_h\mathcal N(E_1^0,0)\kappa+\mathcal R_s,\qquad\|\mathcal R_s\|_{C^{1,\alpha}}\lesssim\|E_1^0\|_{\mathcal Z}\|e_0\|_{\mathcal Z}^2+\|e_0\|_{\mathcal Z}\|e_1\|_{\mathcal Z},\tag{4.5}$$
$$\mathcal R_s=\mathcal N(E_1^0,\mathcal S(E_0^0+e_0))-\partial_h\mathcal N(E_1^0,0)\kappa+\mathcal N(e_1,\mathcal S(E_0^0+e_0))-\mathcal N(e_1,0).$$

**Lemma 4.2 (the remainder is analytic in the angle).** For $\tau>0$ let $\mathcal G_\tau$ be the set of complex rotations $e^{i\tau'L}$, $|\tau'|\le\tau$, $L$ a unit generator (rotation in a 2-plane with angular speed 1), and let $\mathcal E=\max_i\sup_{g\in\mathcal G_\tau}\|e_i\circ g\|_{\mathcal Z}$. If $\mathcal E\le c_0$, then $|\Pi_n\mathcal R_s|\lesssim(n+1)^{1/2}e^{-n\tau}\mathcal E^2$.

*Proof.* Fix $L$. For real $t$, equivariance and $E_0^0\circ e^{tL}=E_0^0$ give $\mathcal R_s\circ e^{tL}=\Phi(t)$, where $\Phi(t)$ is the expression $\mathcal R_s$ with $e_i$ replaced by $e_i\circ e^{tL}$ and $E_1^0$ by $E_1^0\circ e^{tL}$. $\Phi$ extends holomorphically to $|\operatorname{Im}t|<\tau$ with values in $C^{1,\alpha}(S^{d-1};\mathbb C)$, and $\|\Phi\|\lesssim\mathcal E^2$ there; $\mathcal N$ is linear in its first argument, so $E_1^0\circ e^{tL}$ has to be bounded only.
For real $t$, $\Pi_n\Phi(t)=(\Pi_n\mathcal R_s)\circ e^{tL}$. Both sides are holomorphic, so this holds for $|\operatorname{Im}t|<\tau$. Hence $f=\Pi_n\mathcal R_s\in\mathcal H_n$ satisfies $|f\circ e^{i\tau'L}|\lesssim\mathcal E^2$ for all $L$ and $|\tau'|<\tau$. On $\mathcal H_n$ the map $f\mapsto f\circ e^{i\tau'L}$ is $\exp(\tau'\hat L)$ with $\hat L$ self-adjoint and with eigenvalues $-n,\dots,n$ ($d=2$: $\pm n$). So $|f\circ e^{i\tau'L}|^2=\langle\exp(2\tau'\hat L)f,f\rangle$. The average of $\exp(2\tau'\hat L)$ over all unit generators commutes with rotations. By Schur's lemma it is a multiple of the identity on $\mathcal H_n$ ($d=2$: average over $\pm L$), and the trace shows that the multiple is $\frac1{2n+1}\sum_{|m|\le n}e^{2m\tau'}$ ($d=3$), $\cosh2n\tau'$ ($d=2$). Both are $\ge\frac{e^{2n\tau'}}{2n+1}$. Let $\tau'\to\tau$. ∎

**Lemma 4.3 (size of $\mathcal E$).** For $\tau=\log(s/t_2)$ and $\sigma$ small enough, $\mathcal E\lesssim|x|_{t_1}+\varpi$.

*Proof.* $e_i=\sum_n[p_n\dot P_n^{(i)}+q_nx_n^{(i)}]+\mathsf s_i$ (for $d=2$, $n=0$ the response term is $p_0x_0^{(i)}$), where $\mathsf s_i$, of order $n=i$ only, comes from replacing the static radial functions in $E_i^0$ by $p_i,q_i$; $|\mathsf s_i|+|\nabla\mathsf s_i|\lesssim\varepsilon^2$ ($d=3$), $\lesssim\varepsilon^2|\log\varepsilon|$ ($d=2$), also at complex points.
Let $z\in\mathcal U$, $g\in\mathcal G_\tau$. Then $(gz)\cdot(gz)=z\cdot z=:\rho^2$ is close to $s^2$. The vector $gz/\rho\in\mathbb C^d$ has bilinear square $1$, so $gz/\rho=\cosh(M)u+i\sinh(M)v$ with orthonormal $u,v\in\mathbb R^d$ and $\cosh2M=|gz|^2/|z\cdot z|$; that is, $gz/\rho=e^{iML}u$ with the unit generator $L$ for which $Lu=v$. For real $z$, $|gz|^2\le\cosh(2\tau)|z|^2$, so $M\le\tau$; by continuity $M\le\tau+o_\sigma(1)$ on $\mathcal U$, where $o_\sigma(1)\to0$ as $\sigma\to0$.
For $f\in\mathcal H_n$, $|f(e^{iML}u)|\lesssim(n+1)^{1/2}|f\circ e^{iML}|\le(n+1)^{1/2}e^{nM}|f|$. Also $|q_n(\rho)|\lesssim\big((1+o_\sigma(1))/s\big)^n$. So
$$|(q_nx_n)\circ g|\lesssim(n+1)^{1/2}\Big(\frac{1+o_\sigma(1)}{t_2}\Big)^n|x_n|\le(n+1)^{1/2}\Big(\frac{(1+o_\sigma(1))t_1}{t_2}\Big)^n|x|_{t_1},$$
which is summable for small $\sigma$. The terms $p_n\dot P_n$ are treated in the same way with (4.2), $T$ large. ∎

### 4.6 Step 3: $|x|_{t_3}=O(\varpi)$
Multiply the order-$n$ part of (4.5) by $-s^{n+p+1}/\mu_n$, $s=r_j$. For the fields $e_i$,
$$\hat q_n[e_i]=\Big(1+O\big(\tfrac{\varepsilon^2|\log\varepsilon|}{n+1}\big)\Big)x_n^{(i)}-\big(D_n(r_j)+O(\varepsilon^2r_j^{2n})\big)\dot P_n^{(i)}+(\text{contribution }O(\varpi)\text{ of }\mathsf s_i\text{, only for }n=i),$$
and $r_j^{2n}|\dot P_n^{(i)}|\lesssim\varpi t_2^n$ by (4.2) with $T$ large. By Lemmas 4.2, 4.3 and $e^{-n\tau}s^n=t_2^n$, for $n\ge0$ and $j=2,3$,
$$x_n^{(1)}-U_n(r_j)\Pi_n(\cos\theta\,x_{n-1}^{(0)})-V_n(r_j)\Pi_n(\cos\theta\,x_{n+1}^{(0)})=f_{n,j},\tag{4.6}$$
$$|f_{n,j}|\lesssim(n+1)^{1/2}t_2^n(\varpi+|x|_{t_1}^2)+(n+1)^{-1}t_3^n\,\varepsilon^2|\log\varepsilon|\,|x|_{t_3}$$
(no $U$-term for $n=0$). Subtract the equations for $j=2$ and $j=3$, and decompose into azimuthal components ($d=3$: $Y_{nm}$ with fixed $m$; $d=2$: $e^{in\theta}$, $n\ge0$, and $e^{-in\theta}$, $n\geq0$). Multiplication by $\cos\theta$ has the matrix elements $a_n=\big(\frac{n^2-m^2}{4n^2-1}\big)^{1/2}$ between the orders $n-1$ and $n$ ($d=2$: $a_n=\frac12$). For the components,
$$a_n\,\delta U_n\,x_{n-1}^{(0)}+a_{n+1}\,\delta V_n\,x_{n+1}^{(0)}=f_{n,3}-f_{n,2}.\tag{4.7}$$
For $n-1\ge|m|$ we have $a_n\ge(2n+1)^{-1/2}$, and $a_{n+1}/a_n\le(\frac{j+1}j)^{1/2}$ with $j=n-|m|\ge1$; so the products of $K$ of these quotients along $n,n+2,n+4,\dots$ are $\le(1+2K)^{1/2}$.
For $n=1$ and for $n\ge3$ solve (4.7) for $x_{n-1}^{(0)}$ and iterate upwards in $n\to n+2\to n+4\to\dots$. By (4.4) and $t_3<g$ there are $\gamma<t_3^{-2}$ and $n_*$, independent of $k$, with $|\delta V_n/\delta U_n|\le\gamma$ for all $n\geq n_*$, while $|x_{n+1}^{(0)}|\le|x|_{t_3}t_3^{n+1}$ and $|x|_{t_3}\le|x|_{t_0}<\infty$. So the remainder of the iteration tends to $0$, and summation gives, for all $l=n-1\geq0$ with $l\neq1$,
$$|x_l^{(0)}|\lesssim t_3^l\big(\varpi+|x|_{t_1}^2+\varepsilon^2|\log\varepsilon|\,|x|_{t_3}\big);\qquad x_1^{(0)}=0.$$
Then (4.6) with $j=2$ gives the same bound for $x_n^{(1)}$, $n\geq0$. So $|x|_{t_3}\lesssim\varpi+|x|_{t_1}^2+o(1)|x|_{t_3}$. By the choice of $t_1$, $|x|_{t_1}\le|x|_{t_0}^{1/4}|x|_{t_3}^{3/4}$, hence $|x|_{t_1}^2\le(|x|_{t_0}|x|_{t_3})^{1/2}|x|_{t_3}=o(1)|x|_{t_3}$. Therefore
$$|x|_{t_3}\lesssim\varpi,\qquad|x|_{t_1}^2=o(\varpi).$$

### 4.7 Step 4: contradiction in order 2
Consider zonal components. For even $n\ge4$ the right side of (4.7) is $o(\varpi)\big[(n+1)^{1/2}t_2^n+(n+1)^{-1}t_3^n\big]$: the quadratic terms are $O(\varpi^2+|x|_{t_1}^2)=o(\varpi)$; the corrections are $\varepsilon^2|\log\varepsilon|\,O(\varpi)=o(\varpi)$; $\mathsf s_0,\mathsf s_1$ do not contribute; and only the data $P_n^{(1)}$ ($n\geq4$ even) and $P_{n\pm1}^{(0)}$ (odd order) enter, which are $o(\varpi)T^{-n}$ by (4.3). The iteration of Step 3, started at $n=4$, uses only $n=4,6,8,\dots$ and gives $x_3^{(0)}=o(\varpi)$ (zonal part).
Now take $n=2$ in (4.5), zonal part, for $j=2,3$. With $x_1^{(0)}=0$, $x_3^{(0)}=o(\varpi)$ and $P_1^{(0)},P_3^{(0)}=o(\varpi)$ (zonal parts) we get $x_2^{(1)}-D_2(r_j)P_2^{(1)}=o(\varpi)$ for $j=2,3$. Subtracting and using (4.2),
$$\big(D_2(r_2)-D_2(r_3)\big)(\kappa_*+o(1))\,\varpi Z_2=o(\varpi).$$
By (4.4) and $\kappa_*\ne0$ (for $d=3$, $\kappa_*=A/3$ and $A<0$) this is false for large $k$. ∎

*Remark.* For $C>0$ the two equations of the outer pair $(D_2,D_3)$ are already overdetermined once the common field exists slightly inside $D_2$; this is the only role of $D_1$. (Not used: in the regime $C=-M<-R^d$ of [WY] the corresponding growth constant is smaller than the inner radius. Then the iteration of Step 3 is not available, $x_3^{(0)}$ need not be small, and it absorbs the forcing in order 2.)
Numerical illustration, not part of the proof: near the smallest matched triples, for small $\varepsilon$ and moderate truncation orders, the smallest residual that we found for three domains is close to that of the linearized equations, which is of the order of $\varpi$ (Section 10).

---

## 5. Matched triples of balls

This section has two independent parts. Lemma 5.3 (analytic) shows that there are only finitely many matched triples with bounded radii, so matched triples exist only for countably many $\lambda$. Proposition 5.1 (computer-assisted) verifies the hypotheses of Theorem 4.1 for all matched triples whose radii are below $z_{16}$; it is needed only for domains near such triples (last sentence of Theorem A(a), and Theorem A(b) if $\mathcal R$ contains $\lambda\in\Lambda_3$).

Let $z_1<z_2<\dots$ be the positive zeros of $b_1$, $z_0=0$. ($z_{16}=51.0435\ldots$ for $d=2$, $z_{16}=51.8169\ldots$ for $d=3$.)

**Proposition 5.1 (computer-assisted).** Let $0<\lambda<1$ and let $r_1<r_2<r_3<z_{16}$ be a matched triple for $\lambda$. Then $b_n(r_j)\neq0$, $\mu_n(r_j)\neq0$ and $G_n(r_j)\neq0$ for all $n\ge0$ and $j=1,2,3$ (in particular the three radii are regular), and (N3), (N4), (N5) hold.

### 5.1 Two equations in two unknowns
Let $r_1<r_2<r_3$ be a matched triple with parameters $(A,C)$. By Theorem C, $0<\lambda<1$ and $C>0$. By Lemma 2.3(ii), $b_1(r_j)\neq0$ and $\lambda d_1(r_j)=w(r_j)$ with $w(s)=w(s;C)=\frac{d\,s^d}{s^d+C}-(d-1)$. In every interval $(z_{m-1},z_m)$ the function $\lambda d_1-w$ has negative derivative (Lemma 2.2, and $w'>0$), with limit $+\infty$ ($m\geq2$) or $\lambda+d-1>0$ ($m=1$) at the left end and $-\infty$ at the right end. So for all $\lambda,C>0$ there is exactly one $\sigma_m=\sigma_m(\lambda,C)$ in $(z_{m-1},z_m)$ with $\lambda d_1(\sigma_m)=w(\sigma_m)$; it is a real-analytic function of $(\lambda,C)$, and
$$\partial_C\sigma_m=\frac{\partial_Cw}{\lambda d_1'-w'}>0,\tag{5.1}$$
because $\partial_Cw=-d\,s^d/(s^d+C)^2<0$. Hence $r_j=\sigma_{m_j}$ with $m_1<m_2<m_3$. By (2.2) and (2.4) the three values of $A$ agree if and only if
$$\Psi_{m_1}=\Psi_{m_2}=\Psi_{m_3},\qquad\Psi_m(\lambda,C):=\psi(\sigma_m^2)\ (d=2),\quad\Psi_m(\lambda,C):=H(\sigma_m)\ (d=3).\tag{5.2}$$
For each index triple $(m_1,m_2,m_3)$ these are two equations for the two unknowns $(\lambda,C)$. (For $d=3$ a solution of (5.2) with common value $H=0$ would correspond to $A=\infty$ and not to a matched triple; by Step 1 of the proof of Lemma 5.3 the common value is positive, so this does not occur.)

**Lemma 5.2 (a priori bounds).** Let $r_1<r_2<r_3$ satisfy (5.2) with $0<\lambda<1$, $C>0$ and branch numbers $m_1<m_2<m_3$.

* (i) $d=2$: $\lambda^2z_{m_2-1}^2<2(1+\lambda)$ and $C<r_1^2\frac{1+\lambda}{1-\lambda}$; $\;d=3$: $\lambda^2z_{m_2-1}^2<3(1+2\lambda)$ and $C<r_1^3\frac{1+2\lambda}{2(1-\lambda)}$. Here $r_1<z_{m_1}$. In particular $\lambda<0.4435$ ($d=2$), $\lambda<0.5618$ ($d=3$).
* (ii) $d=2$: $\lambda>0.63/r_3$; $\;d=3$: $\lambda>1/r_3$ or $\lambda^2>0.708\,(1-\lambda)\big(1-(z_{m_1}/z_{m_1+1})^3\big)/r_3^2$.
* (iii) If $m_1=1$ and $r_3<z_{16}$, then $C>0.3$.

*Proof.* Put $\mu_j=\mu_1(r_j)=\frac{d\,r_j^d}{r_j^d+C}\in(0,d)$, $x_j=r_j^2$. Subtracting two of the equations (5.2) gives for $i<j$
$$d=2:\ \mu_i\mu_j=2(1-\lambda)+\lambda^2\frac{x_ix_j}{L_{ij}},\ L_{ij}=\frac{x_j-x_i}{\log(x_j/x_i)};\qquad d=3:\ \tfrac13\mu_i\mu_j=2(1-\lambda)+\lambda^2\Lambda_{ij},\ \Lambda_{ij}=\frac{r_i^2r_j^2}{r_i^2+r_ir_j+r_j^2}.\tag{5.3}$$
(i) Take $(i,j)=(2,3)$ and use $\mu_2\mu_3<d^2$, $L_{23}<x_3$, $\Lambda_{23}>r_2^2/3$, $r_2>z_{m_2-1}$: this is the first bound. Since $m_2\ge2$, it implies the numerical bounds for $\lambda$. Take $(i,j)=(1,2)$: $\mu_1\mu_2>2(1-\lambda)$, resp. $6(1-\lambda)$, and $\mu_2<d$ give $\mu_1>1-\lambda$, resp. $2(1-\lambda)$. This is the bound for $C$.

(ii) $d=2$: $\psi$ takes the same value at $x_1<x_2<x_3$, so $\psi'$ has zeros $p_1\in(x_1,x_2)$, $p_2\in(x_2,x_3)$. By (2.5) they are roots of a cubic with positive leading and constant coefficients, so the third root is negative, and $2x_3>p_1+p_2>\frac{2+2\lambda}{\lambda^2}-2C$. With $C<x_3\frac{1+\lambda}{1-\lambda}$ this gives $\lambda^2>\frac{1-\lambda^2}{2x_3}\ge\frac{0.4016}{x_3}$.
$d=3$: with $y_j=\mu_j/3$, (5.3) reads $3y_iy_j=2(1-\lambda)+\lambda^2\Lambda_{ij}$. Hence $3y_2(y_3-y_1)=\lambda^2(\Lambda_{23}-\Lambda_{12})$. Moreover $y_3-y_1=y_3(1-y_1)(1-r_1^3/r_3^3)$, $3y_2y_3>2(1-\lambda)$ and $\Lambda_{23}\le\frac13r_2r_3<\frac13r_3^2$. If $\lambda\le1/r_3$, then $\lambda^2\Lambda_{12}\le\frac13$, so $y_1^2<y_1y_2\le\frac79$ and $1-y_1>0.118$. So $\frac13\lambda^2r_3^2>2(1-\lambda)\,0.118\,(1-r_1^3/r_3^3)$. Finally $r_1/r_3<z_{m_1}/z_{m_1+1}$, because $r_3>z_{m_3-1}\ge z_{m_1+1}$.

(iii) Suppose $C\le0.3$. Then $b_1>0$ on $(0,r_1]$ and $d_1(r_1)=1-u_1$, $u_1=r_1b_2(r_1)/b_1(r_1)>0$. Note $r_3>z_2$.
$d=2$: $\mu_1<1+\lambda$ gives $C>x_1\frac{1-\lambda}{1+\lambda}$, so $x_1<0.779$ and $u_1<x_1/3.84<0.205$. (5.3) for $(1,3)$ with $\mu_1=1+\lambda-\lambda u_1$ and $\mu_3\ge2(1-C/x_3)$ gives
$$4\le2u_1+\frac{2(1+\lambda)C}{\lambda x_3}+\frac{\lambda x_1\log(x_3/x_1)}{1-x_1/x_3}.$$
By (ii), $\lambda x_3>0.63\,z_2$, so the second term is $<0.20$. The third is $<2.86$ because $x_1\log(x_3/x_1)$ increases in $x_1<x_3/e$ and $x_3<z_{16}^2<2606$. The sum is $<3.5$: a contradiction.
$d=3$: $\mu_1<2+\lambda$ gives $C>r_1^3\frac{1-\lambda}{2+\lambda}$, so $r_1^3<1.76$, $r_1^2<1.46$, $u_1<r_1^2/4.7<0.32$. (5.3) for $(1,3)$ with $\mu_1=2+\lambda-\lambda u_1$, $\mu_3/3\geq1-C/r_3^3$, $\Lambda_{13}\le r_1^2$ gives $3\le u_1+\frac{(2+\lambda)C}{\lambda r_3^3}+\lambda r_1^2<0.32+0.05+0.83$, a contradiction. Here $\lambda\ge0.33/r_3$ was used: since $z_m/z_{m+1}$ increases for $m\le15$, the second alternative of (ii) with $\lambda\leq1/r_3<0.13$ gives $\lambda r_3>\sqrt{0.87\cdot0.708\,(1-(z_{14}/z_{15})^3)}>0.33$. ∎ (Constants: `code/check_lemma52.py`; identities: `code/check_T3.py`.)

### 5.2 Matched triples are isolated
**Lemma 5.3.** For every index triple $m_1<m_2<m_3$ there are only finitely many $(\lambda,C)\in(0,1)\times(0,\infty)$ that satisfy (5.2). Hence for every $S>1$ there are only finitely many matched triples $(\lambda;r_1,r_2,r_3)$ with $r_3\le S$. In particular the set $\Lambda_3$ of all $\lambda\in(0,1)$ for which a matched triple exists is countable, and the set $\Lambda_3(S)$ of all $\lambda$ that have a matched triple with radii in $[1/S,S]$ is finite. Moreover $\Lambda_3\subset(0,0.4435)$ for $d=2$ and $\Lambda_3\subset(0,0.5618)$ for $d=3$.

*Proof.* Let $Z\subset(0,1)\times(0,\infty)$ be the set of solutions of (5.2) for the given index triple.

*Step 1: on $Z$, $\partial_C\Psi_{m_2}\neq\partial_C\Psi_{m_3}$.* Let $(\lambda,C)\in Z$ and $r_j=\sigma_{m_j}$.
$d=2$: By (2.5), $\psi'$ has at most two zeros on $(0,\infty)$, and $\psi'(x)>0$ for large $x$. $\psi$ takes the same value at $x_1<x_2<x_3$. So $\psi'$ has exactly one simple zero in each of $(x_1,x_2)$ and $(x_2,x_3)$, and $\psi'(x_2)<0<\psi'(x_3)$. The explicit $C$-derivative of $\psi(x)$ is $\psi_C(x)=-\frac{2}{\lambda^2(x+C)^2}$, which increases with $x$. With (5.1),
$$\partial_C\Psi_{m_2}=\psi'(x_2)\,\partial_C(\sigma_{m_2}^2)+\psi_C(x_2)<\psi_C(x_2)<\psi_C(x_3)<\psi'(x_3)\,\partial_C(\sigma_{m_3}^2)+\psi_C(x_3)=\partial_C\Psi_{m_3}.$$
$d=3$: Let $h$ be the common value of $H$ at $r_1<r_2<r_3$. The solutions of $H(s)=h$ are the positive roots of
$$h\lambda^2s^6-\lambda^2s^5+(h\lambda^2C+1+2\lambda)s^3-\lambda^2Cs^2-2(1-\lambda)C=\lambda^2s^3(s^3+C)(h-H(s)).$$
For $h\leq0$ there are at most two sign changes of the coefficients, so $h>0$; then there are at most three, so $r_1,r_2,r_3$ are simple roots and there are no others. As $H\to+\infty$ for $s\to0$, we get $H'(r_1)<0<H'(r_2)$ and $H'(r_3)<0$. The explicit $C$-derivative is $H_C(s)=\frac3{\lambda^2(s^3+C)^2}$, which decreases with $s$. So
$$\partial_C\Psi_{m_2}=H'(r_2)\,\partial_C\sigma_{m_2}+H_C(r_2)>H_C(r_2)>H_C(r_3)>H'(r_3)\,\partial_C\sigma_{m_3}+H_C(r_3)=\partial_C\Psi_{m_3}.$$

*Step 2: $Z$ is compact.* By Lemma 5.2, on $Z$ the number $\lambda$ lies in a compact subset of $(0,1)$ and $C$ is bounded (all $r_j<z_{m_3}$). $Z$ is closed in $(0,1)\times(0,\infty)$ because the $\Psi_m$ are continuous. Suppose that there are points of $Z$ with $C\to0$, $\lambda\to\lambda_*\in(0,1)$, $r_j\to\bar r_j\in[z_{m_j-1},z_{m_j}]$.
If $\bar r_1=0$ (so $m_1=1$), then $\mu_1(r_1)=d-1+\lambda d_1(r_1)\to d-1+\lambda_*$, while $\mu_1(r_3)\to d$, and (5.3) for $(1,3)$ gives $\mu_1(r_1)\to1-\lambda_*$ ($d=2$), resp. $2(1-\lambda_*)$ ($d=3$). Both are impossible for $\lambda_*>0$. So $\bar r_j>0$ for all $j$. Then $w(r_j)\to1$, so $d_1(r_j)$ stays bounded, $\bar r_j$ is not a zero of $b_1$, and $\bar r_1<\bar r_2<\bar r_3$. In the limit $\psi$, resp. $H$, with $\lambda=\lambda_*$ and $C=0$ takes the same value at three points. But for $C=0$, $\psi=\frac12\log x+\frac{1+\lambda}{\lambda^2x}$ and $H=\frac1s-\frac{1+2\lambda}{\lambda^2s^3}$ have exactly one critical point: a contradiction. So $C$ is bounded from below on $Z$, and $Z$ is compact.

*Step 3: $Z$ is finite.* Let $P=(\lambda_P,C_P)\in Z$. By Step 1 and the implicit function theorem, near $P$ the set $\{\Psi_{m_2}=\Psi_{m_3}\}$ is the graph $C=c(\lambda)$ of a real-analytic function on an interval around $\lambda_P$. Let $f(\lambda)=(\Psi_{m_1}-\Psi_{m_2})(\lambda,c(\lambda))$. If $f\not\equiv0$, then $P$ is an isolated point of $Z$. If $f\equiv0$, then the whole graph near $P$ belongs to $Z$. Let $Z'$ be the set of non-isolated points of $Z$. It is compact. If it were not empty, it would contain a point $P$ with maximal $\lambda_P$. But then $f\equiv0$, and the points of the graph with $\lambda>\lambda_P$ also belong to $Z'$: a contradiction. So $Z'=\emptyset$, and the compact set $Z$ is finite.

By 5.1 a matched triple is determined by its index triple and $(\lambda,C)$. If $r_3\le S$, then $z_{m_3-1}<S$, which holds for finitely many index triples only. So there are finitely many matched triples with $r_3\le S$, and $\Lambda_3(S)$ is finite. There are countably many index triples, so $\Lambda_3$ is countable. The inclusions are Lemma 5.2(i). ∎ (Numerical test of Step 1 on all $2\times560$ triples with $m_3\le16$, no violation: `code/check_lemma53_all.py`; symbolic check of the formulas: `code/check_lemma53.py`.)

*Remark.* Step 1 also shows that (N3) holds for $n=1$ at every matched triple: $\partial_C\Psi_{m}$ is $-1/U_1$ ($d=2$), $1/(A^2U_1)$ ($d=3$) at the radius $\sigma_m$, because $A'=\mp G_0$, $C'=K_1^-$.

### 5.3 The certificate for Proposition 5.1
By 5.1 we have to treat $\binom{16}3=560$ index triples $m_1<m_2<m_3\le16$. `code/cert_triples.py` works with ball arithmetic (Arb through `python-flint`, 90 bits). Floating point numbers are used only as centres and radii of balls (every such number is an exact dyadic rational for Arb, and what is claimed about the ball is then verified in ball arithmetic), as corners of boxes (neighbouring boxes overlap or share the same corner), as guesses, and for the ends of the parameter range in step 2, where the bounds of Lemma 5.2 are enlarged by the safety factors $0.95$ and $1.0001$. (For $d=3$ the program omits the factor $(1-\lambda)^{1/2}$ in the second alternative of Lemma 5.2(ii). The resulting lower end of the $\lambda$-range is below $0.007$, and for $\lambda<0.007$ this factor is $>0.996$; so the safety factor $0.95$ covers the omission.)

1. *Zeros of $b_1$.* Each $z_m$, $m\leq16$, is enclosed within $10^{-9}$ by a sign change; $b_1'\neq0$ within $0.011$ of it; and between these neighbourhoods $b_1\neq0$ is proved by steps of length $0.9|b_1(t)|$, using $|b_1'|\le1$.
2. *Covering.* For each index triple the parameter set of Lemma 5.2 (with $r_1<z_{m_1}$, $r_3<z_{16}$, $z_{m_1}/z_{m_1+1}\le z_{14}/z_{15}$) is covered by boxes in the $(\lambda,C)$-plane.
3. *Branches on a box.* At the centre of the box $\sigma_m$ is enclosed by a sign change of $b_1(s)(s^d+C)(\lambda d_1(s)-w(s))$. On the box it is enclosed by the mean value theorem: $\partial_\lambda\sigma_m=-d_1/J$, $\partial_C\sigma_m=\partial_Cw/J$ with $J=\lambda d_1'-w'<0$, where $s\,d_1'=d-1-s^2-p\,d_1-d_1^2$ and $\lambda d_1$ is replaced by $w$; so these are algebraic functions of $(\sigma_m,\lambda,C)$.
4. *Exclusion.* $\Psi_{m_i}-\Psi_{m_j}$ is enclosed by its value at the centre plus the gradient over the box. If one of the three differences does not contain $0$, the box contains no matched triple. Otherwise it is bisected until it is small (half-widths below $3\cdot10^{-7}$ in $\lambda$, $3\cdot10^{-6}(1+C)$ in $C$).
5. *Verification on the remaining boxes*, for all $(\lambda,C)$ in the box at once. $F,Y_0,X,Y_1$ are algebraic in $(s,\lambda,C)$. $d_n=n-u_n$ is computed downwards from $u_n=s^2/(2n+d-u_{n+1})$, starting from $0<u_N\le2s^2/(2N+d)$ (Section 1.1), $N=612$ ($d=2$), $621$ ($d=3$). It is checked that no denominator contains $0$ (so $b_n\neq0$ for all $n$), that $\mu_n\ne0$, $G_n\neq0$ for the three radii, that $U_n(r_2)\ne U_n(r_3)$ for $n=1$ and $3\le n\leq N_0$, $N_0=N-40$, and that (N4), (N5) hold.
6. *All $n\ge N_0$ at once.* $\mu_n/n$, $G_n$ and $U_n$ (suitably normalized) are functions of $\nu=1/n$, $u_n$, $u_{n-1}$ with $0<u_n\le s^2\nu$; they are evaluated with $\nu$ as an interval variable on 48 intervals covering $[0,1/N_0]$.

If a box can neither be excluded nor verified at the smallest size, the program reports a failure.

**Result.** For each $d$ all 560 index triples were decided, and no box was left undecided (1,830,162 boxes for $d=2$, 8,523,410 for $d=3$). For every index triple the boxes that could not be excluded (at most 19) form one small cluster (extent at most $1.1\cdot10^{-4}$ in $\lambda$ and in $C/(1+C)$), and all conditions were verified on them. Hence (N1)–(N5) and $G_n(r_1)\ne0$ hold for every matched triple with $r_3<z_{16}$. (Whether every cluster contains exactly one matched triple does not matter here; a floating-point search finds exactly one.)

The table lists the extreme values over all 560 index triples (relative gap of $a,b$: $|a-b|/(|a|+|b|)$).

| quantity | $d=2$ | $d=3$ |
|---|---|---|
| smallest certified relative gap of $U_n(r_2),U_n(r_3)$, $n=1$, $3\le n\le N_0$ | $3.23\cdot10^{-4}$ at (6,12,13), $n=5$ | $3.67\cdot10^{-4}$ at (6,8,14), $n=26$ |
| smallest certified relative gap of $D_2(r_2),D_2(r_3)$ | 0.179 at (1,3,4) | 0.0252 at (3,5,6) |
| smallest certified $g/r_1$ | 2.68 at (14,15,16) | 4 at (14,15,16) |
| range of $\lambda$ over the matched triples | $[0.0207,\,0.2303]$ | $[0.0289,\,0.3058]$ |

The program was audited by a separate AI agent with a fresh context (not by a human referee). The auditor re-derived the formulas, reproduced all $2\times560$ triples with an independent solver, wrote a second rigorous Arb program with a different method, which finds exactly one matched triple for each index triple and confirms all conditions there, and checked that artificially introduced violations are detected (`reviews/cert_review.md`). The auditor's correction (a rounding gap in step 3) is included in the version used here. ∎

---

## 6. No near-spherical triple for large $q$: regular radii (proof of Theorem A(b)); bounded $q$

*Proof of Theorem A(b).* Rescale by $k\sqrt q$ and rotate the incident direction to $e_1$. Suppose that the claim fails for the compact set $\mathcal R$. Then there are $\varepsilon_k\to0$, $\lambda_k>0$, and for every $k$ three pairwise different domains $D_1^k,D_2^k,D_3^k$ with the same far field, $\frac1k$-close to spheres of radius $s_j^k$ and centre $a_j^k$, with $(\lambda_k,s_j^k)\in\mathcal R$. For a subsequence, $\lambda_k\to\lambda_*$ and $s_j^k\to s_j$ with $(\lambda_*,s_j)\in\mathcal R$. So $s_j$ is regular for $\lambda_*$, and either $\lambda_k=1$ for all $k$ or $\lambda_*\neq1$.

*Common centre and common parameters.* Lemma 3.2 applies to each pair $D_i^k,D_j^k$. So the common far field is not zero, $a_i^k-a_j^k\to0$, and $A(s_i)=A(s_j)=:A$, $C(s_i)=C(s_j)=:C$ (for $\lambda_*$). Translate the three domains by $-a_1^k$. This multiplies the total field by a constant of modulus 1, so the three far fields still agree, and now $a_1^k=0$, $a_j^k\to0$. All $s_j$ are compatible with $(A,C)$ for $\lambda_*$.

*Two equal radii.* Suppose $s_i=s_j=:s$ for some $i\neq j$. The boundaries of $D_i^k$ and $D_j^k$ are $C^{2,\alpha}$-small graphs over spheres whose centres tend to $0$ and whose radii tend to $s$, so they are $C^{2,\alpha}$-small graphs over $|x|=s$. By Lemma 3.3, $D_i^k=D_j^k$ for large $k$: a contradiction.

*Three different radii.* Order them: $s_1<s_2<s_3$. They are a matched triple for $\lambda_*$, and $(\lambda_*,s_j)\in\mathcal R$ for $j=1,2,3$. So $s_3\le51<z_{16}$ by the assumption on $\mathcal R$. By Theorem C, $\lambda_*<1$ and $C>0$. By Proposition 5.1 the matched triple satisfies (N1)–(N5) of Theorem 4.1, and by Theorem 4.1 the three domains cannot have the same far field for all large $k$: a contradiction. ∎

If $\mathcal R$ contains no pair with $\lambda\in\Lambda_3$, the last step is empty, and Theorem 4.1 and Proposition 5.1 are not used. Theorem A(a) is proved in Section 7.2; there only one of the three radii has to be non-resonant.

**What prevents an unconditional statement.**

1. If all three radii are close to resonant values, the static limits of the fields are not determined by two numbers $(A,C)$: near a zero of $\mu_n(s)$ the limit can contain the decaying multipoles of order $n$. For all $\lambda$ and $n\geq1$ there are infinitely many radii with $\mu_n(s)=0$ (one between any two consecutive zeros of $b_n$, because $d_n$ runs from $+\infty$ to $-\infty$ there), and balls with these radii share all static fields $\rho^{-(n+p)}Y$, $Y\in\mathcal H_n$; so there is no analogue of Theorem C for such limits. (For $d=3$, near a zero of $b_1$, $E_0$ tends to a constant outside, and its variation (3.4) loses one order.) At radii violating $(I_s)$ the linearization at one sphere has a kernel (for given bounds on the radii this concerns finitely many pairs $(\lambda,s)$, Lemma 3.5). The compactness argument stops in both cases. For symmetric far fields, triples with different resonant radii are treated in Section 7.6.
2. $\mathcal R$ must not contain pairs with $\lambda\neq1$ accumulating at $\lambda=1$. For example, for $\lambda_N=1+s^2/(d_0(s)d_N(s))\to1$ we have $G_N(s)=0$; zeros of $G_n$ move to orders $n\to\infty$, and the lower bound used in Lemma 3.3 is lost.
3. For $\lambda\in\Lambda_3$ and radii beyond the range of Proposition 5.1 we have no proof that (N1)–(N5) hold for every matched triple. (N1)–(N4) are countably many conditions of the form "two explicit numbers are different", (N5) is an inequality between two explicit numbers. For a given larger bound on the radii they could be verified, if they hold, with the same method; the constants of Lemma 5.2(iii) and the program would have to be adapted. By Lemma 5.3 this concerns finitely many matched triples for every bound on the radii.

### 6.1 Bounded $q$
Theorem A concerns $q\to\infty$, where balls with *different* radii can have the same exterior fields in the limit. This is what [WY] use. If $(q,\lambda)$ stays in a compact subset of $(0,\infty)^2$ that does not contain $(1,1)$, this does not happen, and at regular parameters even two near-spherical domains do not share a far field:

**Proposition 6.1.** (a) Let $\varepsilon,\lambda>0$, $(\varepsilon,\lambda)\neq(1,1)$. If two balls $B_s(a)$, $B_{s'}(a')$ have the same far field for (1.1), then $a=a'$ and $s=s'$.
(b) Let $\mathcal Q\subset(0,\infty)^2$ be a compact set of pairs $(q,\lambda)$ with $(1,1)\notin\mathcal Q$, and let $S>1$, $\eta_1>0$. There is $\delta>0$ such that the following holds for all $(q,\lambda)\in\mathcal Q$ and $k>0$: if $D_1,D_2$ have the same far field and $k\sqrt q\,D_j$ is $\delta$-close to a sphere with centre $a_j$ and radius $s_j\in[1/S,S]$, then $|a_1-a_2|<\eta_1$ and $|s_1-s_2|<\eta_1$.
(c) Let $\mathcal P\subset(0,\infty)^3$ be a compact set of triples $(q,\lambda,s)$ with $(q,\lambda)\neq(1,1)$, such that either $\lambda=1$ for all triples or $\lambda\neq1$ for all triples. Assume for every triple in $\mathcal P$ that $b_n(s)\neq0$ for all $n$, and for the total field $U$ of $B_s$ ($\varepsilon=q^{-1/2}$):

* if $\lambda=1$: $U\neq0$ on $|x|=s$;
* if $\lambda\ne1$: $\partial_\rho U^+\neq0$ on $|x|=s$, and $\kappa=0$ is the only real $\kappa\in L^2(S^{d-1})$ with
$$\int_{S^{d-1}}\kappa\,\big\{\eta\,[\partial_\rho U^+\Lambda_s\varphi+\nabla_tU\cdot\nabla_t\varphi]-(\lambda-\varepsilon^2)U\varphi\big\}\,d\omega=0\qquad\text{for all }\varphi\in C^\infty(S^{d-1}).\tag{6.1}$$

(Triples with $(q,\lambda)\neq(1,1)$ and these properties are called *regular*.) There is $\delta>0$ such that the following holds for every $k>0$: if $D_1,D_2$ have the same far field for $(k,q,\lambda)$ and $k\sqrt q\,D_j$ is $\delta$-close to a sphere of radius $s_j$ (with any centre) with $(q,\lambda,s_j)\in\mathcal P$ for $j=1,2$, then $D_1=D_2$.

*Proof.* (a) Let $h_n$ be the outgoing radial function of order $n$ ($H_n^{(1)}$ for $d=2$, $h_n^{(1)}$ for $d=3$). The order-$n$ part of the scattered field of $B_s(a)$ is a non-zero multiple (independent of $s$ and of modulus independent of $a$) of
$$\alpha_n(s)\,h_n(\varepsilon|x-a|)\times(\text{zonal harmonic of order }n\text{ about }a),\qquad\alpha_n(s)=-\frac{\lambda d_n(s)\,b_n(\varepsilon s)-\varepsilon s\,b_n'(\varepsilon s)}{\lambda d_n(s)\,h_n(\varepsilon s)-\varepsilon s\,h_n'(\varepsilon s)} $$
(for the finitely many $n$ with $b_n(s)=0$, i.e. $d_n(s)=\infty$, read $\alpha_n(s)=-b_n(\varepsilon s)/h_n(\varepsilon s)$; the denominators are not $0$ because (1.1) is uniquely solvable).
From $d_n(s)=n-\frac{s^2}{2n+d}+O(n^{-3})$, the same formula for $\varepsilon s\,b_n'(\varepsilon s)/b_n(\varepsilon s)$ with $\varepsilon s$ instead of $s$, and $\varepsilon s\,h_n'(\varepsilon s)/h_n(\varepsilon s)=-n+O(1)$ we get, as $n\to\infty$,
$$\alpha_n(s)=\Big(\frac{1-\lambda}{1+\lambda}+o(1)\Big)\frac{b_n(\varepsilon s)}{h_n(\varepsilon s)}\ \ (\lambda\ne1),\qquad \alpha_n(s)=\frac{(1-\varepsilon^2)s^2}{4n^2}\,(1+o(1))\,\frac{b_n(\varepsilon s)}{h_n(\varepsilon s)}\ \ (\lambda=1),$$
and $|b_n(\varepsilon s)/h_n(\varepsilon s)|=c_n(\varepsilon)\,s^{2n+p}(1+o(1))$ with $c_n(\varepsilon)>0$ decaying faster than exponentially. So $\alpha_n(s)\ne0$ for all large $n$, and the multipole series extends the scattered field to $\mathbb R^d\setminus\{a\}$.
Let the far fields of $B_s(a)$ and $B_{s'}(a')$ agree. The scattered fields agree near infinity, hence in $\mathbb R^d\setminus\{a,a'\}$. If $a\ne a'$, the field extends to an entire radiating solution, so it is $0$: a contradiction. So $a=a'$ and $|\alpha_n(s)|=|\alpha_n(s')|$ for all $n$. The quotient behaves like $(s/s')^{2n+p}$, up to a bounded factor that stays away from $0$; so $s=s'$. (`code/check_ball_coefficients.py`.)

(b) Otherwise there are $(q_k,\lambda_k)\to(q_*,\lambda_*)\in\mathcal Q$ and domains $D_1^k,D_2^k$ with the same far field, $\frac1k$-close (after rescaling) to spheres with centres $a_j^k$ and radii $s_j^k\to s_j$, such that $|a_1^k-a_2^k|\geq\eta_1$ or $|s_1^k-s_2^k|\ge\eta_1$. We may assume $a_1^k=0$. For $\varepsilon>0$ the solution of (1.1) depends continuously on the domain and the parameters. So the far field of $D_1^k$ tends to that of $B_{s_1}$, which is not $0$ by (a). Hence the closures of $D_1^k$ and $D_2^k$ intersect for large $k$ (otherwise the scattered field would vanish), $a_2^k$ is bounded, and for a subsequence $a_2^k\to a$. The balls $B_{s_1}$ and $B_{s_2}(a)$ have the same far field, so $a=0$ and $s_1=s_2$ by (a): a contradiction.

(c) Suppose that the claim fails. As in (b) there are $(q_k,\lambda_k)\to(q_*,\lambda_*)$ and domains $D_1^k\neq D_2^k$ with the same far field that converge, after rescaling and a common translation, to one ball $B_s$ with $(q_*,\lambda_*,s)\in\mathcal P$. Let $\kappa=h_1-h_2\neq0$ be the difference of the radial functions, $U_j$ the total field of $D_j^k$, and $E_0=\operatorname{Re}U$, $E_1=\operatorname{Im}U$ for the total field $U$ of $B_s$ at $(\varepsilon_*,\lambda_*)$. The fields $\operatorname{Re}U_j$, $\operatorname{Im}U_j$ converge to $E_0,E_1$ in $C^2$ on both sides of the interface (as in Lemma 3.1; for $\varepsilon_*>0$ the limit problem is uniquely solvable), and $U_1=U_2$ outside $D_1^k\cup D_2^k$. The proof of (3.6) uses only this; the factor $\lambda$ in the last term of $B_i$ is now $\lambda_*-\varepsilon_*^2$. Since $b_n(s)\neq0$ for all $n$, every $\varphi\in C^{2,\alpha}(S^{d-1})$ is the boundary value of $w_\psi$ with $\psi=\Lambda_s\varphi+\frac\beta s\varphi$, and $\|\psi\|_{L^2}\le c\|\varphi\|_{H^1}$, $\|\psi\|_{H^{-1}}\le c\|\varphi\|_{L^2}$, $\|\psi\|_{C^{1,\alpha}}\le c\|\varphi\|_{C^{2,\alpha}}$. So with
$$\langle T_i\kappa,\varphi\rangle:=\int\kappa\{\eta[\partial_\rho E_i^+\Lambda_s\varphi+\nabla_tE_i\cdot\nabla_t\varphi]-(\lambda_*-\varepsilon_*^2)E_i\varphi\}\,d\omega$$
we have $|\langle T_i\kappa,\varphi\rangle|\le o(1)\|\kappa\|_{L^2}\big(\|\varphi\|_{L^2}+|\eta|\|\varphi\|_{H^1}\big)+c\|\kappa\|_{L^2}^2\|\varphi\|_{C^{2,\alpha}}$ for $i=0,1$ and real $\varphi\in C^{2,\alpha}$.
*$\lambda_k=1$.* $T_i\kappa=-(1-\varepsilon_*^2)\kappa E_i$ with $\varepsilon_*\neq1$. Take $\varphi_i=-(1-\varepsilon_*^2)\kappa E_i$. Then $\sum_i\langle T_i\kappa,\varphi_i\rangle=(1-\varepsilon_*^2)^2\int\kappa^2|U|^2\geq c'\|\kappa\|^2_{L^2}$, $c'>0$, and $\|\varphi_i\|_{C^{2,\alpha}}\to0$. So $c'\|\kappa\|^2\le o(1)\|\kappa\|^2$: a contradiction.
*$\lambda_*\neq1$.* $T_i\kappa=\eta[\Lambda_s(\kappa\,\partial_\rho E_i^+)-\operatorname{div}_t(\kappa\nabla_tE_i)]-(\lambda_*-\varepsilon_*^2)\kappa E_i$ is a first-order pseudodifferential operator with principal symbol $\eta(|\xi|\,\partial_\rho E_i^+-i\,\xi\cdot\nabla_tE_i)$ ($\Lambda_s$ has the principal symbol $|\xi|$). Since $E_0,E_1$ are real, $\sum_i|\text{symbol}_i|^2\geq\eta^2|\xi|^2|\partial_\rho U^+|^2$. So the pair $(T_0,T_1)$ is overdetermined elliptic, and $\|\kappa\|_{L^2}\le c\big(\sum_i\|T_i\kappa\|_{H^{-1}}+\|\kappa\|_{H^{-1}}\big)$. By (6.1) it is injective on real functions, and by the usual compactness argument the last term can be omitted. Take $\varphi_i=(1-\Delta_\omega)^{-1}T_i\kappa$, an operator of order $-1$ applied to $\kappa$: $\|\varphi_i\|_{H^1}\le c\|\kappa\|_{L^2}$, $\|\varphi_i\|_{C^{2,\alpha}}\le c\|\kappa\|_{C^{1,\alpha}}\to0$. Then
$$c'\|\kappa\|_{L^2}^2\le\sum_i\|T_i\kappa\|_{H^{-1}}^2=\sum_i\langle T_i\kappa,\varphi_i\rangle\le o(1)\|\kappa\|_{L^2}^2 ,$$
with the norm $\|f\|_{H^{-1}}^2=\langle f,(1-\Delta_\omega)^{-1}f\rangle$: a contradiction. ∎

So as long as $(q,\lambda)$ stays in a compact set without $(1,1)$ and the radii (in units of $1/(k\sqrt q)$) stay in a compact subset of $(0,\infty)$, near-spherical domains with a common far field are close to one and the same ball, and at regular parameters they are equal. The limits $q\to0$, $\lambda\to0$, $\lambda\to\infty$, $(q,\lambda)\to(1,1)$ and, for (c), $\lambda\to1$ with $\lambda\neq1$ are not treated here.

*Large $q$.* If $s$ is regular for $\lambda$ and $b_n(s)\neq0$ for all $n$, then $(q,\lambda,s)$ is regular for all large $q$. Indeed, let $\varepsilon=q^{-1/2}\to0$ and write the total field of $B_s$ as $U=a_{00}E_0^{B_s}+a_{11}E_1^{B_s}$ (Lemma 3.1). By (3.1), $a_{11}/a_{00}\to0$, so on $|x|=s$ we have $U/a_{00}\to F\ne0$ and $\partial_\rho U^+/a_{00}\to Y_0/s\neq0$. For $\lambda=1$ this is all that is required. Let $\lambda\neq1$. By (3.1), $a_{00}$ and $a_{11}$ are linearly independent over $\mathbb R$ for small $\varepsilon$. So for real $\kappa$, (6.1) is equivalent to the two equations that arise when $U$ is replaced by $E_0^{B_s}$ and by $E_1^{B_s}$. Suppose that they have real solutions $\kappa$ with $\|\kappa\|_{L^2}=1$ for a sequence $\varepsilon\to0$. The corresponding operators $L^2\to H^{-1}$ converge in norm to $T_0^0,T_1^0$, where $\int(T_i^0\kappa)\varphi\,d\omega=B_i(\kappa,w)$ for $w\in\mathcal W_s$ with $w=\varphi$ on $|x|=s$. By (3.4), $T_0^0$ multiplies $\mathcal H_n$ by $-\mathsf g_n/(s^2b_n(s))$, and the modulus of this number is $\ge c(1+n)$ for large $n$. Hence $\|\kappa\|_{L^2}\leq c\|\kappa\|_{H^{-1}}$ for small $\varepsilon$, and a subsequence converges weakly in $L^2$ and strongly in $H^{-1}$ to some $\kappa_*\neq0$ with $B_0(\kappa_*,\cdot)=B_1(\kappa_*,\cdot)=0$. This contradicts $(I_s)$.

*Combination with Theorem A(a).* Let $S>1$, $\lambda>0$, let $K\subset[1/S,S]$ be a compact set of radii $r$ that are non-resonant for $\lambda$ and satisfy $(\lambda,r)\notin\mathcal E(S)$, and suppose that $(q,\lambda,s)$ is regular for all $q\geq q_1$ and $s\in K$ (so $q_1>1$ if $\lambda=1$). Then there is $\delta>0$ such that for all $q\geq q_1$ no three different domains with the same far field are $\delta$-close, after scaling by $k\sqrt q$, to spheres with radii in $K$: use Theorem A(a) for $q\geq q_0$, and Proposition 6.1(c) with $\mathcal P=[q_1,q_0]\times\{\lambda\}\times K$ for $q_1\le q\leq q_0$.

For $\lambda=1$ regularity in (c) is an explicit condition. Floating-point values for some parameters are in `data/checks/check_fixed_q.txt` (`code/check_fixed_q.py`).

---

## 7. One non-resonant ball is enough; Wu–Yang far fields; resonant radii (Theorems A(a), A(c), B, Proposition 7.7)

### 7.1 Limits of a further domain
In this section $\varepsilon_k\to0$ $(\varepsilon_k>0)$ and $\lambda_k\to\lambda_*>0$; $r$ is non-resonant for $\lambda_*$, $D_1^k$ are domains with $D_1^k\to B_r$ as in Lemma 3.1, $E_0,E_1$ are the static fields with parameters $A=A(r)$, $C=C(r)$ (for $\lambda_*$), and $D^k$ are domains with the same far field as $D_1^k$ for $(\lambda_k,\varepsilon_k)$ that converge in $C^{2,\alpha'}$ ($0<\alpha'<\alpha$) to a domain $D^*$. (*Convergence*: $D^k=\Theta_k(D^*)$ with $\Theta_k\to\mathrm{id}$ in $C^{2,\alpha'}$.) A *static transmission solution* of $D^*$ is a continuous function, harmonic outside $\overline{D^*}$, with $(\Delta+1)v=0$ in $D^*$ and $\partial_\nu u=\lambda_*\partial_\nu v$ on $\partial D^*$.

**Lemma 7.1.** $0\in D^*$, and for a subsequence the canonical fields $E_i^{D^k}$ converge uniformly on bounded sets to static transmission solutions $E_i^*$ of $D^*$ with $E_i^*=E_i$ outside $D^*$.

*Proof.* The canonical fields depend only on the total field near infinity. So $E_i^{D^k}$ exists and equals $E_i^{D_1^k}$ near $|x|=T$ ($T$ large). Let $N_k=\max_i\sup_{B_T}|E_i^{D^k}|$. Suppose $N_k\to\infty$ for a subsequence. The functions $E_i^{D^k}/N_k$ are bounded by 1 in $B_T$ and tend to $0$ near $|x|=T$. By Schauder estimates a subsequence converges uniformly to static transmission solutions $\Psi_i$ of $D^*$, not both $0$, that vanish near $|x|=T$, hence in the connected exterior of $D^*$. So their Cauchy data on $\partial D^*$ vanish, first from outside, then from inside, and $\Psi_i=0$: a contradiction. Hence $N_k$ is bounded, and the same argument without division gives limits $E_i^*$, equal to $E_i$ near $|x|=T$ and therefore in $(\mathbb R^d\setminus\overline{D^*})\setminus\{0\}$, which is connected. $E_0^*$ is continuous on $\mathbb R^d$, but $E_0$ is unbounded at $0$ (for $d=3$, $A(r)=-\lambda_*r\,d_0(r)F\neq0$). So $0$ is not in the closure of the exterior, i.e. $0\in D^*$. ∎

**Lemma 7.2.** If $D^*=B_s(a)$, then $a=0$ and $s$ is compatible with $(A,C)$.

*Proof.* $|a|<s$ by Lemma 7.1. Suppose $a\neq0$ and put $x=a+z$. For $|z|>|a|$ the expansion of $E_0$ about $a$ has, besides the order-0 part, only decaying multipoles $Q_n(z/|z|)|z|^{-(n+p)}$, and $Q_n\ne0$ for all $n\geq1$: $\log|a+z|=\log|z|+\sum_{n\ge1}\frac{(-1)^{n+1}}n\operatorname{Re}(a/z)^n$ (complex notation), $\frac1{|a+z|}=\sum_n(-1)^n\frac{|a|^n}{|z|^{n+1}}P_n(\cos\angle(a,z))$. The order-$n$ part of $E_0^*$ inside is $c_nb_n(|z|)$ times a harmonic, and the transmission conditions give $Q_ns^{-(n+p)}=c_nb_n(s)$, $-(n+p)Q_ns^{-(n+p)}=\lambda_*c_n\,s\,b_n'(s)$. So $b_n(s)\neq0$ and $\mu_n(s)=0$ (for $\lambda_*$) for all $n\geq1$, which is false for large $n$. Hence $a=0$, and the order-0 part of $E_0^*$ and the order-1 part of $E_1^*$ show that $s$ is compatible with $(A,C)$. ∎

**Lemma 7.3.** Let $\lambda_k=1$ for all $k$, and let $1$ not be a Dirichlet eigenvalue of $-\Delta$ in $D^*$. Then $D^*$ is a ball centred at $0$.

*Proof.* Since $\lambda_*=1$, $E_0^*$ and $\nabla E_0^*$ are continuous across $\partial D^*$ and $E_0^*\in W^{2,2}_{loc}$. Let $L=x_i\partial_j-x_j\partial_i$. Then $w=LE_0^*|_{D^*}\in H^1(D^*)$ solves $(\Delta+1)w=0$, and $w=LE_0=0$ on $\partial D^*$. So $w=0$ for every such $L$; hence $E_0^*=c\,b_0(|x|)$ near $0$ and, by analyticity, in $D^*$. On $\partial D^*$ this gives $c\,b_0(\rho)=E_0(\rho)$ and $c\,b_0'(\rho)=E_0'(\rho)$ for all $\rho$ in $I=\{|x|:x\in\partial D^*\}$. $\partial D^*$ is connected, so $I$ is an interval or a point. If it contained an interval, then $c\,b_0=E_0$ on $(0,\infty)$ and $E_0=(\Delta+1)E_0=0$, which is absurd. So $|x|=s$ on $\partial D^*$, and $D^*=B_s$ because $0\in D^*$. ∎

### 7.2 Proof of Theorem A(a) and (c)
*Proof of Theorem A(a).* In this proof $A(r),C(r)$ are formed for the $\lambda$ under consideration.

*Compatible radii.* Let $r$ be non-resonant for $\lambda$, and let $s$ be compatible with $(A,C)=(A(r),C(r))$, i.e. $B_s$ and $B_r$ have common static fields. Then $b_1(s)\neq0$: for $d=2$ because $-\lambda c_0s\,b_1(s)=\rho E_0'=1$, and for $d=3$ because $-\lambda c_0s\,b_1(s)=\rho E_0'|_{\rho=s}=-A(r)/s$ and $A(r)\neq0$ (as $b_1(r)\neq0$, see the proof of Lemma 3.2).

*The set $\mathcal E(S)$ is finite.* A pair $(\lambda,s)$ with $b_1(s)\neq0$ determines the $(A,C)$ with which $s$ is compatible: the numbers $c_0,c_1$ in Section 1.3 satisfy $-\lambda c_0s\,b_1(s)=1$ for $d=2$, $c_0(b_0(s)-\lambda s\,b_1(s))=1$ for $d=3$, and $c_1\big((d-1)b_1(s)+\lambda s\,b_1'(s)\big)=ds$. By Lemma 3.5 there are finitely many pairs $(\lambda,s)$, $s\in[1/S,S]$, with $b_1(s)\neq0$ for which $s$ is compatible with some $(A,C)$ and violates $(I_s)$. For each of them at most three $r$ are compatible with the same $(A,C)$ (Theorem C). So there are finitely many pairs of type (i). By Lemma 5.3 there are finitely many matched triples with radii in $[1/S,S]$, hence finitely many pairs of type (ii). No pair has $\lambda=1$, by Lemma 3.4 and because $\Lambda_3\subset(0,1)$.
Put $\Lambda(S)=\Lambda_1(S)\cup\Lambda_3(S)$ (Lemmas 3.5 and 5.3). This is a finite set, $1\notin\Lambda(S)$, and $\lambda\in\Lambda(S)$ for all $(\lambda,r)\in\mathcal E(S)$.

*Uniform version.* We prove (a) together with the uniform version stated after Theorem A. So let $\mathcal P$ be a compact set of pairs $(\lambda,r)\notin\mathcal E(S)$, $r\in[1/S,S]$ non-resonant for $\lambda$, such that $\lambda=1$ for all pairs or $\lambda\neq1$ for all pairs. *Claim:* there are $\delta>0$ and $q_0$ such that for all $\lambda$, $q\geq q_0$, $k>0$ and every incident direction: if $D_1,D_2,D_3$ are domains with the same far field, $k\sqrt q\,D_1$ is $\delta$-close to a sphere with a radius $r$ such that $(\lambda,r)\in\mathcal P$, and $k\sqrt q\,D_2,k\sqrt q\,D_3$ are $\delta$-close to spheres with radii in $[1/S,S]$, then two of the three domains are equal. (For $\mathcal P=\{\lambda\}\times K$ this is (a).) Suppose that the claim fails. After rescaling and translating there are $\varepsilon_k\to0$ and for every $k$ a pair $(\lambda_k,r_k)\in\mathcal P$ and pairwise different domains $D_1^k,D_2^k,D_3^k$ with the same far field for $(\lambda_k,\varepsilon_k)$, such that $D_1^k$ is $\frac1k$-close to a sphere of radius $r_k$ centred at $0$, and $D_j^k$ $(j=2,3)$ is $\frac1k$-close to a sphere of radius $s_j^k\in[1/S,S]$ and centre $a_j^k$. For a subsequence $(\lambda_k,r_k)\to(\lambda_*,r)\in\mathcal P$ and $s_j^k\to s_j$. So $r$ is non-resonant for $\lambda_*$, $(\lambda_*,r)\notin\mathcal E(S)$, and either $\lambda_k=1$ for all $k$ or $\lambda_*\neq1$. In the rest of the proof compatibility and $(I_s)$ refer to $\lambda_*$.
By Lemma 3.2, applied to the pair $D_1^k,D_1^k$, the far field is not $0$ for large $k$. So the closures of $D_1^k$ and $D_j^k$ intersect, because otherwise the common scattered field would extend to an entire radiating solution, i.e. to $0$. Hence $a_j^k$ is bounded, and for a subsequence $D_j^k\to B_{s_j}(a_j)$. By Lemmas 7.1 and 7.2, $a_j=0$, $s_j$ is compatible with $(A,C)=(A(r),C(r))$, and the canonical fields of $D_j^k$ converge uniformly on bounded sets to $E_0,E_1$ (continued into $B_{s_j}$). By Lemma 3.1 the same holds for $D_1^k$ with $r$ in place of $s_j$.
If $r,s_2,s_3$ were three different numbers, they would be a matched triple with radii in $[1/S,S]$, and $(\lambda_*,r)$ would be of type (ii). So two of them are equal, say to $s$. As shown above, $b_1(s)\neq0$. $(I_s)$ holds, because otherwise $(\lambda_*,r)$ would be of type (i). The boundaries of the two corresponding domains are $C^{2,\alpha}$-small graphs over spheres whose radii tend to $s$ and whose centres tend to $0$, so they are $C^{2,\alpha}$-small graphs over $|x|=s$; and the domains have the same far field. By Lemma 3.3 they are equal for large $k$: a contradiction.

*The last sentence of the theorem.* Now let only those pairs of type (ii) be excluded for which the largest radius of the triple is $>51$. The proof is the same as long as two of the numbers $r,s_2,s_3$ are equal. If they are three different numbers, they are a matched triple for $\lambda_*$ with radii in $[1/S,S]$, and all three radii are $\le51<z_{16}$, because $(\lambda_*,r)$ is not excluded. By Theorem C, $\lambda_*<1$, and by Proposition 5.1 the hypotheses (N1)–(N5) of Theorem 4.1 hold. The boundaries of the three domains converge in $C^{2,\alpha}$ to the three spheres $|x|=r,s_2,s_3$. By Theorem 4.1 they do not have the same far field for large $k$: a contradiction. ∎

*What remains for the pairs in $\mathcal E(S)$.* The proof also shows the following. Let $(\lambda,r)\in\mathcal E(S)$, $\varepsilon_k\to0$, and let $D_1^k,D_2^k,D_3^k$ be pairwise different domains with the same far field for $(\lambda,\varepsilon_k)$, such that $D_1^k\to B_r$ and $D_2^k,D_3^k$ are $\frac1k$-close to spheres with radii in $[1/S,S]$. Then for a subsequence the three domains converge to concentric balls with common static fields, and either two of the three limit radii are equal to a number $s$ that violates $(I_s)$, or the limit radii are three different numbers and the largest one is $>51$.

**The class $\mathcal K(S,\eta_0)$** ($S>1$, $\eta_0>0$) consists of the domains $D$ that contain a ball of radius $1/S$, lie in a ball of radius $S$, whose boundary is, in every ball of radius $1/S$ about a boundary point, the graph of a function with $C^{2,\alpha}$ norm $\le S$, and for which $1$ has distance $\geq\eta_0$ from the Dirichlet spectrum of $-\Delta$ in $D$ (all in the units of Section 1).
The class is invariant under translations and increases with $S$ and with $1/\eta_0$.

*Proof of Theorem A(c).* Here $\lambda=1$. Suppose that the claim fails. After rescaling and translating there are $\varepsilon_k\to0$ and for every $k$ pairwise different domains $D_1^k,D_2^k,D_3^k$ with the same far field, $D_1^k$ $\frac1k$-close to a sphere of radius $r_k\in\mathcal R_1$ centred at $0$, and for $j=2,3$ either (after passing to a subsequence) all $D_j^k$ are $\frac1k$-close to spheres with radii in $[1/S,S]$, or all $D_j^k$ belong to $\mathcal K(S,\eta_0)$. For a subsequence $r_k\to r\in\mathcal R_1$. As in the proof of (a), the far field is not $0$, the closures of $D_1^k$ and $D_j^k$ intersect, and $D_2^k,D_3^k$ stay in a bounded set.
*First type.* As in the proof of (a), for a subsequence $D_j^k\to B_{s_j}$ with $s_j$ compatible with $(A(r),C(r))$.
*Second type.* By compactness, for a subsequence, $D_j^k=\Theta_{j,k}(D_j^*)$ with $\Theta_{j,k}\to\mathrm{id}$ in $C^{2,\alpha'}$ for a bounded open set $D_j^*$ with $C^{2,\alpha'}$ boundary. $D_j^*$ is connected with connected exterior because $D_j^k$ is, and its Dirichlet spectrum has distance $\ge\eta_0$ from $1$. By Lemmas 7.1, 7.3 and 7.2, $D_j^*=B_{s_j}$ with $s_j$ compatible with $(A(r),C(r))$. By Theorem C ($\lambda=1$) there are at most two compatible radii, and $r$ is one of them. So two of the three numbers $r,s_2,s_3$ are equal, say to $s$. As in the proof of (a), $b_1(s)\neq0$; $(I_s)$ holds by Lemma 3.4, and the canonical fields of the two corresponding domains converge to $E_0,E_1$ uniformly on bounded sets. These two domains have the same far field and are $C^{2,\alpha'}$-close to $B_s$. By Lemma 3.3 (with $\alpha'$ instead of $\alpha$) they are equal for large $k$: a contradiction. ∎

### 7.3 What is used from [WY]
Here $\lambda>0$ is fixed. A pair $0<r<R$ is **admissible** if both radii satisfy [WY, (2.6)] (i.e. $b_n\neq0$ and $\mu_n\ne0$ for all $n\geq0$; in particular they are non-resonant), are compatible with the same $(A,C)$, $C=-M$ with $M>R^d$, and satisfy the conditions of [WY, Lemma 4.3] ($\lambda\ne1$) or [WY, Lemma 4.4] ($\lambda=1$).
In our notation the conditions of [WY, Lemma 4.3] that we need are, with $\mathsf G_n(s)=s^{-(n+p)}G_n(s)$ and $\mathsf K_n^\pm(s)=s^{-(n+p)}K_n^\pm(s)$ (these are $G_{0,n}$, $G_{\mp,n}$ of [WY]):
$$\tfrac rR\,\mathsf K_{m-1}^+(R)\,\mathsf G_m(r)-\mathsf K_{m-1}^+(r)\,\mathsf G_m(R)\ne0\quad(m\ge2),\tag{7.1}$$
$$\mathsf G_0(R)\,\mathsf G_1(R)\,\mathsf G_2(R)\,\mathsf G_2(r)\neq0,\qquad \tfrac Rr\,\mathsf K_1^-(R)\,\mathsf G_0(r)-\mathsf K_1^-(r)\,\mathsf G_0(R)\neq0.\tag{7.2}$$
[WY, Theorem 4.6] gives for small $\tau$ and $\varepsilon>0$ two different domains $D_1(\tau,\varepsilon),D_2(\tau,\varepsilon)$ with the same far field. We use three facts, valid for all small $(\tau,\varepsilon)$, $\varepsilon>0$; (i) and (ii) are contained in the proof (not in the statement) of that theorem.

* (i) The radial functions of $D_1,D_2$ tend to $r,R$ in $C^{2,\alpha}(S^{d-1})$ as $(\tau,\varepsilon)\to(0,0)$: the fixed point tends to $0$ in a space of sequences with weights $(1+n)^4\beta^n$, $\beta>1$, so all derivatives in the polar angle converge; for $d=3$ an even $C^3$ function $f$ of the polar angle satisfies $\|f\|_{C^{2,1}(S^2)}\le c\|f\|_{C^3}$.
* (ii) The two far fields are equal ([WY, Lemma 3.10] and the end of the proof of [WY, Theorem 4.6]).
* (iii) The far field is not $0$; this follows from (i) and Lemma 3.2.

*What was checked.* We went through the proof of [WY, Theorem 4.6], i.e. Sections 2–4 of [WY], line by line, re-derived its formulas and found no gap. We did not check [WY, Theorem 5.1] (existence of admissible pairs for every $\lambda$), which is proved in Section 5 of [WY] by a counting argument; it is used here only in Remark 7.5. Theorem B is not empty independently of it: `code/cert_admissible.py` proves with interval arithmetic that 22 concrete pairs are admissible, for $\lambda\in\{\frac14,\frac12,1,2,4\}$ and $d=2,3$. Examples: $\lambda=1$, $d=2$, $(r,R)\approx(2.51911,\,6.87953)$, $M\approx49.23$; $\lambda=2$, $d=3$, $(r,R)\approx(2.77973,\,7.68480)$, $M\approx457.4$. For its four pairs with $d=3$, $\lambda\in\{2,4\}$ the program also proves the following condition.

**(H)** (only for $d=3$, $\lambda>1$): for $s\in\{r,R\}$ and every $n\ge2$, $G_n(s)$ and $K_{n+1}^-(s)$ are not both zero.

By the proof of Lemma 3.4, (H) holds for all admissible pairs if $\lambda$ lies outside a countable set. At a single radius the condition can fail: $G_2$ and $K_3^-$ have a common zero near $s=6.626754863$, $\lambda=1.503678330$ (floating point, `code/check_H_example.py`). This radius has no partner with the same $(A,C)$; we do not know an admissible pair for which (H) fails.

### 7.4 The radii of an admissible pair are regular
**Lemma 7.4.** (a) If $(r,R)$ is admissible, with (H) if $d=3$, $\lambda>1$, then $r$ and $R$ are regular. (b) If $\lambda<1$, $\mu_1(s)<0$, and $b_n(s)\neq0$, $\mu_n(s)\ne0$ for all $n\geq0$, then $G_n(s)$ and $K_{n+1}^-(s)$ are not both zero, for every $n\geq0$; so the condition in (H) holds automatically for $\lambda<1$.

*Proof.* (b) Put $y=-\mu_1(s)>0$ and suppose $G_n(s)=K_{n+1}^-(s)=0$. As $F,X\neq0$, this means
$$s^2=\eta\,d_0d_n,\qquad \lambda s^2=\eta\,[\lambda d_1d_{n+1}+n+d-1].$$
The first equation and $-d_0(d_1+d-1)=s^2$ give $\eta d_n=-(d_1+d-1)$, i.e. $\lambda d_n=-(d-1)+y/\eta$ because $\lambda d_1=-y-(d-1)$. Insert $d_{n+1}=s^2/(n-d_n)-(n+d-1)$ in the second equation and multiply by $n-d_n$ (which is $\ne0$ by (1.2)):
$$s^2\Big[\lambda(n+d-1)+y\,\frac{\eta^2-1}{\eta}\Big]=\eta\,(n+d-1)(y+d)(n-d_n).\tag{7.3}$$
For $-1<\eta<0$ the left side is positive. Moreover $d_n<0$, so $n-d_n>0$ and the right side is negative: a contradiction. (`code/check_H.py` checks (7.3) with sympy.)

(a) For $\lambda=1$ see Lemma 3.4. Let $\lambda\ne1$, $s\in\{r,R\}$, and let $\kappa$ be in the kernel of $B_0$ and $B_1$. Decompose $\kappa$ into harmonics $Y_{nm}$ with fixed azimuthal index $m$ ($d=3$; $n\ge n_m=|m|$), or into the two families $e^{\pm in\theta}$, $n\ge n_m=0$ ($d=2$). In every family the coefficients satisfy, by (3.4),
$$G_n(s)\kappa_n=0\ (n\ge n_m),\qquad \alpha_nK_n^-(s)\kappa_{n-1}+\alpha_n'K_n^+(s)\kappa_{n+1}=0\ (n\ge\max(1,n_m)),\tag{7.4}$$
$\alpha_n'\neq0$, and $\alpha_n\ne0$ if $n-1\ge n_m$. Suppose that not all $\kappa_n$ vanish, and let $n'$ be the smallest index with $\kappa_{n'}\ne0$. Then $G_{n'}(s)=0$. $G_1=-Y_0s^p\neq0$, so $n'\neq1$.
*Case $n'\ge2$, $n'>n_m$.* Row $n'-1$ of (7.4) gives $K_{n'-1}^+(s)=0$. With $G_{n'}(s)=0$ this contradicts (7.1), $m=n'$.
*Case $n'=0$.* $s=R$ is excluded by $\mathsf G_0(R)\ne0$. If $s=r$, then $\kappa_2=0$ since $\mathsf G_2(r)\neq0$, and row 1 gives $K_1^-(r)=0$; with $G_0(r)=0$ this contradicts the second condition in (7.2).
*Case $n'=n_m=|m|\ge2$ ($d=3$).* Only finitely many $\kappa_n$ are non-zero (proof of Lemma 3.4). For the largest index $N\geq2$ with $\kappa_N\neq0$ we get $G_N(s)=0$ and, from row $N+1$, $K_{N+1}^-(s)=0$. This contradicts (H) for $\lambda>1$ and (b) for $\lambda<1$; note $\mu_1(s)=ds/X(s)<0$ because $X(s)=s^{1-d}(s^d-M)<0$. ∎

**Remark 7.5** ((H) for the pairs of [WY, Section 5], $d=3$, $\lambda>1$). These pairs depend on a parameter $N\to\infty$. By [WY, Lemma 5.2] and (1.2), $r\asymp N^{7/10}$, $R\asymp N$, $y(r)\to0$, $y(R)\to\infty$ and $R^2/y(R)\to0$, where $y=-\mu_1$. (H) holds for large $N$:
*At $r$:* suppose both functions vanish. Then $\lambda d_n=-2+y/\eta$ is bounded, (7.3) gives $n-d_n=(1+o(1))\lambda r^2/(3\eta)$, so $n\gg r$ and $d_n(r)=n-O(r^2/n)$ is unbounded, a contradiction.
*At $R$:* (7.3) divided by $y(n+2)$ gives $|n-d_n|\le c(R^2/y+R^2/n)$, while $d_n=-2/\lambda+y/(\eta\lambda)\gg R^2$. So $n\gg R^2$ and $d_{n+1}(R)=n+O(1)>0$; then $\eta[\lambda d_1d_{n+1}+n+2]=\eta[-(y+2)d_{n+1}+n+2]<0<\lambda R^2$, i.e. $K_{n+1}^-(R)\neq0$, a contradiction.

### 7.5 Proof of Theorem B
(a) Suppose the claim fails. Then there are $\tau_k,\varepsilon_k\to0$ and domains $D^k$, $\frac1k$-close to spheres of radius $s_k\in[1/S,S]$ and centre $a_k$, with the far field of $D_1^k:=D_1(\tau_k,\varepsilon_k)$, and different from $D_1^k$ and $D_2^k:=D_2(\tau_k,\varepsilon_k)$. The closures of $D^k$ and $D_1^k$ intersect, because otherwise the scattered field extends to an entire radiating solution and the far field is $0$. So $a_k$ is bounded, and for a subsequence $D^k\to B_s(a)$. By Lemmas 7.1 and 7.2, $a=0$ and $s\in S(A(r),C(r))$. Also $r,R\in S(A(r),C(r))$, and $C(r)=-M<0$. By Theorem C, $s=r$ or $s=R$. Then $D^k$ and $D_1^k$ (if $s=r$), or $D^k$ and $D_2^k$ (if $s=R$), are both $C^{2,\alpha}$-close to the sphere $|x|=s$ and have the same far field; $s$ is regular by Lemma 7.4. By Lemma 3.3 they are equal for large $k$: a contradiction.

(b) Let $\lambda=1$. Since $b_n(r)\neq0$ and $b_n(R)\neq0$ for all $n$, $1$ is not a Dirichlet eigenvalue of $-\Delta$ in $B_r$ or $B_R$. So, after increasing $S$ and decreasing $\eta_0$ (which enlarges the class), $D_1(\tau,\varepsilon)$ and $D_2(\tau,\varepsilon)$ belong to $\mathcal K(S,\eta_0)$ for all small $(\tau,\varepsilon)$. The radii compatible with $(A(r),C(r))$ are $r$ and $R$ (Theorem C), and both are non-resonant. So Theorem A(c) with $\mathcal R_1=\{r\}$ applies to $D_1(\tau,\varepsilon)$, $D_2(\tau,\varepsilon)$ and $D\in\mathcal K(S,\eta_0)$: if they have the same far field, two of them are equal, and $D_1(\tau,\varepsilon)\neq D_2(\tau,\varepsilon)$. ∎

### 7.6 All three radii resonant
Apart from the finitely many pairs in $\mathcal E(S)$, Theorem A(a) leaves open the triples in which all three radii are close to resonant values. We show that, for all $\lambda$ outside a finite set (depending on $S$), a resonance does not help in the situation of [WY], where the far field is symmetric about the incident direction and the radii are different. In this section $\Lambda(S)=\Lambda_1(S)\cup\Lambda_3(S)$ as in Section 7.2 (also for $S\le51$).

*Zonal* means invariant under the rotations that fix $e_1$, for $d=2$ under $\theta\mapsto-\theta$; $Z_l=P_l(\cos\theta)$ $(d=3)$, $Z_l=\cos l\theta$ $(d=2)$. The static transmission solutions of $B_s$ of order $l$ are, outside $B_s$, the fields $(P\rho^l+Q\rho^{-(l+p)})Y$ with $Y\in\mathcal H_l$ ($P+Q\log\rho$ if $d=2$, $l=0$), where $(P,Q)$ runs through the line $\ell_l(s)\subset\mathbb R^2$ spanned by (all functions at $s$)
$$\big((l+p)b_l+\lambda s\,b_l',\ (l\,b_l-\lambda s\,b_l')\,s^{2l+p}\big),\qquad\text{for }d=2,\ l=0:\ \big(b_0-\lambda s\,b_0'\log s,\ \lambda s\,b_0'\big).\tag{7.5}$$
We call $s$ *$l$-resonant* if $\ell_l(s)$ is the line $P=0$, i.e. $(l+p)b_l(s)+\lambda s\,b_l'(s)=0$, or, for $d=2$, $l=0$, the line $Q=0$, i.e. $b_1(s)=0$. (So $s$ is resonant if and only if it is $l$-resonant for some $l$ or $b_1(s)=0$.)

**Lemma 7.6.** Let $S>1$ and $L\in\mathbb N$. There are only finitely many $\lambda\in(0,\infty)$ for which there are two different radii $r,r'\in[1/S,S]$ and two different orders $n,l\in\{0,\dots,L\}$ such that $r$ and $r'$ are $n$-resonant and $\ell_l(r)=\ell_l(r')$.

*Proof.* Fix $n\neq l$.
*$d=2$, $n=0$.* $r$ and $r'$ are zeros of $b_1$; there are finitely many such pairs. With $(\beta,\gamma)=(b_l,s\,b_l')(r)$, $(\beta',\gamma')=(b_l,s\,b_l')(r')$ the condition $\ell_l(r)=\ell_l(r')$ reads $(l\beta+\lambda\gamma)(l\beta'-\lambda\gamma')r'^{2l}=(l\beta'+\lambda\gamma')(l\beta-\lambda\gamma)r^{2l}$. This is a polynomial equation in $\lambda$ with the coefficients $l^2\beta\beta'(r'^{2l}-r^{2l})$, $l(\gamma\beta'-\beta\gamma')(r'^{2l}+r^{2l})$, $-\gamma\gamma'(r'^{2l}-r^{2l})$ of $1,\lambda,\lambda^2$. If the first and the last one vanish, then either $\beta=\gamma'=0$ or $\beta'=\gamma=0$, because $(\beta,\gamma)\ne0\neq(\beta',\gamma')$, and the middle one is not $0$. So there are at most two $\lambda$ for each pair.

*All other cases.* Now $c:=n+p>0$, and $s$ is $n$-resonant if and only if $\tau(s):=-d_n(s)/c=1/\lambda$. The proof of Lemma 2.2 works for all $b_n$: $d_n'=-2s^{1-d}b_n^{-2}\int_0^st^{d-1}b_n^2dt<0$. So $\tau:(0,\infty)\to\mathbb R\cup\{\infty\}$ is real-analytic and locally strictly increasing, with simple poles at the zeros $\zeta_1<\zeta_2<\dots$ of $b_n$. For $j\geq1$ let $\sigma_j(s)$ be the $j$-th point in $(s,\infty)$ at which $\tau$ has the same value as at $s$. $\sigma_j$ is real-analytic, and $\sigma_j(\zeta_m)=\zeta_{m+j}$.
If $\lambda$ and $r<r'$ are as in the lemma, then $r'=\sigma_j(r)$ for one of finitely many $j$. Insert $\lambda=-c\,b_n/(s\,b_n')$ in (7.5) and multiply by $b_n'(s)$. So $\ell_l(s)$ is spanned by $(\mathsf P(s),\mathsf Q(s))$ for $s=r,r'$, where
$$(\mathsf P,\mathsf Q)=\big((l+p)b_lb_n'-c\,b_l'b_n,\ (l\,b_lb_n'+c\,b_l'b_n)s^{2l+p}\big),\qquad\text{for }d=2,\ l=0:\ \big(b_0b_n'+c\,b_0'b_n\log s,\ -c\,b_0'b_n\big),$$
and $g_j:=\mathsf P\cdot(\mathsf Q\circ\sigma_j)-(\mathsf P\circ\sigma_j)\cdot\mathsf Q$ vanishes at $r$. $g_j$ is real-analytic on $(0,\infty)$. We show $g_j\not\equiv0$. Then $g_j$ has finitely many zeros in $[1/S,S]$, and each zero $r$ determines $\lambda=1/\tau(r)$.
At $\zeta_m$ we have $d_n=\infty$, and (1.2) gives $d_{n-1}=n-1$, $d_{n+1}=-(n+d-1)$ and then $d_i=i-\frac x{d_{i+1}+i+d-1}$ for $i=n-2,\dots,0$ and $d_{i+1}=\frac x{i-d_i}-(i+d-1)$ for $i=n+1,n+2,\dots$, with $x=\zeta_m^2$. So for every $i\neq n$ there is a rational function $R_i$, independent of $m$, with $d_i(\zeta_m)=R_i(\zeta_m^2)$. (No denominator vanishes identically, because $R_i(0)=i$ for $i<n$ and $R_i(0)=-(i+d-2)$ for $i>n$.) In particular $b_i(\zeta_m)\neq0$ for all large $m$.
*$l\ge1$.* $g_j(\zeta_m)=l(l+p)\,b_l(\zeta_m)b_l(\zeta_{m+j})b_n'(\zeta_m)b_n'(\zeta_{m+j})\,(\zeta_{m+j}^{2l+p}-\zeta_m^{2l+p})\neq0$ for large $m$.
*$l=0$, $n\geq2$.* For $s\to\zeta_m$, $d_n(s)=\frac{\zeta_m}{s-\zeta_m}+O(1)$, so $\sigma_j(s)-\zeta_{m+j}=\frac{\zeta_{m+j}}{\zeta_m}(s-\zeta_m)(1+o(1))$, and for large $m$
$$\lim_{s\to\zeta_m}\frac{g_j(s)}{s-\zeta_m}=\pm\frac c{\zeta_m}\,b_0(\zeta_m)b_0(\zeta_{m+j})b_n'(\zeta_m)b_n'(\zeta_{m+j})\,\big[\zeta_{m+j}^p\,d_0(\zeta_{m+j})-\zeta_m^p\,d_0(\zeta_m)\big]$$
($+$ for $d=3$, $-$ for $d=2$). Here $\zeta^pd_0(\zeta)=x^{p/2}R_0(x)$, $x=\zeta^2$, and $R_0$ is not constant because $R_0(x)/x\to-\frac1d$ for $x\to0$. So this function is strictly monotone for large $x$ (for $p=1$ because $R_0(x)\sim c'x^a$, $c'\neq0$, with an integer $a$, for $x\to\infty$). Hence the limit is not $0$ for large $m$.
*$l=0$, $n=1$.* For $s$ with $\tau(s)>1$ put $\lambda=1/\tau(s)<1$. Then $\lambda d_1(s)=-(d-1)$, and $d_0(s)=-\frac{s^2}{d_1+d-1}=\frac{\lambda s^2}{(d-1)(1-\lambda)}$ by (1.2). So on $\ell_0(s)$ we have $\frac PQ=\frac1{\lambda d_0}-\log s=\frac{1-\lambda}{\lambda^2s^2}-\log s$ for $d=2$ and $\frac QP=-\frac{\lambda d_0s}{1+\lambda d_0}=-\frac{\lambda^2s^3}{2(1-\lambda)+\lambda^2s^2}$ for $d=3$. For fixed $\lambda<1$ both are strictly decreasing in $s$; so $g_j(s)\neq0$. ∎

**Proposition 7.7 (resonant radii).** For every $S>1$ there is a finite set $\Lambda_4(S)\subset(0,\infty)$ such that for every $\lambda\in(0,\infty)\setminus(\Lambda(S)\cup\Lambda_4(S))$ and every $\sigma>0$ there are $\delta>0$ and $q_0$ with the following property for all $q\geq q_0$, $k>0$ and every incident direction $e$. Let $D_1,D_2,D_3$ be pairwise different domains with the same far field, let $k\sqrt q\,D_j$ be $\delta$-close to a sphere with radius $s_j\in[1/S,S]$ and centre $a_j$, and let the common far field be symmetric about the incident direction: after a suitable common translation of the three domains it is invariant under the rotations (for $d=2$: the reflection) that fix $e$. Then there are a resonant radius $s_*\in[1/S,S]$ and a point $a_*$ with $|s_j-s_*|<\sigma$ and $|a_j-a_*|<\sigma$ for $j=1,2,3$.

The symmetry holds, for example, if one of the three domains is invariant under the rotations (the reflection) about an axis parallel to $e$. The domains of [WY] have this property.

*Proof.* By 1.1 there is $n_S\geq1$ with $d_l(s)>0$ for all $l>n_S$, $s\le S$. For these $l$ no $s\in[1/S,S]$ is $l$-resonant, for any $\lambda>0$. Put $M=2n_S+1$, $L_S=M+2$, and let $\Lambda_4(S)$ be the finite set of the $\lambda$ from Lemma 7.6 with $L=L_S$.
Let $\lambda\notin\Lambda(S)\cup\Lambda_4(S)$ and suppose that the claim fails for some $\sigma$. After rescaling and a common translation there are $\varepsilon_k\to0$ and for every $k$ pairwise different domains $D_j^k$ with the same zonal far field, $\frac1k$-close to spheres with radii $s_j^k\in[1/S,S]$ and centres $a_j^k$, for which there are no resonant radius $s_*\in[1/S,S]$ and point $a_*$ with $|s_j^k-s_*|<\sigma$ and $|a_j^k-a_*|<\sigma$ for $j=1,2,3$. We pass to subsequences whenever necessary and drop $k$; $c,C>0$ are constants that do not depend on $k$ (only at the end of Step 6, in connection with the pair $(A,C)$, $C$ is the parameter of $E_1$). Let $s_j^k\to s_j$. We show that, after a further common translation, $a_j^k\to0$ for $j=1,2,3$, that $s_1=s_2=s_3$, and that this number is resonant: a contradiction.

*Step 1: positions.* If the far field were $0$ for infinitely many $k$, the exterior field of $D_1^k-a_1^k$ would be $e^{i\varepsilon x_1}$ times a constant of modulus 1. As in Lemma 7.1, the fields with exterior parts $\cos\varepsilon x_1$ and $\varepsilon^{-1}\sin\varepsilon x_1$ would converge to static transmission solutions of $B_{s_1}$ with exterior parts $1$ and $x_1$. The first one requires $b_1(s_1)=0$, the second one $b_1(s_1)\neq0$. So the far field is not $0$, and the closures of any two domains with this far field intersect (otherwise the scattered field extends to an entire radiating solution).
A common translation along $e_1$ multiplies the far field by a zonal function of modulus 1. So we may assume $a_1^k\cdot e_1=0$. Let $\mathsf R$ be the rotation by $\pi$ about $\mathbb Re_1$ (for $d=2$ the reflection). $\mathsf RD_1^k$ has the same far field as $D_1^k$, so the closures of these two domains intersect and $2|a_1^k|=|a_1^k-\mathsf Ra_1^k|\le C$. Hence all $a_j^k$ are bounded, $a_j^k\to a_j$, $D_j^k\to B_{s_j}(a_j)$, and $a_1\cdot e_1=0$.

*Step 2: two real fields.* Fix $T\geq4(S+2)$ such that all $D_j^k$ lie in $B_{T/4}$. For $|x|>T/4$ the three domains have the same total field $U$, and it is zonal. Write
$$U=e^{i\alpha}(N_0W_0+iN_1W_1),\qquad N_0\geq N_1\geq0,\qquad W_0,W_1\text{ real and orthonormal in }L^2(T/2<|x|<T)$$
(principal axes). $N_1\neq0$, because $U-e^{i\varepsilon x_1}\to0$ at infinity and so $e^{-i\alpha}U$ is not real there. Write $W_i=\sum_l(P_l^{(i)}p_l+Q_l^{(i)}q_l)Z_l$. Then $|P_l^{(i)}|+|Q_l^{(i)}|\le C^{l+1}$.
By part (2) of the proof of Lemma 3.1 the coefficients of $U$ satisfy $P_l(U)=i_l+i\gamma_lQ_l(U)$ with $i_l=i^l\hat c_l\varepsilon^l$, $\hat c_l>0$, for $l\geq1$ or $d=3$, and $P_0(U)=1+(\ell-\frac{i\pi}2)Q_0(U)$ for $d=2$. Multiply by $e^{-i\alpha}$ and take real and imaginary parts:
$$\begin{aligned}N_0P_l^{(0)}&=\operatorname{Re}(e^{-i\alpha}i_l)-\gamma_lN_1Q_l^{(1)},&N_1P_l^{(1)}&=\operatorname{Im}(e^{-i\alpha}i_l)+\gamma_lN_0Q_l^{(0)}&&(l\geq1\text{ or }d=3),\\ N_0P_0^{(0)}&=\cos\alpha+\ell N_0Q_0^{(0)}+\tfrac\pi2N_1Q_0^{(1)},&N_1P_0^{(1)}&=-\sin\alpha+\ell N_1Q_0^{(1)}-\tfrac\pi2N_0Q_0^{(0)}&&(d=2).\end{aligned}\tag{7.6}$$
Since $U$ solves a transmission problem with real coefficients, $\int_{|x|=T}\operatorname{Im}(\overline U\partial_\rho U)=0$. With $p_lq_l'-p_l'q_l=-(2l+p)\rho^{1-d}$ (for $d=2$, $l=0$: $+\rho^{-1}$) and $w_l=(2l+p)\|Z_l\|^2$ this is
$$\sum_lw_l\gamma_l|Q_l(U)|^2=\sum_lw_l\operatorname{Im}\big(\overline{i_l}\,Q_l(U)\big),\tag{7.7}$$
where for $d=2$ the term $l=0$ is $\|1\|^2\frac\pi2|Q_0(U)|^2$ on the left and $-\|1\|^2\operatorname{Im}Q_0(U)$ on the right. All terms on the left are $\ge0$, and the right side is $\le CN_0$.
$W_0,W_1$ are real linear combinations of $\operatorname{Re}U,\operatorname{Im}U$, so they extend into each $D_j^k$ as solutions of the transmission problem. As in the proof of Lemma 7.1 these extensions are bounded in $B_{3T/4}$, and for a subsequence they converge uniformly on $B_{3T/4}$ to static transmission solutions of $B_{s_j}(a_j)$. In particular the $Q$-parts of the series converge uniformly for $T/2\le|x|\le T$. We denote the limits by $W_0^*,W_1^*$; outside the three balls they do not depend on $j$.

*Step 3: $W_0^*$.* $|P_0(U)|+|Q_0(U)|\le CN_0$ and the relation between $P_0(U)$ and $Q_0(U)$ give $N_0\geq c$ for $d=3$, $N_0\geq c/|\ell|$ for $d=2$. So by (7.6) $P_l^{(0)}\to0$ for $l\geq1$, even $\sum_{l\geq1}|P_l^{(0)}|T^l\to0$. Hence $W_0\to W_0^*$ in $L^2(T/2<|x|<T)$, $W_0^*\neq0$, and $W_0^*$ has no growing part of order $l\geq1$.
*$N_0\le C\varepsilon^{-M}$.* First let $W_0^*$ be non-constant. About the centre $a_1$ its parts of order $l\geq1$ are decaying, so they are $0$ unless $s_1$ is $l$-resonant, and then $l\le n_S$. So the lowest order $n$ with a non-zero coefficient $Q_n(W_0^*)$ is at most $n_S$; this lowest coefficient does not depend on the centre of the expansion. By (7.7), $c\,\gamma_nN_0^2\le CN_0$ (for $d=2$, $n=0$ with $\frac\pi2$ instead of $\gamma_n$), and $\gamma_n\geq c\,\varepsilon^{2n+1}$. Now let $W_0^*$ be a constant (not $0$). For $d=3$ the first line of (7.6) gives $N_0(|P_0^{(0)}|-\varepsilon C)\le1$. For $d=2$, (7.7) gives $|Q_0(U)|^2\le C(|Q_0(U)|+\varepsilon N_0)$, and $cN_0\le|P_0(U)|\le1+C|\ell||Q_0(U)|$; so $N_0\le C|\ell|$.

*Step 4: $W_1^*$.* For $l\geq M+1$, $\gamma_lN_0|Q_l^{(0)}|\le C\varepsilon^{2l-M}\le C\varepsilon^{l+1}$. For one of the two orders $l=M+1,M+2$ we have $|\operatorname{Im}(e^{-i\alpha}i_l)|\geq\hat c_l\varepsilon^l/\sqrt2$, because $i_l$ is real for one of them and imaginary for the other one. So $N_1\geq c\,\varepsilon^{M+2}$ by (7.6). For $l\geq M+3$, (7.6) now gives $|P_l^{(1)}|\le C_l(\varepsilon^{l-M-2}+\varepsilon^{2l-2M-2})\to0$, and also $\sum_{l>L_S}|P_l^{(1)}|T^l\to0$. So $W_1\to W_1^*$ in $L^2(T/2<|x|<T)$, $W_0^*$ and $W_1^*$ are linearly independent, and the growing part of $W_1^*$ has only orders $\le L_S$.

*Step 5: the centres are $0$.* Let $W\in\mathsf V:=\operatorname{span}(W_0^*,W_1^*)$. Expand $W$ about $a_j$. For $l>L_S$ the part of order $l$ is decaying, and $s_j$ is not $l$-resonant; so it is $0$. Hence $W$ is a finite sum of multipoles about $a_j$ and extends to a harmonic function in $\mathbb R^d\setminus\{a_j\}$, for each $j=1,2,3$. So $W$ either is entire, hence a harmonic polynomial, or has exactly one singular point; in the second case $a_1=a_2=a_3$ is this point, it lies on the axis because $W$ is zonal, and it is $0$ because $a_1\cdot e_1=0$.
Suppose that all $W\in\mathsf V$ are polynomials. Then $W_0^*$ is a constant, so $b_1(s_1)=0$ by (7.5), and by the end of Step 3 $N_0\le C$ for $d=3$, $N_0\le C|\ell|$ for $d=2$. Since $i_1$ is imaginary and $i_2$ is real, $|\operatorname{Im}(e^{-i\alpha}i_l)|\geq\hat c_l\varepsilon^l/\sqrt2$ for $l=1$ or for $l=2$, while $\gamma_lN_0|Q_l^{(0)}|\le C_l\varepsilon^{2l}|\ell|$. So $N_1\geq c\,\varepsilon^2$ by (7.6), and for $l\geq3$ (7.6) gives $|P_l^{(1)}|\le C_l(\varepsilon^{l-2}+\varepsilon^{2l-2}|\ell|)\to0$. Hence the polynomial $W_1^*$ has degree $m\le2$, and $m\geq1$ because $\dim\mathsf V=2$. The part of order $m$ of $W_1^*$ about $a_1$ has $P\neq0$, $Q=0$, i.e. $m\,b_m(s_1)=\lambda s_1b_m'(s_1)$ by (7.5). For $m=1$ this is impossible because $b_1(s_1)=0\neq b_1'(s_1)$. For $m=2$ use $s\,b_2'=s\,b_1-d\,b_2$: at $s_1$ we get $(2+\lambda d)\,b_2(s_1)=0$, which is impossible because $b_1$ and $b_2$ have no common zero. So $a_1=a_2=a_3=0$.

*Step 6: different radii have the fields of [WY].* Suppose that $s_1,s_2,s_3$ are not all equal; let $r\neq r'$ be two of them. The part of order $l$ of every $W\in\mathsf V$ is $(P,Q)\in\ell_l(r)\cap\ell_l(r')$ times $Z_l$. Since $\dim\mathsf V=2$, at least two different orders occur in $\mathsf V$, all of them $\le L_S$, and $\ell_l(r)=\ell_l(r')$ for each of them. If $r$ were $n$-resonant for one of these orders $n$, then so would be $r'$, and with another occurring order $l$ we would get $\lambda\in\Lambda_4(S)$ by Lemma 7.6. So $r$ and $r'$ are not $l$-resonant for any occurring order $l$.
In particular $W_0^*$, whose parts of order $l\geq1$ are decaying, has only the order $0$, with $P_0(W_0^*)\neq0$ for $d=3$ and $Q_0(W_0^*)\ne0$ for $d=2$. By (7.6), $N_0\le C$ for $d=3$ and $N_0\le C/|\ell|$ for $d=2$. If $|\cos\alpha|\geq\frac12$, then (7.6) with $l=1$ gives $N_1\geq c\,\varepsilon$. Otherwise $|\sin\alpha|\geq\frac12$, and (7.6) with $l=0$ gives $CN_1\geq\frac12-C\varepsilon$ for $d=3$, $C|\ell|N_1\geq\frac12-C/|\ell|$ for $d=2$. So $N_1\geq c\,\varepsilon$ in all cases, and $|P_l^{(1)}|\le C_l(\varepsilon^{l-1}+\varepsilon^{2l-1})\to0$ for $l\geq2$. Hence the parts of order $l\geq2$ of $W_1^*$ are decaying, so they are $0$, and $W_1^*$ has only the orders $0$ and $1$; its part of order $1$ is not $0$ and has $P_1\neq0$. So $\mathsf V$ is spanned by static fields $E_0,E_1$ with certain parameters $(A,C)$, and $s_1,s_2,s_3$ are compatible with $(A,C)$.
We have $b_1(s_j)\neq0$: for $d=2$ because $\rho E_0'=1$, and for $d=3$ because otherwise $A=0$ and $b_1(r)=b_1(r')=0$, so $X(r)=X(r')=0$ and $r^3=-C=r'^3$. If $s_1,s_2,s_3$ are three different numbers, they are a matched triple and $\lambda\in\Lambda_3(S)$. Otherwise two of them are equal, say to $s$. The canonical fields of the two corresponding domains exist for large $k$ and converge to $E_0,E_1$ uniformly on $B_{s+1}$, because $\mathsf V\ni W\mapsto(a_{00}(W),a_{11}(W))$ is bijective. $(I_s)$ holds because $\lambda\notin\Lambda_1(S)$. By Lemma 3.3 the two domains are equal for large $k$. Both cases are impossible.

*Step 7.* So $s_1=s_2=s_3=:s$, and $a_j^k\to0$ for $j=1,2,3$ by Step 5. If $s$ were non-resonant, there would be a compact interval $K\subset[1/S,S]$ of non-resonant radii that contains $s_1^k$ for all large $k$. Since $\lambda\notin\Lambda(S)$, no $r\in K$ is excluded in Theorem A(a), and two of the domains would be equal. So $s$ is resonant. ∎ (`code/check_resonant_radii.py` checks (7.5)–(7.7), the functions $R_i$ and $g_j\not\equiv0$ in floating point.)

*Remarks.* (1) Not covered are three domains near one and the same resonant sphere, far fields without symmetry, and the finitely many $\lambda\in\Lambda(S)\cup\Lambda_4(S)$. For far fields without symmetry both $W_0^*$ and $W_1^*$ can be resonance multipoles $\rho^{-(n+p)}Y$, $\rho^{-(n+p)}Y'$ of the same order, and infinitely many radii share these two fields.
(2) Step 6 shows more: for $\lambda\notin\Lambda_4(S)$ and symmetric far fields already *two* near-spherical domains with different limit radii $r\neq r'$ in $[1/S,S]$ have common static fields $E_0,E_1$, as in [WY].
(3) For $\lambda=1$ the proposition says nothing as soon as $[1/S,S]$ contains two zeros of $b_{n-1}$ for some $n\geq2$ (for $n=2$: $S\geq7.0156$ if $d=2$, $S\geq7.7253$ if $d=3$), because then $1\in\Lambda_4(S)$. Indeed, for $\lambda=1$ and $l\geq1$ the recursion formulas of the Bessel functions show that $\ell_l(s)$ is spanned by $(b_{l-1}(s),\,s^{2l+p}\,b_{l+1}(s))$; and for $l=0$, $b_1(s)=0$ it is the line $Q=0$. So if $b_{n-1}(s)=0$, $n\geq2$, then $s$ is $n$-resonant and $\ell_{n-2}(s)$ is the line $Q=0$: all balls $B_s$ with $b_{n-1}(s)=0$ have the two static fields $\rho^{-(n+p)}Z_n$ and $\rho^{n-2}Z_{n-2}$ in common. These are infinitely many concentric balls. We do not exclude three domains near such balls. The count of unknown functions and equations is the same as in Section 8.

---

## 8. What is missing: one real function (Theorem D)

### 8.1 The linearized triple map
Let $r_1<r_2<r_3$ be a matched triple of non-resonant radii with static fields $E_0,E_1$ (so $0<\lambda<1$, $C>0$ by Theorem C). For $s\in\{r_1,r_2,r_3\}$ and a displacement $h=\sum h_n$ of $\partial B_s$ let $L_sh=(q^0,q^1)$ be the first-order change (1.3) of the decaying coefficients of $(E_0,E_1)$:
$$q^0_n=G_n(s)h_n\ (n\ge0),\qquad q^1_n=K_n^-(s)\Pi_n(\cos\theta\,h_{n-1})+K_n^+(s)\Pi_n(\cos\theta\,h_{n+1})\ (n\ge1).\tag{8.1}$$
($q_0^1$ is determined by $q^0_1$ in the same way for all radii: $K_0^+=-2$, $G_1=-1$ for $d=2$ and $K_0^+=3A$, $G_1=A$ for $d=3$. So we omit it.)
Fix $t\in(0,r_1)$, $a\ge0$, and let $\mathcal Y=\{(q^0,q^1):\sum(1+n)^at^{-n}(|q_n^0|+|q_n^1|)<\infty\}$, $\mathcal X_j=\{h:\sum(1+n)^a(r_j/t)^n|h_n|<\infty\}$ (up to the choice of $t$ these are the spaces of [WY]). Three domains near $B_{r_1},B_{r_2},B_{r_3}$ have the same exterior fields to first order if and only if
$$\mathcal L(h_1,h_2,h_3):=\big(L_{r_1}h_1-L_{r_2}h_2,\;L_{r_1}h_1-L_{r_3}h_3\big)\in\mathcal Y\times\mathcal Y$$
equals the given first-order data. The construction of [WY] inverts the analogous map $L_rh_1-L_Rh_2$ for two domains; a construction of a triple by the same method would have to invert $\mathcal L$, possibly together with finitely many parameters.

### 8.2 The range has infinite codimension
*Proof of Theorem D.* We count for axisymmetric shapes (one real coefficient $h_{j,n}$ per order). The components of order $\le N$ of $\mathcal L(h)$ are $2\big((N+1)+N\big)=4N+2$ numbers, and they depend only on $h_{j,n}$, $j\le3$, $n\le N+1$, that is, on $3(N+2)$ numbers. So the closure of the range of $\mathcal L$ has codimension $\ge(4N+2)-3(N+2)=N-4$ for every $N$, i.e. infinite codimension. Adding a linear map from a finite-dimensional space of parameters does not change this. For general shapes, $\mathcal L$ commutes with the rotations about $e_1$ (for $d=2$: with $\theta\mapsto-\theta$). So the projection onto axisymmetric functions maps the range of $\mathcal L$ onto its axisymmetric range, and the codimension is infinite as well. That the defect for axisymmetric shapes is exactly one number per order, up to finitely many numbers, is Proposition 8.1. ∎

For two domains the same count gives $2N+1$ equations and $2(N+2)$ unknowns: this is the balanced situation of [WY].

**Proposition 8.1 (the missing conditions).** Consider axisymmetric shapes. By (1.4) there is an $n_1\geq0$ with $G_n(r_j)\neq0$ for all $n\geq n_1$ and $j=1,2,3$ ($Y_0(r_j)\neq0$ because $b_1(r_j)\ne0$). For $n\geq n_1+1$ let $M_n$ be the $3\times3$ matrix with rows $(1,U_n(r_j),V_n(r_j))$, $j=1,2,3$.
(i) $\det M_n$ has a non-zero limit as $n\to\infty$. Let $n_0\geq n_1+1$ be such that $\det M_n\ne0$ for $n\geq n_0$. (So $n_0\geq3$: a translation of $B_{r_j}$ changes $E_1$ in order $2$ by an amount that depends only on $(A,C)$; this gives $U_2(r_j)=-2C$ for $d=2$ and $U_2(r_j)=3C/A$ for $d=3$, the same for $j=1,2,3$, hence $\det M_2=0$.)
(ii) $\ker\mathcal L$ is finite-dimensional and contains the common translation $h_j=\cos\theta$. If $G_n(r_j)\neq0$ for all $n$ and $j$ and $U_n(r_2)\neq U_n(r_3)$ for $n=1$ and all $n\geq3$ (this holds for $r_3<z_{16}$ by Proposition 5.1), then $\ker\mathcal L$ consists of the multiples of this translation.
(iii) The range of $\mathcal L$ is closed. For every $m\ge n_0+1$ there is a continuous linear functional $\Lambda_m\neq0$ on $\mathcal Y\times\mathcal Y$ that vanishes on the range, and the $\Lambda_m$ are linearly independent. Conversely, data with $\Lambda_m=0$ for all $m\geq n_0+1$ that satisfy finitely many further linear conditions are in the range. Moreover, for every real sequence $(\lambda_m)_{m\geq n_0+1}$ with $\sum(1+m)^at^{-m}|\lambda_m|<\infty$ there are data with $\Lambda_m=\lambda_m$ for all $m\ge n_0+1$. So up to a finite-dimensional space the quotient of $\mathcal Y\times\mathcal Y$ by the range is this sequence space.

So for axisymmetric shapes what is missing is, up to finitely many numbers, one real number for every order $m$, i.e. one real function of the polar angle. (General shapes: see the remark after the proof.)

*Proof.* (i) Use (1.4). With the values of 2.1, the limits of $(U_n,V_n)$ at $s=r_j$ are $\big(2s^2,-2C s^{-2}\big)$ for $d=2$ and $\big((C-2s^3)/A,\,3C s^{-2}/A\big)$ for $d=3$, with common $A,C$, $C\neq0$. So $\lim\det M_n$ is a non-zero multiple of the determinant with rows $(1,r_j^d,r_j^{-2})$. It is not zero, because a function $a+bs^d+cs^{-2}$ with $(a,b,c)\neq0$ has at most two positive zeros (Descartes).

Write $\Pi_n(\cos\theta\,q_{n\mp1})=c_n^\mp q_{n\mp1}$ for axisymmetric coefficients, $c_n^\mp>0$ for $n\ge1$, with positive limits as $n\to\infty$. For $m\geq n_1$ the coefficients $h_{j,m}$ and $q^0_m=G_m(r_j)h_{j,m}$ of $L_{r_j}h_j$ determine each other, and $\sum_{m\geq n_1}(1+m)^at^{-m}|q_m^0|$ and $\sum_{m\ge n_1}(1+m)^a(r_j/t)^m|h_{j,m}|$ are equivalent, because $r_j^{-m}G_m(r_j)$ has a non-zero limit. For $n\geq n_1+1$, (8.1) reads $q_n^1=c_n^-U_n(r_j)q_{n-1}^0+c_n^+V_n(r_j)q_{n+1}^0$. Hence, if $\mathcal L(h)=(y,z)$, then $q=L_{r_1}h_1$ satisfies for all $n\geq n_1+1$
$$M_n\begin{pmatrix}q_n^1\\-c_n^-q_{n-1}^0\\-c_n^+q_{n+1}^0\end{pmatrix}=\begin{pmatrix}0\\\eta_n\\\zeta_n\end{pmatrix},\qquad\begin{aligned}\eta_n&=y_n^1-c_n^-U_n(r_2)y^0_{n-1}-c_n^+V_n(r_2)y_{n+1}^0,\\\zeta_n&=z_n^1-c_n^-U_n(r_3)z^0_{n-1}-c_n^+V_n(r_3)z_{n+1}^0.\end{aligned}\tag{8.2}$$
and conversely, (8.2) for all $n\geq n_1+1$ together with the finitely many equations $\mathcal L(h)=(y,z)$ of lower order is equivalent to $\mathcal L(h)=(y,z)$.
(ii) Let $y=z=0$. For $n\ge n_0$, (8.2) gives $q^0_{n-1}=q_{n+1}^0=0$, hence $h_{j,m}=0$ for all $m\geq n_0-1$, and the kernel is finite-dimensional. A common translation moves the three balls with their common fields, so $h_j=\cos\theta$ is in the kernel; here $q^0_n=0$ for $n\neq1$. Now let $G_n(r_j)\neq0$ for all $n,j$, so that $n_1=0$ and (8.2) holds for all $n\geq1$. Let $q$ belong to a kernel element, and suppose $q^0_N\neq0$ with $N\ne1$ the largest such index within its parity class (the parity classes of $q^0$ decouple). Row $N+1$ reads $q^1_{N+1}=c_{N+1}^-U_{N+1}(r_j)q^0_N$ for $j=1,2,3$; so $U_{N+1}(r_2)=U_{N+1}(r_3)$ with $N+1=1$ or $N+1\geq3$, contrary to the assumption. So $q^0$ has at most the entry $q_1^0$, and $h_j=(q_1^0/G_1(r_j))\cos\theta$; here $G_1(r_j)=-Y_0(r_j)r_j^p$ is $-1$ ($d=2$), resp. $A$ ($d=3$), for all three radii.

(iii) For $n\geq n_0$ Cramer's rule gives from (8.2) $q^0_{n-1}=B_n(\eta_n,\zeta_n)$ and $q^0_{n+1}=A_n(\eta_n,\zeta_n)$,
$$B_n=-\frac{(V_n(r_3)-V_n(r_1))\eta_n-(V_n(r_2)-V_n(r_1))\zeta_n}{c_n^-\det M_n},\qquad A_n=-\frac{(U_n(r_2)-U_n(r_1))\zeta_n-(U_n(r_3)-U_n(r_1))\eta_n}{c_n^+\det M_n}.$$
So $q_m^0$ is determined twice, and $\Lambda_m(y,z):=B_{m+1}(\eta_{m+1},\zeta_{m+1})-A_{m-1}(\eta_{m-1},\zeta_{m-1})$ vanishes on the range for $m\ge n_0+1$. As $\det M_{m+1}\neq0$, the numbers $V_{m+1}(r_j)$ are not all equal, so $\Lambda_m$ depends non-trivially on $(y^1_{m+1},z^1_{m+1})$, and it does not depend on $(y_l^1,z_l^1)$ for $l>m+1$; so the $\Lambda_m$ are linearly independent. They are continuous.
Conversely, let $\Lambda_m=0$ for all $m\geq n_0+1$ and define $q_m^0$ for $m\ge n_0-1$ by these formulas. Since $M_n$ converges to an invertible matrix, $|q^0_{n\pm1}|\le c(|\eta_n|+|\zeta_n|)$, so the corresponding sequences $h_{j,m}$, $m\geq n_0-1$ (obtained from $q_m^0$, $q_m^0-y_m^0$, $q_m^0-z_m^0$ for $j=1,2,3$), have finite norm in $\mathcal X_j$, and all equations with $n\geq n_0$ hold with $q_n^1$ given by the first row of (8.2). The finitely many equations with $n<n_0$ for the finitely many remaining unknowns $h_{j,m}$, $m\leq n_0-2$, are solvable if and only if finitely many continuous linear functionals of $(y,z)$ vanish. So the range is closed.
Finally, the linear map $(\eta_n,\zeta_n)\mapsto(A_n,B_n)$ has the determinant $-1/(c_n^+c_n^-\det M_n)$, so for $n\geq n_0$ it is invertible, and its inverse is bounded uniformly in $n$. Given $(\lambda_m)$, put $y^0=z^0=0$ and choose $(y_n^1,z_n^1)=(\eta_n,\zeta_n)$ with $A_n=0$, $B_n=\lambda_{n-1}$ for $n\geq n_0+2$ and $(y_n^1,z_n^1)=0$ for $n<n_0+2$. Then $(y,z)\in\mathcal Y\times\mathcal Y$ and $\Lambda_m=B_{m+1}-A_{m-1}=\lambda_m$ for $m\ge n_0+1$. ∎

*Remark (general shapes).* For $d=3$ split (8.1) into azimuthal components. For the azimuthal index $\mathsf m$ only orders $n\geq|\mathsf m|$ occur, and (8.2) holds with the same matrices $M_n$; the numbers $c_n^\mp$ depend on $\mathsf m$, they are positive except that $c_{|\mathsf m|}^-=0$. If $|\mathsf m|\geq n_0$, then row $n=|\mathsf m|$ consists of three equations for the two numbers $q^1_{|\mathsf m|}$, $q^0_{|\mathsf m|+1}$; this is one condition on the data. The rows $n>|\mathsf m|$ give the conditions $\Lambda_l=0$, $l\geq|\mathsf m|+1$, as above. So there is exactly one condition for every pair $(l,\mathsf m)$ with $l\geq|\mathsf m|\geq n_0$; and for each of the finitely many indices $|\mathsf m|<n_0$ there is one condition for every order up to finitely many. In this sense the defect is one real function on the sphere. (For $d=2$ the two components are the even and the odd functions of $\theta$.) For $d=3$ the range is not closed in the analogous norms, because $c_{|\mathsf m|+1}^-=(2|\mathsf m|+3)^{-1/2}\to0$ as $|\mathsf m|\to\infty$; this plays no role here.

### 8.3 Sources of additional freedom
The first row of the following table is part of Theorem D. The other rows are counts of unknowns and equations, not theorems.

| source | what it adds | effect |
|---|---|---|
| $q,k,\lambda$, translations, mean radii | finitely many numbers | cannot remove infinitely many conditions $\Lambda_m=0$ |
| a static resonance $\mu_n(r_j)=0$, $n\ge2$ (excluded in 8.1) | one amplitude for each resonance; at most finitely many resonances at three given radii | changes finitely many rows and unknowns, so the count of 8.2 changes by a finite number only; at matched triples with $r_3<z_{16}$ there is no resonance (Proposition 5.1) |
| the shape of the innermost domain | already counted ($h_1$ is a full function) | – |
| finite symmetry group of order $g$ acting on the incident wave (including conjugation combined with $x_1\mapsto-x_1$) | $N$ domains permuted by the group: $N/g$ shapes, $2/g$ fields, $2N/g$ equations (in units of one real function) | deficit $(N-2)/g$: zero only for $N=2$ |

The table explains why we do not see a modification of the method of [WY] that produces a third domain: it needs a mechanism that supplies one free real *function*, or one that makes one of the six boundary equations redundant.

---

## 9. Scope: what is and what is not settled

**Settled** (under the stated hypotheses, for $d=2$ and $d=3$):

* The mechanism of [WY] (small perturbations of concentric balls with non-resonant radii, large contrast) does not produce a third domain, apart from finitely many pairs $(\lambda,r)$ for each range $[1/S,S]$ of radii, for which this is not decided. For the far fields of [WY] themselves there is no such exception (for $d=3$, $\lambda>1$ under condition (H)): a Wu–Yang far field has exactly the two known near-spherical realizations with radii in $[1/S,S]$ (Theorem B). For every $\lambda>0$ no three different near-spherical domains with radii in $[1/S,S]$ share a far field when $q$ is large, provided that one of the three radii lies in a given compact set of non-resonant radii $r$ with $(\lambda,r)\notin\mathcal E(S)$; the set $\mathcal E(S)$ is finite (Theorem A(a); how large depends on $\lambda$, $S$ and the compact set). If all three radii are regular, only the triples close to three matched balls whose largest radius is $>51$ (in units of $1/(k\sqrt q)$) have to be excluded (Theorem A(b)).
* For $\lambda=1$ it is enough that one of the three domains is close to a sphere with radius in a given compact set of non-resonant radii, if each of the other two is near-spherical with radius in $[1/S,S]$ or belongs to $\mathcal K(S,\eta_0)$ (Theorem A(c)).
* For $\lambda$ outside a finite set (depending on $S$) a resonance does not provide a third domain with a different radius in the situation of [WY]: if the far field is symmetric about the incident direction, then for large $q$ any three different near-spherical domains with this far field and radii in $[1/S,S]$ are close to one and the same resonant sphere (Proposition 7.7).
* If $(q,\lambda)$ stays in a compact subset of $(0,\infty)^2$ without $(1,1)$ and the radii stay in a compact subset of $(0,\infty)$, near-spherical domains with a common far field are close to one and the same ball, so the matching of different radii used in [WY] is not available; at regular parameters even two different near-spherical domains do not share a far field (Proposition 6.1).
* The reason is a missing function: three domains give six real boundary equations for five unknown real functions (three shapes, two real fields), and at three concentric balls with non-resonant radii and common static fields the linearized problem for axisymmetric shapes misses, up to finitely many numbers, exactly one real number for each angular order (Theorem D). Finitely many parameters cannot repair this.

**Not settled:**

* The question of PC-091502 itself. For $\lambda\neq1$ we do not exclude a triple as soon as one of the three domains is not near-spherical; in particular we do not exclude that the far field of a Wu–Yang pair has a third realization that is not near-spherical. (If such realizations $D^k$ of uniformly bounded geometry exist for pairs with $\tau_k,\varepsilon_k\to0$, then by Lemma 7.1 and Theorem B(a) they converge, for a subsequence, to a domain that is not a ball and has the same static fields $E_0,E_1$ as $B_r$ and $B_R$. We do not know whether such a domain exists for $\lambda\neq1$; for $\lambda=1$ it does not, if $1$ is not a Dirichlet eigenvalue, by Lemma 7.3.) For $\lambda=1$ we do not exclude triples in which no domain is close to a sphere of non-resonant radius (apart from the case of Proposition 7.7), nor triples in which one domain is and another one is neither near-spherical nor in $\mathcal K(S,\eta_0)$ (bounded geometry, distance from the Dirichlet spectrum). Nor do we exclude a mechanism of a different kind.
* Near-spherical triples at large $q$ in which each of the three radii is close to a resonant value, except in the situation of Proposition 7.7. Open are three domains near one and the same resonant sphere, far fields that are not symmetric about the incident direction, and the finitely many $\lambda\in\Lambda(S)\cup\Lambda_4(S)$ (these include $\lambda=1$ if $S\geq7.0156$ for $d=2$, $S\geq7.7253$ for $d=3$).
* Near-spherical domains for bounded $q$ at the parameters excluded in Proposition 6.1(c) and in the limits $q\to0$, $\lambda\to0$, $\lambda\to\infty$, $(q,\lambda)\to(1,1)$ and $\lambda\to1$ with $\lambda\neq1$.
* The finitely many pairs $(\lambda,r)\in\mathcal E(S)$. By the proof of Theorem A(a) (see the paragraph after it in Section 7.2) only the following configurations are open there. *Type (i):* near-spherical triples in which two domains are close to one sphere $|x|=s$ whose radius violates $(I_s)$, and the third one is close to a sphere (possibly the same one) with the same static fields.
* *Type (ii):* near-spherical triples close to three matched balls with a radius larger than $51$. The proofs of Theorem A(a), (b) work for every matched triple that satisfies (N1)–(N5); by Lemma 5.3 there are finitely many matched triples for every bound on the radii.
* Near-spherical triples whose rescaled radii $k\sqrt q\,s$ do not stay in a fixed compact subset of $(0,\infty)$, for example three inclusions of fixed size with $q\to\infty$.
* Uniformity: $\delta$ and $q_0$ are not explicit. Uniformity in $\lambda$ is proved only for compact sets of parameters as described in Theorem A(b) and after Theorem A. So for large $q$ the limits $\lambda\to1$ (with $\lambda\neq1$), $\lambda\to0$ and $\lambda\to\infty$ are not covered.

**What a construction by perturbation of three concentric balls would need.** Theorem D indicates: one more free real function, or a structural reason why one of the six boundary equations follows from the others. We looked for such a reason in symmetries (including complex conjugation combined with $x_1\mapsto-x_1$), in additional static resonances, and in the constructions of the related papers on variable media and on sound-soft obstacles (see the references), and found none (Section 8.3). This is a statement about our search, not a theorem.

---

## 10. Reproduction

Python 3.12 with numpy, scipy, sympy, mpmath and `python-flint` (Arb; `pip install --user python-flint`). All paths are relative to the root of the deliverable. Do not run the programs with `python -O`: rigorous checks are `assert` statements. `cert_triples.py` must be used with at most 16 branches, because the constants of Lemma 5.2(iii) are proved for $r_3<z_{16}$. (Two comment lines of this program, on the index range of its list of zeros, are out of date. The file was not edited after the run, so that its md5 agrees with the stored outputs.)

| what | command | time | stored output |
|---|---|---|---|
| Proposition 5.1 (the only computation used in the proof of a theorem; needed for the last sentence of Theorem A(a) and for Theorem A(b) with $\lambda\in\Lambda_3$) | `python3 code/cert_triples.py 2 16 i 2` ($i=0,1$), `python3 code/cert_triples.py 3 16 i 6` ($i=0,\dots,5$), output to files `PREFIX_d2_i.txt`, `PREFIX_d3_i.txt`; then `python3 code/cert_summary.py PREFIX` (stored run: `data/cert_final/cert16`) | 1.9 CPU hours in 8 processes | `data/cert_final/` (each file starts with the md5 of the code) |
| the same for the first 7 branches (35 index triples per dimension) | `python3 code/cert_triples.py d 7 i 6`, $i=0,\dots,5$ | about 2 min on 12 cores | – |
| existence of a matched triple for $d=2$ and $d=3$ (Arb, Krawczyk test): $\Lambda_3\neq\emptyset$, the bound 3 in Theorem C is attained | `python3 code/cert_existence.py` | seconds | `data/checks/` |
| identities of Section 2 (sympy) | `python3 code/check_T1.py` | seconds | `data/checks/` |
| turning points in Section 2.3–2.4 for random $(\lambda,C)$ | `python3 code/check_T1_shape.py seed 2500` | 1 min | `data/checks/` |
| $A'=\mp G_0$, $C'=K_1^-$, multipliers, limits (1.4), relations (5.3), Lemma 3.4 | `python3 code/check_T3.py` | seconds | `data/checks/` |
| forms $B_i$ against the multipliers (1.3) at radii with $b_n(s)\mu_n(s)\neq0$, identity (7.3) | `python3 code/check_H.py` | seconds | `data/checks/` |
| forms $B_i$ against formula (3.4), also at radii with $\mu_N(s)=0$ or $b_N(s)=0$ | `python3 code/check_resonant_forms.py` | 30 s | `data/checks/` |
| example for (H) | `python3 code/check_H_example.py` | seconds | `data/checks/` |
| 22 concrete admissible pairs, (H) for those with $d=3$, $\lambda>1$ (Arb, Section 7.3; used in no proof) | `python3 code/cert_admissible.py` | seconds | `data/checks/` |
| Section 7.6: formulas (7.5)–(7.7), functions $R_i$, $g_j\not\equiv0$; list of the $\lambda$ of Lemma 7.6 for $S=8$, $l\le8$; common fields for $\lambda=1$ (floating point) | `python3 code/check_resonant_radii.py 8 8` | 30 s | `data/checks/` |
| Lemma 3.5 (sympy); list of the solutions of (3.7) with $0.3\le s\le12$, $N\leq40$; for $d=2$, $N\geq2$ the additional condition for a violation of $(I_s)$ (floating point) | `python3 code/check_exceptional.py 12 40` | 30 s | `data/checks/` |
| search for a second radius with the same $(A,C)$ for each of these solutions (floating point) | `python3 code/list_exceptional_pairs.py 12 40` | 1 min | `data/checks/` |
| constants of Lemma 5.2, test on 70 triples | `python3 code/check_lemma52.py` | seconds | `data/checks/` |
| formulas of Lemma 5.3 (sympy), inequality of Step 1 on 70 triples | `python3 code/check_lemma53.py` | seconds | `data/checks/` |
| inequality of Step 1 of Lemma 5.3 on all $2\times560$ triples | `python3 code/check_lemma53_all.py 2 i 3` ($i=0,1,2$), `python3 code/check_lemma53_all.py 3 i 5` ($i=0,\dots,4$) | 1 min on 8 cores | `data/checks/check_lemma53_all.txt` |
| derivation of (1.3) (sympy); asymptotics in Proposition 6.1 | `python3 code/check_response.py`, `python3 code/check_ball_coefficients.py`, `python3 code/check_fixed_q.py` | seconds | `data/checks/` |
| list of matched triples in the first 7 branches (floating point) | `python3 code/find_triples.py d 7 0 1` | minutes | `data/btriples_d2.txt`, `data/btriples_d3.txt` |
| numerical illustration below | `python3 code/run_illustration.py d triple N eps [maxsteps]`, `python3 code/run_illustration.py d wy N eps` | up to 1.5 min each | `data/illustration.txt` |
| a Wu–Yang pair with 40 orders | `python3 code/run_match.py 3 7.38089361,10.74874066 0.13394733 40 1e-3 5e-4` | 1 min | `data/pair_example_*.txt` |

**Numerical illustration (floating point, not used in any proof).** `code/run_illustration.py` looks for axisymmetric domains with *one* common exterior field near given concentric balls. It uses $N$ angular orders and minimizes the root-mean-square residual of all transmission conditions by damped least squares. For three domains near the smallest matched triples (Section 2.4, remark (1)), the smallest residual divided by $\varpi$ ($\varepsilon^2$ for $d=3$, $\varepsilon/|\log\varepsilon|$ for $d=2$) is

| $d$ | $N$ | $\varepsilon$ | nonlinear equations | equations linearized at the balls |
|---|---|---|---|---|
| 3 | 14 | $10^{-3}$ | 38.5 | 38.2 |
| 3 | 14 | $10^{-5}$ | 38.2 | 38.2 |
| 3 | 20 | $10^{-5}$ | 38.1 | 38.1 |
| 2 | 20 | $10^{-4}$ | 3.72 | 3.41 |
| 2 | 20 | $10^{-5}$ | 3.20 | 3.20 |
| 2 | 14 | $10^{-6}$ | 3.07 | 3.07 |
| 2 | 20 | $10^{-6}$ | 3.07 | 3.07 |
| 3 | 26 | $10^{-3}$ | 37.0 | 38.1 |
| 3 | 32 | $10^{-3}$ | 35.7 | 38.1 |
| 3 | 40 | $10^{-3}$ | 34.3 | 38.1 |

(The last two rows need up to 340 steps: last argument 500 of the program.) For $N=14,20$ and small $\varepsilon$ the residual agrees with the value of the linearized equations. This value is proportional to the forcing $\varpi$ (for $d=2$ up to a factor $1+O(1/|\log\varepsilon|)$) and hardly depends on $N$. For larger $N$ the residual of the nonlinear equations decreases slowly, because the least-squares solution then uses high-order shape coefficients of the innermost domain that are not small in $C^2$; such shapes are outside the class considered in Theorem 4.1. (`data/illustration.txt` contains further runs. For $d=2$ and $\varepsilon=10^{-3}$ the logarithm is not yet small, and the nonlinear value, $5.16$ for $N=14$ and $5.03$ for $N=40$, is larger than the linear one, $3.84$. A reviewer obtained $38.0$ and $3.07$ for the linear value from the static multipliers of Section 1.1: `reviews/scratch_final2/d6_triple_output.txt`.) For a Wu–Yang pair the same program with $\varepsilon=2\cdot10^{-3}$ gives $0.028,\ 2.6\cdot10^{-4},\ 3.8\cdot10^{-6}$ ($d=3$) and $0.10,\ 0.011,\ 3.6\cdot10^{-4}$ ($d=2$) for $N=14,20,26$: it decreases by a factor between $9$ and $105$ from one $N$ to the next.

**Working notes and reviews.** `solution/notes/` contains the notes from which this text was written; they are superseded by this document. `reviews/` contains the reports of the reviewers with their check scripts. All reviewers were separate AI agents with a fresh context; no human expert has checked this text yet.

---

## References

Only sources that were opened are listed.

* [WY] Chengyu Wu, Jiaqing Yang, *Nonuniqueness in inverse scattering from a single plane wave: II. Homogeneous media*, arXiv:2612.38270v2, <https://arxiv.org/abs/2612.38270>. Used: Lemma 4.1 (multipliers), Lemma 3.10, Lemmas 4.3, 4.4, Theorem 4.6 and its proof, Section 5 (for Remark 7.5). Version 2 still asks "Can three distinct domains in this class give the same g?".
* Chengyu Wu, Jiaqing Yang, *Nonuniqueness in inverse scattering from a single plane wave: I. Schiffer's problem*, <https://arxiv.org/abs/2612.38266>. Background (sound-soft obstacles).
* Peijie Yin, *Nonuniqueness in planar inverse obstacle scattering for a single incident plane wave*, <https://arxiv.org/abs/2612.35174>. Background.
* Huaian Diao, Hongyu Liu, Longyue Tao, *Geometric rigidity and flexibility in inverse obstacle scattering from a single far-field pattern*, <https://arxiv.org/abs/2612.39303>. Background.
* Huaian Diao, Xiaoxu Fei, Hongyu Liu, *Uncountably Many Smooth Acoustic Media with Strictly Convex Supports Sharing a Nonzero Far-Field Pattern for a Single Plane Wave*, <https://arxiv.org/abs/2612.41111>. Background (variable media).
* Fioralba Cakoni, Matthew J. Colbrook, Michael Levitin, George Stepaniants, *Families of non-spherical non-scattering domains in every dimension*, <https://arxiv.org/abs/2612.43882>. Background (zero far field, special incident waves).
* Abstract only (opened for the novelty check, nothing used): Rong Sun, Ganghua Yuan, *Stability of Shape identification in inverse medium scattering problems by a single far-field pattern*, <https://arxiv.org/abs/2612.40169>; Matthew J. Colbrook, George Stepaniants, *Strictly convex counterexamples to the Schiffer and Berenstein conjectures in every dimension*, <https://arxiv.org/abs/2612.38035>; Pu-Zhao Kow, Mikko Salo, Henrik Shahgholian, *When Waves Meet Free Boundaries: Obstacle and Bernoulli Problems in Scattering*, <https://arxiv.org/abs/2612.39069>; Kirill Lazebnik, Erik Lundberg, *Nonuniqueness of Simply Connected Quadrature Domains*, <https://arxiv.org/abs/2612.41371>; Huaian Diao, Yang Dong, *Radiationless acoustic sources with corners in divergence-form media and unique recovery from a single far-field pattern*, <https://arxiv.org/abs/2612.47888>; Huaian Diao, Yichong Lu, *Uniqueness and Lipschitz Stability in Inverse Obstacle Scattering from Finitely Many Random Far-Field Measurements*, <https://arxiv.org/abs/2612.47789>.
* Code repository <https://github.com/jma02/schiffers-problem> (read; nothing taken from it).

**Novelty.** Searched on 2026-12-31: (1) arXiv API, 02:43–02:46 UTC, queries on one-wave (non)uniqueness, inverse medium scattering, far-field patterns, Schiffer's problem, non-scattering domains (list in `log.md` and `solution/notes/M1_pair_and_novelty.md`); (2) arXiv listing pages of math.AP, math-ph, math.NA and physics.optics, 05:56–05:58 UTC, all announcements from 24 to 31 December 2026 (1230 entries; titles filtered with `code/arxlist.py`, abstracts of the closest papers opened); (3) arXiv API again, 07:20–07:21 UTC, 12 queries sorted by date (`code/arxsearch.sh`), entries submitted since 24 December 2026: nothing relevant beyond the papers in the list above. No paper was found that treats three homogeneous inclusions for one plane wave, neither a construction nor an obstruction. [WY], version 2, of 30 December 2026 lists the question as open. New here, as far as this search shows: Theorems A, B, D, Theorem 4.1, Lemmas 3.4, 3.5 and 5.3 and Propositions 5.1, 7.7 and 8.1. Theorem C and Proposition 6.1 are auxiliary statements; we did not find them in the sources that we opened, but we did not search for them separately. The multipliers of Section 1.2, the pair of matched radii and the pair construction are from [WY].

