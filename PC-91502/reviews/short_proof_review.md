**Overall verdict: PASS WITH FIXES. The proof of the Theorem is correct and complete (I re-derived every step and found no mathematical gap); six small text corrections are required, the two important ones being the citation in the Corollary (what is used is in the proof, not in the statement, of [WY, Theorem 4.6]) and the title (it omits the Dirichlet-spectrum condition and so claims more than is proved).**

Reviewed file: `solution/short_proof_lambda1.md` (md5 `e78a3e2fd85d763e094b83fe7ad58b10`). Scratch programs: `reviews/scratch_short/`. Notation as in the note; $p=d-2$.

| item | verdict |
|---|---|
| 1. Statement, Corollary | PASS WITH FIXES (fixes 1, 2) |
| 2. Section 0, Lemma 1 | PASS |
| 3. Section 2 | PASS WITH FIXES (fixes 3, 4; nothing is wrong, one topological fact is missing and $T$ is used twice) |
| 4. Section 3 | PASS |
| 5. Section 4 | PASS |
| 6. Section 5 | PASS |
| 7. Section 6, relation to `solution.md` | PASS WITH FIXES (fixes 5, 6; remarks only, the proof is not touched) |

---

## Item 1. Statement and Corollary: PASS WITH FIXES

**Hypotheses.** With $x'=k\sqrt q\,x$ the problem becomes (1), $\varepsilon^2=1/q$; for $\lambda=1$ value and gradient are continuous, so $U\in C^1\cap W^{2,p}_{loc}$. The class $\mathcal K(S,\eta_0)$ is invariant under rotations and translations; this is what allows $e\to e_1$ and centre of $D_1$ $\to0$.
Condition (2) is used exactly as stated: $b_{n-1}(r)\ne0$ for $n\ge1$ and $\cos r\neq0$ ($d=3$) for the injectivity of $1-N$; $b_1(r)\ne0$ for $m_0\neq0$ and for the choice of $T$; $b_n(r)\neq0$ for all $n$ for the Dirichlet problem in Section 5 when $s=r$.
The class is compact modulo translations: a single graph with slope $\le S$ in every ball of radius $1/S$ about a boundary point excludes two sheets at distance $<c(S)$, because both would project onto overlapping balls of the hyperplane. So no degeneration occurs in the limit.

**(2.6) of [WY] at $\lambda=1$ is (2).** I checked in the TeX source that the label `eq:regular` is number (2.6): $b_n(s)\ne0$, $\mu_n(s)\neq0$ $(n\ge0)$, $\mu_n=n+p+\lambda s b_n'/b_n$. For $\lambda=1$: $\mu_n=s\,b_{n-1}/b_n$ $(n\ge1)$, $\mu_0=-sJ_1/J_0$ ($d=2$), $\mu_0=\cos s/j_0(s)$ ($d=3$). So (2.6) $\Leftrightarrow$ (2), in both dimensions.

**[WY, Theorem 4.6]** starts from an "admissible pair", which is defined separately for $\lambda\ne1$ and $\lambda=1$; so $\lambda=1$ is covered. (2.6) at both radii is part of the definition. $D_1\Subset D_2$, so the domains are different. Such pairs exist for $\lambda=1$ by [WY, Theorem 5.1]; I also found some numerically, e.g. $d=2$: $r=2.5191118$, $R=6.8795265$, $C=-49.2303$; $d=3$: $r=6.3992296$, $R=10.7766207$, $C=-1296.747$. In both cases (2) holds at both radii and $1$ has distance $\geq0.023$ from the Dirichlet spectra of both balls.

**What the statement of Theorem 4.6 does not contain (fix 2).** It gives continuity of the radial functions in $C^2(S^{d-1})$ only, and equality of the far fields only for $(\tau,\varepsilon)\in I\times(0,\varepsilon_0)$ with some interval $I\subset(0,\infty)$. The note uses $C^{2,\alpha}$ and "all small $|\tau|$, $\varepsilon$". Both follow from the *proof*: the fixed point tends to $0$ in the space with weights $(1+n)^4\omega^n$, so the boundary curves converge in $C^4$ of the angle ([WY], proof of Lemma 3.2), hence the radial functions converge in $C^{2,1}(S^{d-1})$. (For $d=3$, near a pole, $F(x)=f(|x|)$ with $f\in C^3$ even has $D^2F=\frac{f'}\rho I+(f''-\frac{f'}\rho)\hat x\otimes\hat x$, which is Lipschitz with constant $\le c\|f'''\|_\infty$.) $\mathcal F=0$ gives equal far fields for every small $(\tau,\varepsilon)$ with $\varepsilon>0$ ([WY, Lemma 3.10] and the end of the proof of Theorem 4.6). Section 7.3(i), (ii) of `solution.md` says this correctly.

**Corollary.** $\mathcal K(S,\eta_0)$ increases with $S$ and $1/\eta_0$. $D_2(\tau,\varepsilon)\to B_R$ and $b_n(R)\neq0$ for all $n$, so $D_2(\tau,\varepsilon)$ and the further domain $D$ lie in one class $\mathcal K(S',\eta_0')$ that depends on $S,\eta_0,R$ only. The Theorem with $K=\{r\}$ says that two of $D_1,D_2,D$ are equal; since $D_1\neq D_2$, $D\in\{D_1,D_2\}$. No circularity: first $S',\eta_0'$, then $\delta,q_0$, then $\tau,\varepsilon$.
*Consistency test:* the Corollary implies that for $\lambda=1$ the far field is injective in $\tau$. [WY, Proposition 4.7] has this under $G_{0,0}(r)\neq0$, and for $\lambda=1$ indeed $G_{0,0}(r)=rF_r^2\neq0$.

**Title (fix 1).** "no third realization of bounded geometry" is not proved: a third domain of bounded geometry for which $1$ is (nearly) a Dirichlet eigenvalue is not excluded, see also Section 9 of `solution.md`.

## Item 2. Section 0 and Lemma 1: PASS

*Section 0.* $U_{D+a}(x)=e^{i\varepsilon a_1}U_D(x-a)$, so a common translation multiplies all far fields by $e^{i\varepsilon a\cdot(e_1-\hat x)}$. Correct.

*$N_k\to N$:* $\|N_k-N\|\le\sup_x\int_{D_1^k\triangle B_r}|G(x-y)|dy\to0$.

*Injectivity of $1-N$.* $f=Nf$ is the potential of a density in $B_r$, so its order-$n$ part outside is $c'\rho^{-(n+p)}$, $n\ge1$. Matching gives $c\,(rb_n'+(n+p)b_n)(r)=c\,r\,b_{n-1}(r)=0$. Order 0, $d=3$: $\rho f$ is constant outside, so $c(\rho j_0)'(r)=c\cos r=0$. Order 0, $d=2$: outside $f=m\,G(\rho)$ with $m=\int_{B_r}f=-2\pi r\,c\,b_0'(r)=2\pi c\,r\,b_1(r)$; the values give $c\,(b_0+rb_1\log\frac rT)(r)=0$. A suitable $T$ exists because $b_1(r)\neq0$. Then $f=0$ in $B_r$, hence everywhere.

*$E_0,E_1$.* $e_0=c_0b_0$ in $B_r$ with $c_0\ne0$; $m_0=c_0b_1(r)|\partial B_r|\neq0$. For $d=2$: $-\frac{2\pi}{m_0}e_0=\log\rho-A$ with $A=\log T+\frac{2\pi}{m_0}$. Explicitly (independent of $T$)
$d=2$: $A=\log r+\frac{b_0}{rb_1}$, $C=r\big(\frac{2b_1}{b_0}-r\big)$; $\;d=3$: $A=\tan r-r=\frac{r^2b_1(r)}{\cos r}\neq0$, $C=3r-3r^2\cot r-r^3$.

*$d=3$.* $\Phi_\varepsilon-G-\frac{i\varepsilon}{4\pi}=O(\varepsilon^2)$; the factor $1-\varepsilon^2$ costs $O(\varepsilon^2\|U\|)$. $m_k=m_0^k+O(\varepsilon)$ with $m_0^k$ real gives $\operatorname{Im}m_k=O(\varepsilon)$, so $\operatorname{Re}U=e_0^k+O(\varepsilon^2)$, and $\operatorname{Re}(\beta_kU)=\varepsilon^{-1}\operatorname{Im}U-\frac{m_0^k}{4\pi}\operatorname{Re}U=e_1^k+O(\varepsilon)$.

*$d=2$.* $\frac i4H_0^{(1)}(z)=\frac i4-\frac1{2\pi}(\log\frac z2+\gamma_E)+O(z^2|\log z|)$ gives $G+L$. $\|U\|\le c(|M|+\varepsilon)$; $m_k=Mm_0^k+i\varepsilon m_1^k+O(\varepsilon^2|\log\varepsilon|(1+|M|))$; inserting: $M(1-Lm_0^k)=1+O(\varepsilon|\log\varepsilon|)+O(\varepsilon^2\log^2\varepsilon)|M|$. So $|M|\sim c/|\log\varepsilon|$, $\operatorname{Re}M^{-1}=1-m_0^k\operatorname{Re}L+o(1)$, $\operatorname{Im}M^{-1}\to-m_0/4$. The coefficient of $e_0^k$ in $M^{-1}U$ is exactly 1, hence real, so $\operatorname{Im}(M^{-1}U)=\varepsilon\operatorname{Re}(M^{-1})e_1^k+O(\varepsilon^2\log^2\varepsilon)$. Both limits are right. Far field: $m_k+O(\varepsilon\|U\|)=M(m_0+o(1))$ because $\varepsilon=o(|M|)$.

*Computer:* exact partial-wave solutions for balls ($d=2,3$, two radii each, $\varepsilon=10^{-1}\dots10^{-8}$) confirm both limits with the predicted rates, $|M||\log\varepsilon|\to$ const and $\operatorname{Im}M^{-1}\to-m_0/4$ (`c6_lemma1.py`); the same limits for non-circular $D_1^k\to B_r$, $d=2$, with $m_k$ from quadrature (`c10_lemma1_nonball.py`).

## Item 3. Section 2: PASS WITH FIXES

*Closures intersect.* If they were disjoint, the complement of $\overline{D_1^k}\cup\overline{D_j^k}$ would be connected (Alexander duality: two disjoint compact sets with connected complements). Then $U_1^s=U_j^s$ on the overlap of the two exteriors, whose union is $\mathbb R^d$; the glued function is an entire outgoing solution, so $0$. The topological fact is needed and is not mentioned (fix 3).

*Boundedness.* If $N_k=\sup_{B_{T+1}}|V|\to\infty$ (subsequence), then $V/N_k\to0$ uniformly on $T\le|x|\le T+1$, so the supremum is attained in $B_T$ and survives in the $C^1$ limit $\Psi$: $\sup_{B_T}|\Psi|=1$. $\Psi\in W^{2,p}$, $\Delta\Psi+\chi_{D_j^*}\Psi=0$, $\Psi=0$ near $|x|=T+\frac14$: unique continuation gives $\Psi=0$, a contradiction. It does not matter that $|\alpha_k|,|\beta_k|\to\infty$.

*Identification of the limits.* $(\mathbb R^d\setminus\overline{D_j^*})\setminus\{0\}$ is connected, both functions are harmonic there and agree near $|x|=T>r$. Correct. Only the unbounded component of the complement of $\overline{D_1^k}\cup\overline{D_j^k}$ is used, so bounded components do no harm.

*$0\in D_j^*$.* $E_{0,j}$ is bounded, $E_0$ is unbounded at $0$ ($A\ne0$ if $d=3$), and the complement of $D_j^*$ is the closure of the exterior. Correct.

*Notation:* $T$ is the length in the logarithm in Section 1 and the radius of the large ball in Section 2 (fix 4).

## Item 4. Section 3: PASS

$w=\mathsf LE_{0,j}\in W^{1,p}(D_j^*)$ is continuous up to the boundary, $(\Delta+1)w=0$, and on $\partial D_j^*$ (which does not contain $0$) $\nabla E_{0,j}=\nabla E_0$, so $w=\mathsf LE_0=0$ there; hence $w\in H^1_0$ and $w=0$. All rotation fields together make $E_{0,j}$ radial near $0\in D_j^*$, so it is $c\,b_0(\rho)$ there and, since $D_j^*$ is connected, in $D_j^*$. On $\partial D_j^*$: $c\,b_0(\rho)=E_0(\rho)$, $c\,b_0'(\rho)=E_0'(\rho)$. $\partial D_j^*$ is connected because $D_j^*$ is bounded, connected and has connected exterior, so $I$ is a point or an interval. An interval would give $c\,b_0\equiv E_0$ on $(0,\infty)$ and $E_0=(\Delta+1)E_0=0$. So $\partial D_j^*\subset\{|x|=s_j\}$; $B_{s_j}$ contains no boundary point and contains $0$, so $D_j^*=B_{s_j}$.
Compatibility of $s_j$: order-0 part of $E_{0,j}$ and $\cos\theta$-part of $E_{1,j}$, $C^1$ matching at $\rho=s_j$; if $s_j<r$, $E_0$ and $X$ are the harmonic continuations, as the note says. $r$ is compatible by Lemma 1.

## Item 5. Section 4: PASS

*Elimination* (hand and sympy): $d=2$: $c_0=-\frac1{sb_1}$, $c_1b_0=2$, $\frac{b_0}{b_1}=\frac2X$, so $\log s-A=-\frac2{s^2+C}$. $d=3$: $c_0=\frac A{s^2b_1}$, $c_1b_0=3$, $\frac{b_0}{b_1}=\frac3X$, so $1+\frac As=\frac{3A}{s^3+C}$, i.e. $H(s)=-\frac1A$. In both cases $b_0,b_1,X\neq0$ at $s$.

*Second derivation of the counts.*
$d=2$: $\psi'(x)=0\Leftrightarrow(x+C)^2=4x$. For $C=-M$: $x=(\sqrt{1+M}\mp1)^2$, one critical point on each side of $M$; together with "not on both sides" at most two solutions. For $C>0$: $x=(1\pm\sqrt{1-C})^2<4$ (none if $C>1$), so $\psi$ increases on $[4,\infty)$.
$d=3$: $H(s)=-\frac1A\Leftrightarrow s^4+As^3+(C-3A)s+AC=0$. For $C<0$ the signs are $+,+,-,-$ or $+,-,?,+$; for $C=0$ the cubic $s^3+As^2-3A$: at most two positive roots (Descartes). For $C>0$: $H'(s)=0\Leftrightarrow s^2(3-s)=C$, so all critical points are $<3$.
These agree with the note. All monotonicity and convexity claims of the note are correct: $\frac{d}{dx}(2x\psi')=\frac{4(x+M)}{(x-M)^3}$, $H''=\frac2{s^3}+\frac{18s}{(M-s^3)^2}+\frac{54s^4}{(M-s^3)^3}$, $\frac d{ds}\frac{s^2}{s^3-M}=-\frac{s(s^3+2M)}{(s^3-M)^2}$. "Not on both sides of $M$": $\psi(x)<\frac12\log x<\frac12\log y<\psi(y)$ and $H(s)>\frac1s>\frac1t>H(t)$, correct.

*Thresholds.* $\frac1{2x}-\frac2{x^2}=\frac{x-4}{2x^2}\ge0$ for $x\ge4$; $-1+\frac9{s^2}\le0$ for $s\geq3$. First zeros of $b_1$: $3.8317>2$, $4.4934>3$.

*$d_1$ decreasing.* Green in $B_1$: $(s^2-t^2)\int w_sw_t=\oint(w_s\partial_\nu w_t-w_t\partial_\nu w_s)=b_1(s)b_1(t)(d_1(t)-d_1(s))\oint\cos^2\theta$; $w_sw_t>0$ a.e. as $b_1>0$ on $(0,t]$. Correct, also the sign.

*Computer.* (a) 1500 random radii per dimension: number of compatible radii in $(0,60]$ from the two Wronskian conditions, without using $\psi$ or $H$: never more than one, as expected for generic $r$ (`c2_count.py`; the single count 0 is round-off at $r=22.7605$, $4\cdot10^{-4}$ from a zero of $J_1$). (b) All matched pairs with radii $\le40$: 156 for $d=2$ and 156 for $d=3$ (same numbers at two resolutions); radii $\le90$: 812 and 809. **No third radius in any case**; the nearest miss is a relative difference of $C$ of 0.145/0.206 (radii $\le40$) and 0.067/0.098 (radii $\leq90$) (`c3c_pairs_adaptive.py`). (c) In 32–40 digits (774 pairs for $d=3$, 194 for $d=2$): both radii on the same side of $s^d=M$ for $C<0$, always $s<2\le t$, resp. $s<3\le t$, for $C>0$, $\psi=A$ and $H=-1/A$ hold to $10^{-23}$, again no third radius (`c12*.py`). (d) The program of (a), run on the $2\times156$ pairs with radii $\le40$: never more than two (`c13*.py`; in 48 cases double precision loses the partner, which I then confirmed in 40 digits). (e) About 300,000 random $(A,C)$: at most two solutions for $C\leq0$; for $C>0$ up to three solutions of $\psi=A$, $H=-1/A$, but at most one $\ge2$, resp. $\geq3$ (`c4_algebraic.py`), and at most one solution of the $d_1$ equation in $(0,2)$, resp. $(0,3)$ (`c5_d1.py`). So the second argument (with $d_1$) is really needed for $C>0$, and it works.

## Item 6. Section 5: PASS

*Which two domains.* If $s=r=s_j$: $V\to$ the field $E_0$ of Lemma 1, $V'\to E_{0,j}$. If $s=s_2=s_3\neq r$: both limits are $E_0(\rho)$ outside $B_s$ and $c\,b_0(\rho)$ inside, with the same $c$ because $b_0(s)\ne0$. In all cases the far fields and the number $\alpha_k$ are the same, so $V=V'$ outside $D\cup D'$; this set is $\{\rho>\max(s+h,s+h')\}$, connected.

*$E_0(s)\neq0$.* $E_0(s)=c_0b_0(s)$, $c_0\ne0$. (It also follows from Section 4: $E_0(s)=-\frac2{s^2+C}$, resp. $\frac{3A}{s^3+C}$.)

*Dirichlet problem.* Pull back by $\Theta(\rho\omega)=(\rho+\chi(\rho)h'(\omega))\omega$: the operator converges to $\Delta+1$ in $\mathcal L(C^{2,\alpha'},C^{\alpha'})$, and for $B_s$ the problem is an isomorphism, since $1$ is not a Dirichlet eigenvalue of $B_s$ ($s=r$ by (2), $s=s_j$ by the class). A Neumann series gives unique solvability and the uniform constant. The extension operators are uniformly bounded as $D'\to B_s$.

*Identity (3).* $\Delta W+b_{D'}W=-(b_D-b_{D'})V$ and $b_D-b_{D'}=(1-\varepsilon^2)(\chi_D-\chi_{D'})$; $W\in W^{2,p}$ has compact support, so $(1-\varepsilon^2)\int(\chi_D-\chi_{D'})Vw=-\int W(\Delta w+b_{D'}w)$; the integrand vanishes in $D'$ (there $\Delta w+w=0$) and outside $D\cup D'$. Signs correct. *Computer:* the version with the additional boundary term on $|x|=T$, for two overlapping non-circular domains and their scattering solutions, holds to $3\cdot10^{-9}$ (`c8_identity3.py`).

*Right side.* For $\kappa(\omega)>0$ the outer end $(s+h)\omega$ is a limit of points outside $D\cup D'$, so $W=0$ there and $|W|\le\|\nabla W\|_\infty|\kappa|$; $\int_{D\setminus D'}\le c\|w\|_{C^2}\int\kappa^2$, and $\|w\|_{C^2}\le c\|\kappa\|_{C^{2,\alpha'}}\to0$.
*Left side.* $|w-\kappa(\omega)|\le\|\nabla w\|_\infty|\kappa(\omega)|$ on the ray, oriented length $\kappa(\omega)$: $\int\kappa\cdot\kappa\,(E_0(s)s^{d-1}+o(1))\,d\omega$. So $\kappa=0$. Correct; no estimate of high angular orders is needed, because the test function carries $\kappa$ itself.

## Item 7. Section 6 and the relation to `solution.md`: PASS WITH FIXES

*"Special case of Theorem A(c) and B(b)": correct.* In `solution.md` non-resonant means $b_1(s)\ne0$ and $\mu_n(s)\neq0$ for all $n\geq0$ ($\mu_n=\infty$ allowed). At $\lambda=1$, for $n\ge1$, $\mu_n(s)=0\Leftrightarrow b_{n-1}(s)=0$; so this is again (2). The class $\mathcal K(S,\eta_0)$ of Section 7.2 has the same definition. A(c) allows in addition that $D_2$, $D_3$ are near-spherical with any radius in $[1/S,S]$ (also with $b_n(s)=0$), so the Theorem is a proper special case. The Corollary *is* Theorem B(b).

*Bullets.* 1: consistent with Lemma 3.1 ($b_1\neq0$ is used in Lemma 3.2). 2: correct; for $\lambda\ne1$ the inner trace is $\mathsf LE^-=-(a\cdot\nu)(\lambda-1)\partial_\nu E^-$, $a$ = rotation field; the open question is stated in the same way in Section 9 of `solution.md`. 3: first sentence consistent with Theorem C and Lemma 5.3; second sentence incomplete (fix 5): Theorem 4.1 has hypotheses (N1)–(N5), which are verified only by computer and only for largest radius $<z_{16}\approx51$; larger triples are left open in Theorem A(a), (b). 4: finiteness consistent with Lemma 3.5; the words "first derivatives of $\kappa$" do not fit (3.5) and the form $B_i$ of `solution.md`, where the derivatives fall on $w$ (fix 6). 5: the count $6$ versus $5$ and $4=4$, and the reference to Theorem D, are consistent with Sections 8 and 9.

---

## Required fixes (exact sentence → replacement)

1. **Title** (claims more than is proved).
   "Short proof for $\lambda=1$: a Wu–Yang far field has no third realization of bounded geometry"
   → "Short proof for $\lambda=1$: a Wu–Yang far field has no third realization in the class $\mathcal K(S,\eta_0)$ (bounded geometry, $1$ away from the Dirichlet spectrum)".

2. **Corollary, proof** (not contained in the statement of the cited theorem).
   "$D_1(\tau,\varepsilon)$, $D_2(\tau,\varepsilon)$ converge to the balls of radius $r$, $R$ in $C^{2,\alpha}$ as $(\tau,\varepsilon)\to0$, and $1$ is not a Dirichlet eigenvalue of $B_R$ by (2)."
   → "The statement of [WY, Theorem 4.6] gives convergence to the balls of radius $r$, $R$ in $C^2$, and equal far fields for $\tau$ in some interval. Its proof gives more: the far fields are equal for all small $(\tau,\varepsilon)$ with $\varepsilon>0$ ([WY, Lemma 3.10]), and the boundary curves converge in $C^4$ of the angle, because the fixed point tends to $0$ in a space with weights $(1+n)^4\omega^n$, $\omega>1$. So $D_1(\tau,\varepsilon)$, $D_2(\tau,\varepsilon)$ converge in $C^{2,\alpha}$ as $(\tau,\varepsilon)\to0$ (Section 7.3(i), (ii) of `solution.md`). Moreover, $1$ is not a Dirichlet eigenvalue of $B_R$ by (2)."

3. **Section 2, first sentence, and Section 3** (standard topological facts used without mention).
   "If the closures of $D_1^k$ and $D_j^k$ were disjoint, the common scattered field would extend to an entire outgoing solution, i.e. it would be $0$, in contradiction to Lemma 1."
   → "If the closures of $D_1^k$ and $D_j^k$ were disjoint, the complement of their union would be connected (two disjoint compact sets with connected complements; Alexander duality). So the two scattered fields would agree there and together define an entire outgoing solution, i.e. they would be $0$, in contradiction to Lemma 1."
   And in Section 3: "$\partial D_j^*$ is connected, so $I$ is a point or an interval." → "$\partial D_j^*$ is connected, because $D_j^*$ is a bounded domain with connected exterior; so $I$ is a point or an interval."

4. **Section 2, notation** ($T$ is already the length in $G$ in Section 1; and Section 5 needs $B_{s+1}$ inside the ball of convergence).
   "So they intersect, all domains lie in a fixed ball $B_T$, and for a subsequence"
   → "So they intersect, all domains lie in $B_{P-1}$ for a fixed $P$, and for a subsequence", and $T\to P$ in the rest of Section 2 ($T\le|x|\le T+1$, $B_{T+1}$, $B_{T+1/2}$, $T<|x|<T+\frac12$, $|x|=T$).

5. **Section 6, third bullet** (Theorem 4.1 is conditional; its hypotheses are verified by computer and only for bounded radii).
   "There the obstruction comes from the two outer domains (Theorem 4.1)."
   → "There the obstruction comes from the two outer domains (Theorem 4.1); its hypotheses are verified with interval arithmetic if the largest of the three radii is $\le51$ (Proposition 5.1), and larger triples are left open."

6. **Section 6, fourth bullet** (does not match the form in `solution.md`).
   "Section 5: the form on the left side of (3) contains first derivatives of $\kappa$."
   → "Section 5: the form on the left side of (3) contains first derivatives of the test function $w$, so the choice $w=\kappa$ on $\partial D'$ no longer gives a definite form in $\kappa$; one needs another $w$ and a linear injectivity condition $(I_s)$."

Fixes 1 and 2 concern claims; 3 and 4 completeness and notation; 5 and 6 only the remarks on $\lambda\ne1$. None changes the proof of the Theorem.

## Optional improvements

a. Say "$0<\alpha<1$ is fixed", and in Section 0: "from now on $k$ is an index; the wave number does not appear in (1)".
b. Introduction: "The Theorem is a special case of Theorem A(c), the Corollary is Theorem B(b)", and that A(c) also allows near-spherical $D_2,D_3$ with resonant radii. "there the result is weaker" → "for $\lambda\neq1$ the result is weaker".
c. Lemma 1: "$T$ exists because $b_1(r)\neq0$"; give $A=\log T+2\pi/m_0$ for $d=2$; in the last line for $d=2$ add "because $m_k=Mm_0^k+O(\varepsilon)$ and $\varepsilon=o(|M|)$".
d. Definition of $\mathcal K(S,\eta_0)$: "graph of a function *in suitable Cartesian coordinates*", and "the class increases with $S$ and $1/\eta_0$" (used in the Corollary).
e. Corollary: mention that such pairs exist for $\lambda=1$ ([WY, Theorem 5.1]), e.g. the numerical values in item 1 above.
f. Section 5, third bullet: $E_0(s)=-\frac2{s^2+C}$, resp. $\frac{3A}{s^3+C}$, from Section 4 shows $E_0(s)\neq0$ at once.
g. Section 6, first bullet: "the statement is the same" (for $\lambda\neq1$ the volume potential contains $\nabla U$; the main text uses the weak form); $\mu_n=\infty$ is allowed; $b_1\neq0$ belongs to Lemma 3.2.
h. $M$ means $1+Lm_k$ in Section 1 and $-C$ in Section 4.
i. The proof shows more: if no $s\neq r$ is compatible with $(A(r),C(r))$, then for large $q$ a domain close to $B_r$ is the *only* domain in $\mathcal K(S,\eta_0)$ with its far field. This may be worth a remark.

## What was checked, and how

**By hand:** every step of Sections 0–5; (2.6) $\Leftrightarrow$ (2) and non-resonant $\Leftrightarrow$ (2) at $\lambda=1$; the derivation of the Corollary; the comparison of the hypotheses with Theorems A(c), B(b); the remarks of Section 6 against the statements in `solution.md`; in the TeX source of [WY]: Section 2, Section 3.1, Lemmas 3.7 and 3.10, Section 4, the statement of Theorem 5.1.

**By computer** (floating point unless stated otherwise): Bessel identities and all formulas of Section 4 (sympy, `c1_symbolic.py`); the counts of compatible radii (item 5; partly 32–40 digits); Lemma 1 against exact solutions (item 2); identity (3) (item 6); admissible pairs for $\lambda=1$ (`c7_wy_admissible.py`, `c14_example.py`); the numbers (2.6), Lemma 3.10, Theorems 4.6 and 5.1 were confirmed by counting environments in the TeX source.

**Not checked:** the correctness of the construction in [WY] (I read the statements and the parts of the proofs that are used). An attempt to construct a Wu–Yang pair numerically for $d=2$, $\lambda=1$ with 10 angular modes did not converge to equal far fields (`c9_pair2d.py`); the contraction factor $\kappa_*$ of [WY, Lemma 4.4] is $\geq0.998$ for all pairs with radii $\le90$ that I found (`c15_kappa.py`), so the Fourier coefficients of the shapes decay very slowly. So I have no numerical confirmation of [WY, Theorem 4.6] itself. The proofs in `solution.md` were not refereed; only statements were compared. Standard facts were taken as known: Rellich's lemma, unique continuation, Schauder theory, continuity of Dirichlet eigenvalues, compactness of $C^{2,\alpha}$ classes, Alexander duality. I did not read `plan.md`, `log.md`, `status.json` or other review reports, and changed no existing file.
