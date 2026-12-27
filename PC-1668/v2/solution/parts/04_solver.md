## 4. Correcting the constraints up to the KIDs

### 4.1 The theorem that is used, quoted

Source: P. T. Chruściel, E. Delay, *On mapping properties of the general relativistic constraints operator in weighted function spaces, with applications*,
arXiv:gr-qc/0301073v2 (87 pages; page and equation numbers below are those of this version). Notation there: $\overline M=M\cup\partial M$; $n=\dim M$; $x$ is a
defining function of $\partial M$; $P^*$ is the formal $L^2$ adjoint, their (2.4), of the linearization $P$, their (2.2), of $\Psi$; $\Phi(x,y)=(\phi x,\phi^2y)$, their
(2.9) (their $\phi$ is my $\varphi$; this $\Phi$ is not the density map (2.2), and outside descriptions of the source I write it $\Phi_\varphi$). Statements and equations of the source are cited with the prefix CD. Further, $\|u\|^2_{H^k_{\phi,\psi}}=\int\sum_{i\le k}\phi^{2i}|\nabla^{(i)}u|^2\psi^2d\mu$, their (A.1);
$W^{k,\infty}_\phi$ is the space with $\phi^i|\nabla^{(i)}u|\in L^\infty$, $i\le k$ (p. 58). The weighted Hölder space $C^{k,\alpha}_{\phi,\upsilon}$, with a second weight $\upsilon$, has the norm
$$\sup_x\sum_{i\le k}\Big(\upsilon\phi^i|\nabla^{(i)}u|(x)+\sup_{0<d(x,y)\le\phi(x)/2}\upsilon(x)\phi^{i+\alpha}(x)\frac{|\nabla^{(i)}u(x)-\nabla^{(i)}u(y)|}{d(x,y)^\alpha}\Big)$$
(p. 58), and $C^\infty_{\phi,\upsilon}$ consists of the $u$ that are in $C^{k,\alpha}_{\phi,\upsilon}$ for every $k$ (p. 27). These spaces occur only in the quotations below and in rows H5, H11, H12 and H17 of the table; the proof
does not use them.

> **CD Theorem 5.9** (p. 25). Let $\overline M$ be a compact manifold with boundary, let $s>0$, $k>n/2$ and suppose that $g_0$ is a metric on $M$ which has
> $(W^{k+4,\infty}_{x^2},k+4)$–behavior at $\partial M$, with
> $$x^4|\mathrm{Ric}(g_0)|_{g_0}\to_{x\to0}0,\tag{CD 5.10a}$$
> $$x|\nabla\nabla x|_{g_0}\to_{x\to0}0,\tag{CD 5.10b}$$
> $$K_0\in x^{-2}W^{k+3,\infty}_{x^2}(g_0),\qquad x^2|K_0|_{g_0}+x^4|\nabla K_0|_{g_0}\to_{x\to0}0.\tag{CD 5.10c}$$
> There exists $\epsilon>0$ such that for all $(K,g)$ in $x^{-2}W^{k+3,\infty}_{x^2}(g_0)\times W^{k+4,\infty}_{x^2}(g_0)$ for which
> $$\|(K-K_0,g-g_0)\|_{x^{-2}W^{k+3,\infty}_{x^2}(g_0)\times W^{k+4,\infty}_{x^2}(g_0)}<\epsilon,$$
> and for all pairs $(\delta J,\delta\rho)\in H^{k+1}_{x^2,e^{s/x}}(g)\times H^k_{x^2,e^{s/x}}(g)$ satisfying
> $$\|(\delta J,\delta\rho)\|_{H^{k+1}_{x^2,e^{s/x}}(g)\times H^k_{x^2,e^{s/x}}(g)}<\epsilon$$
> there exists a solution $(\delta K,\delta g)=e^{-2s/x}\Phi^2P^*(Y,N)\in x^2H^{k+2}_{x^2,e^{s/x}}(g)\times x^4H^{k+2}_{x^2,e^{s/x}}(g)$, close to zero, of the equation
> $$\pi_{\mathcal K_0^{\perp_g}}e^{2s/x}\left\{\binom J\rho(K+\delta K,g+\delta g)-\binom J\rho(K,g)\right\}=\pi_{\mathcal K_0^{\perp_g}}e^{2s/x}\binom{\delta J}{\delta\rho}.\tag{CD 5.11}$$

> **CD Corollary 5.11** (p. 27). Under the hypotheses of the preceding proposition [CD Proposition 5.10, p. 26], if $(\delta J,\delta\rho)\in
> C^\infty_{x^2,e^{s/x}}(g)\times C^\infty_{x^2,e^{s/x}}(g)$, and if $(K,g)\in C^\infty(\overline M)\times C^\infty(\overline M)$, then the solution given by CD Theorem 5.9 is in
> $x^2C^\infty_{x^2,e^{s/x}}(g)\times x^4C^\infty_{x^2,e^{s/x}}(g)\subset C^\infty(\overline M)\times C^\infty(\overline M)$. In fact $(\delta K,\delta g)$ can be smoothly extended by zero
> across $\partial M$.

CD Proposition 5.10 (pp. 26–27) assumes in addition $k\ge k_0:=\lfloor n/2\rfloor+1$, that $g_0$ has $(C^{k+4,\alpha}_{x^2,1},k+5)$–behavior at $\partial M$, that $(K,g)\in
x^{-2}C^{k+3,\alpha}_{x^2,1}(g_0)\times C^{k+4,\alpha}_{x^2,1}(g_0)$ is $\epsilon$-close to $(K_0,g_0)$ in the norm of CD Theorem 5.9 with $k=k_0$, and that the source is $\epsilon$-small in
$C^{k_0+1,\alpha}_{x^2,e^{t/x}}\times C^{k_0,\alpha}_{x^2,e^{t/x}}$ and in $H^{k_0+1}_{x^2,x^{-n}e^{t/x}}\times H^{k_0}_{x^2,x^{-n}e^{t/x}}$ for some $t>0$. Its conclusion, weighted Hölder regularity of the solution, is not used here. In all these statements $\mathcal K_0$ is the kernel of
$\Phi P_0^*:\mathring H^1_{\phi,\psi}(g_0)\times\mathring H^2_{\phi,\psi}(g_0)\to L^2_\psi(g_0)\times L^2_\psi(g_0)$ (CD Proposition 3.3, p. 11), $P_0^*$ is $P^*$ at $(K_0,g_0)$, and $\pi_{\mathcal K_0^{\perp_g}}$ is
the $L^2_\psi(g)$-orthogonal projection onto the complement of $\mathcal K_0$ (p. 11).

*The weight.* The text before CD Theorem 5.9 says "$\phi=x^2$ and $\psi=e^{s/x}$". The theorem is CD Theorem 3.9 (p. 14) with $\psi=e^{-s/x}$: CD Theorem 3.9 has the correction
$\Phi\psi^2\Phi P^*(Y,N)$ and the factor $\psi^{-2}$ in front of the braces, and in CD Theorem 5.9 these are $e^{-2s/x}\Phi^2P^*(Y,N)$ and $e^{2s/x}$; the source condition
$\psi^{-2}(\delta J,\delta\rho)\in H_{\phi,\psi}$ of CD Theorem 3.9 is then exactly the stated $(\delta J,\delta\rho)\in H_{x^2,e^{s/x}}$. So $\psi=e^{-s/x}$ in the definition of $\mathcal K_0$ and of the
projection. (The estimates in the proof on p. 26 hold for both signs, since they only need $s\ne0$.) I use $s=1$, which is (3.1).

*The Hölder statements.* CD Theorem 5.9 belongs to $\psi=e^{-s/x}$. CD Proposition 5.10 is printed for every $t>0$, with the Hölder weight $e^{t/x}$ and the Sobolev weight $x^{-n}e^{t/x}$, and does not say how $t$ is related to $s$. The text before it (p. 26) says that $e^{s/x}$ can be replaced
by $x^{2a}e^{s/x}$ in CD Theorem 5.9 for any $a\in\mathbb R$ ("we leave the details to the reader"), and that this is needed to pass to Hölder spaces. So I read CD Proposition 5.10 as a statement about $\psi=x^ne^{-t/x}$. For this weight the indicated argument closes: the scaled interior estimate (CD 5.13), p. 26, which is
(CD B.4), p. 61, is applied in CD Proposition 3.16 (p. 17) to potentials $(Y,N)\in L^2_\psi$ with the Hölder weight $\psi^2e^{t/x}$; it needs $\psi^2e^{t/x}x^{-n}\le C\psi$, and here the two sides are equal for $C=1$. For $\psi=e^{-s/x}$ the same condition says $t<s$, and the inclusion (CD 3.25), p. 17, needs
$\int_0x^8e^{(2s-4t)/x}dx<\infty$, that is $t\ge s/2$. I keep $\psi=e^{-1/x}$, for which $t=\frac12$ is admissible (row H17). The proof in Section 4.4 does not depend on this, because it does not use the Hölder statements: smoothness of the correction on $\overline\Omega$ and its extension by zero are proved in Section A.5.

### 4.2 Hypothesis table

Setting: $\overline M=\overline\Omega$, $n=3$, $s=1$, $t=\frac12$, $(K_0,g_0)=b_*=(K_*,g_*)$, $x$ as in Section 3, base data $b=(K,g)$ smooth on $\overline\Omega$ and close to $b_*$ in
$C^6(\overline\Omega)$, sources $(\delta J,\delta\rho)=-\Psi(b)$ smooth and supported in $\mathcal C$.

| # | Hypothesis | Where in gr-qc/0301073v2 | Our setting | Why it holds |
|---|---|---|---|---|
| H1 | $\overline M$ is a compact manifold with boundary | CD Thm 5.9, p. 25; also CD Prop. 5.10, p. 26 | $\overline\Omega=[r_a,r_b]\times S^2$ | Compact and smooth; $\partial\Omega$ is two spheres. Connectedness of $\partial M$ is not assumed there: the estimates are local at $\partial M$ (App. C.1, D.1, pp. 63–64, 67) and $\mathcal K$ is any compact set (CD Prop. 3.3) |
| H2 | $s>0$, $k>n/2$; $k\ge k_0=\lfloor n/2\rfloor+1$ | CD Thm 5.9; CD Prop. 5.10 | $s=1$, $n=3$, $k_0=2$ | $k=2$ is used; every $k\ge2$ is admissible |
| H3 | $(K_0,g_0)$ solves the constraints | CD §3, first sentence, p. 10; (CD 2.1), p. 4 | the Kerr slice | $\Psi(b_*)=0$ (Section 2.2; exact, by check 11); no cosmological constant in (CD 2.1) |
| H4 | $g_0$ has $(W^{k+4,\infty}_{x^2},k+4)$–behavior: there is a metric $g_{\overline M}$ of class $C^{k+4}(\overline M)$ with $g_0-g_{\overline M}\in W^{k+4,\infty}_{x^2}$ | CD Thm 5.9; CD Def. 5.3, p. 22 | $g_{\overline M}=g_*$ | $r_a>r_+$, so $g_*$ is smooth and positive definite up to $\partial\Omega$; the difference is $0$ |
| H5 | $(C^{k+4,\alpha}_{x^2,1},k+5)$–behavior | CD Prop. 5.10, p. 26; CD Def. 5.3 | the same choice | the same |
| H6 | $x^4\lvert\mathrm{Ric}(g_0)\rvert\to0$ | (CD 5.10a), p. 25 | $\mathrm{Ric}(g_*)$ bounded on $\overline\Omega$ | smooth up to $\partial\Omega$ |
| H7 | $x\lvert\nabla\nabla x\rvert\to0$ | (CD 5.10b), p. 25 | $\nabla\nabla x$ bounded | $x\in C^\infty(\overline\Omega)$, $dx\ne0$ on $\partial\Omega$ |
| H8 | $K_0\in x^{-2}W^{k+3,\infty}_{x^2}$; $x^2\lvert K_0\rvert+x^4\lvert\nabla K_0\rvert\to0$ | (CD 5.10c), p. 25 | $K_*\in C^\infty(\overline\Omega)$ | $x^{2i}\nabla^{(i)}(x^2K_*)$ is bounded for each $i$, and $K_*,\nabla K_*$ are bounded |
| H9 | $(K,g)$ close to $(K_0,g_0)$ in $x^{-2}W^{k+3,\infty}_{x^2}\times W^{k+4,\infty}_{x^2}$ with $k=k_0=2$ | CD Thm 5.9, p. 25; CD Prop. 5.10, p. 26 | $\lVert b-b_*\rVert_{C^6(\overline\Omega)}\le\delta$ | this weighted norm is $\le C\lVert b-b_*\rVert_{C^5\times C^6(\overline\Omega)}$, because $x\le\frac12$ is smooth. The data of Section 6 satisfy $\lVert b-b_*\rVert_{C^6}=O(\sqrt\varepsilon)$ |
| H10 | $(\delta J,\delta\rho)$ in, and small in, $H^{k+1}_{x^2,e^{1/x}}\times H^k_{x^2,e^{1/x}}$ | CD Thm 5.9, p. 25 | $-\Psi(b)$, supported in the fixed compact set $\mathcal C\subset\Omega$ | $x\ge x_{\mathcal C}>0$ on $\mathcal C$, so the norm is $\le C(\mathcal C)\lVert\Psi(b)\rVert_{C^3\times C^2}$. In Section 6 it is $O(\varepsilon)$ |
| H11 | the source small in $C^{k_0+1,\alpha}_{x^2,e^{t/x}}\times C^{k_0,\alpha}_{x^2,e^{t/x}}$ and $H^{k_0+1}_{x^2,x^{-n}e^{t/x}}\times H^{k_0}_{x^2,x^{-n}e^{t/x}}$ | CD Prop. 5.10, pp. 26–27 | the same source, $t=\frac12$ | the same: compact support, so this holds for every $t>0$; on the weight $\psi$ that belongs to $t$ see 4.1 |
| H12 | $(\delta J,\delta\rho)\in C^\infty_{x^2,e^{s/x}}$, $(K,g)\in C^\infty(\overline M)$ | CD Cor. 5.11, p. 27 | smooth compactly supported source; smooth base data | the same. The conclusion, that the correction extends smoothly by $0$ across $\partial\Omega$, is not taken from here; it is proved in Section A.5 |
| H13 | the kernel $\mathcal K_0$ | CD Prop. 3.3, p. 11; (CD 2.4), p. 5 | $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$, $e_1=(-\beta\eta,N)$, $e_2=(-\eta,0)$ in the order $(Y,N)$ | Lemma 4.1 below |
| H14 | interior ellipticity, scaling property, inequality (CD 3.4), asymptotic condition; $\mathrm{Ric}(g_0)\in\phi^{-2}W^{k+2,\infty}_\phi$; differentiability of (CD 3.13) | CD Cor. 2.4, p. 6; CD Lemma B.1, p. 61 and the example $\upsilon=e^{-s/x}$ (their $\varphi$), $\phi=x^2$, pp. 61–62; CD Prop. 3.3, p. 11; CD Def. 4.1 b), CD Lemma 4.3, pp. 20–21; CD Thm 3.6, p. 13; CD Thm 3.9, p. 14 | – | consequences of H4–H8, not separate assumptions: ellipticity is CD Cor. 2.4; the scaling property is stated on p. 25 before CD Thm 5.9 and shown at the end of App. B; (CD 3.4) and the asymptotic condition are verified in the proof of CD Thm 5.9 (p. 26). CD Thm 3.6 (p. 13) also asks for $\mathrm{Ric}(g_0)\in\phi^{-2}W^{k+2,\infty}_\phi$; this holds because $g_*$ is smooth on $\overline\Omega$. CD Thm 3.9 (p. 14) also assumes that the map (CD 3.13) is differentiable near zero; this is (O2), proved in Lemma A.4 |
| H15 | anything about the causal character of the KIDs, or the ergoregion | none | $\overline\Omega$ meets the ergoregion | The theorem only involves the Riemannian metric $g$, the tensor $K$ and $P^*$. It has no hypothesis on $N^2-\lvert Y\rvert^2$. The ergoregion enters only through formula (1) |
| H16 | continuity of the solution in $(K,g)$ and in the source | **not stated** in CD Thm 5.9 or CD Prop. G.1 (pp. 77–78) | needed for the degree argument | proved in Section 4.4; a second time, with a Lipschitz bound, in Appendix A |
| H17 | conditions on the weights in the abstract theorems behind CD Thm 5.9 and CD Prop. 5.10 (used in the source, not repeated in these statements) | (CD A.2), p. 58; (CD B.1)–(CD B.3), pp. 60–61; (CD 3.15)–(CD 3.18), (CD 3.20), p. 15; CD Def. 3.12, p. 16; (CD 3.25), p. 17 | $\phi=x^2$, $\psi=e^{-1/x}$, Hölder weight $\psi^2e^{t/x}=e^{-3/(2x)}$ | (CD B.1) is the inclusion $\kappa_p(B_1)\subset\Omega$ of Section A.3; the factor $\lambda$ there is allowed (footnote 15 on p. 60); $x^2\partial_x$ multiplies $e^{c/x}$ by the constant $-c$, so the derivative conditions hold; (A.5) gives the comparison on balls of radius comparable to $\phi(p)$; (CD 3.20): $\psi^2\phi^2e^{3/(2x)}=x^4e^{-1/(2x)}$ is bounded; (CD 3.25): the integrand is $x^8$; CD Def. 3.12 follows from (CD B.4), because $x^{-3}e^{-1/(2x)}$ is bounded |

**Lemma 4.1 (H13).** $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$.

*Proof.* By (2.3), $J=-2\mathcal M/\sqrt g$ and $\rho=\mathcal H/\sqrt g$. At vacuum data the factor $1/\sqrt g$ is not differentiated, so for compactly supported variations $V=(Q,h)$ of
$(K,g)$, with the corresponding variation $(h,p)$ of $(g,P)$,
$$\int\langle(Y,N),P(Q,h)\rangle d\mu=\int(Y^iJ'_i+N\rho')\,d\mu=\int\big(N\mathcal H'+2(-Y)^i\mathcal M'_i\big)\,dr\,dz\,d\phi .$$
$(Q,h)\leftrightarrow(h,p)$ is a pointwise linear isomorphism. So $P_0^*(Y,N)=0$ if and only if $(N,-Y)$ is a KID of $b_*$, by (2.7). An element of $\mathcal K_0$ is in $H^1_{\mathrm{loc}}\times
H^2_{\mathrm{loc}}$ and satisfies $\mathcal L_Yg_*=2NK_*$, $\nabla\nabla N=\Lambda(Y,\nabla Y,N)$ with $\Lambda$ linear with smooth coefficients (invert the trace reversal $\alpha(S)=S-(\mathrm{tr}\,S)g$). Since
$\nabla\nabla Y$ is a linear combination of $\nabla\mathcal L_Yg_*$ and $\mathrm{Riem}*Y$, bootstrapping these two equations shows that $(Y,N)$ is smooth in $\Omega$. By Lemma 2.2,
$(N,-Y)\in\mathrm{span}\{k_1,k_2\}$. Conversely, $e_1$ and $e_2$ are smooth on $\overline\Omega$. With cut-offs $\chi_j=\chi_0(jx)$, $\chi_0=0$ on $[0,1]$ and $\chi_0=1$ on $[2,\infty)$, one has
$x^{2i}|\nabla^{(i)}\chi_j|\le C$, and $\psi=e^{-1/x}$ is bounded, so $\chi_je_a\to e_a$ in $H^1_{x^2,\psi}\times H^2_{x^2,\psi}$. So $e_a\in\mathring H^1\times\mathring H^2$, and $e_a\in\mathcal K_0$. $\square$

### 4.3 What the quoted theorem gives, and what it leaves open

Apply the theorem to $b$ with source $-\Psi(b)$. Since $\Psi(b)+(\delta J,\delta\rho)=0$, (CD 5.11) reads $\pi_{\mathcal K_0^{\perp_g}}\psi^{-2}\Psi(b+w)=0$ with $w=(\delta K,\delta g)$. That is,
$$\Psi(b+w)=\psi^2\big(\hat g(Y',\cdot),N'\big),\qquad(Y',N')\in\mathcal K_0,\tag{4.1}$$
where $\hat g$ is the metric used to identify vector fields with covector fields in the pairing. Four points are not in the printed text, are left to its reader, or need a correction:

* (O1) continuity of $w$ in $b$ (H16). The source removes the projection with CD Lemma 3.18 (p. 19), which assumes that the finite-dimensional maps are continuous. Its applications (proof of CD Theorem 8.1, p. 37; CD Section 8.6, p. 50) and the similar arguments with one parameter (CD Section 8.6, p. 50; CD Section 8.9, pp. 55 and 57)
  check the limit or the sign of these maps and use their continuity without proof;
* (O2) the proof that the nonlinear map (CD 3.13) is differentiable: "Here one should use weighted Moser inequalities, which can be established by the methods of [26] together with the scaling
  arguments of Appendix B" (p. 26);
* (O3) the proof of CD Proposition 5.10: "the details are left to the reader" (p. 26). This concerns the weight $\psi$ (Section 4.1), and whether $\epsilon$ depends on $k$, which matters for CD Corollary 5.11. (The source also says that a bootstrap "does not appear to work for solutions in Sobolev
  spaces", p. 18. Section A.5 contains one, and a remark at its end on why it works here.)
* (O4) the weak equation (CD 3.7), p. 12, for $(K,g)\ne(K_0,g_0)$; see the first fact in Section 4.4.

(O1) is proved in Section 4.4 and (O2) in Lemma A.4, both in the present setting. (O4) is a harmless slip, corrected in Section 4.4. (O3) is not needed: Section A.5 proves without Hölder spaces that the correction is smooth on $\overline\Omega$ and extends by zero.

### 4.4 The solver with parameters

**Proposition 4.2.** Let $\mathcal C\subset\Omega$ be compact. There are $\delta>0$ and $C$ such that every $b=(K,g)$, smooth on $\overline\Omega$, with $\|b-b_*\|_{C^6(\overline\Omega)}\le\delta$ and
$\mathrm{supp}\,\Psi(b)\subset\mathcal C$, has a correction $w=w(b)$, smooth on $\overline\Omega$ and vanishing to infinite order on $\partial\Omega$, such that

1. (4.1) holds, with $\hat g$ a smooth Riemannian metric on $\overline\Omega$;
2. $\|w(b)\|_{C^2(\overline\Omega)}\le C\|\Psi(b)\|_{C^3(\mathcal C)}$;
3. $b\mapsto w(b)$ is continuous from the $C^6(\overline\Omega)$ topology to $C^2(\overline\Omega)$;
4. $\|w(b)\|_{C^m(\overline\Omega)}\le C_m$, with $C_m$ depending only on $m$, $\mathcal C$ and a bound for $\|b\|_{C^{m+6}(\overline\Omega)}$.

*First proof: from the quoted theorem.* Take $k=2$. Existence of a small solution and (4.1) (with $\hat g=g_b$, the metric of $b$) are CD Theorem 5.9, whose hypotheses were
checked in Section 4.2. That theorem gives no bound for $(Y,N)$, and it does not say whether the solution is unique or continuous in $b$. So I go through its proof once more, with $b$ as a parameter. Write
$$F_b(y)=\psi^{-2}\big\{\Psi(b+\psi^2\Phi_\varphi^2P_b^*y)-\Psi(b)\big\},\qquad f_b=\pi_bF_b,\qquad \pi_b=\pi_{\mathcal K_0^{\perp_{g_b}}},$$
for $y$ in $\mathcal Y_b=\mathcal K_0^{\perp_{g_b}}\cap(H^5_{x^2,\psi}\times H^6_{x^2,\psi})$, with values in $\mathcal Z_b=\mathcal K_0^{\perp_{g_b}}\cap(H^3_{x^2,\psi}\times H^2_{x^2,\psi})$ (the source has the closures $\mathring H$ of the compactly supported elements; here they are the same spaces, by the density shown in Section A.1). Here $P_b^*$ is $P^*$ at $b=(K,g)$, the adjoint with respect to $g_b=g$. The norms formed with $g_b$ and with $g_*$ are equivalent, uniformly for $b$ near $b_*$ in $C^6(\overline\Omega)$; I use those of $g_*$. If $f_b(y)=-\pi_b\psi^{-2}\Psi(b)$, then
$w=\psi^2\Phi_\varphi^2P^*_by$ satisfies (4.1). Two facts are used.

* CD Theorem 3.6 (p. 13): $Df_b(0)=\pi_bL_{\phi,\psi}:\mathcal Y_b\to\mathcal Z_b$ is an isomorphism and $\|Df_b(0)^{-1}\|\le C_1$ with $C_1$ independent of $b$ near $b_*$. (Its hypotheses are verified in the source in the proof of CD Theorem 5.9; see H14.)
  *A correction to the printed proof (O4).* For the proof the source refers to that of CD Theorem 3.4 (p. 12). There the weak equation (CD 3.7) is stated for all test elements. For $b\ne b_*$ the minimizer satisfies it, in general, only for test elements in $\mathcal K_0^{\perp_{g_b}}$, because $\mathcal K_0$ is the kernel of $P_0^*$ and not of $P_b^*$. So the minimizer $y$ for a right side $v\in\mathcal Z_b$ solves $L_{\phi,\psi}y=v+e'$ with
  $e'=\sum_a\langle\Phi_\varphi P_b^*y,\Phi_\varphi P_b^*e_a'\rangle\,e_a'\in\mathcal K_0$, where $e_1',e_2'$ is an orthonormal basis of $\mathcal K_0$ and all inner products are those of $L^2_\psi(g_b)$. So $|e'|\le C\|y\|$, and $\pi_bL_{\phi,\psi}y=v$. The elements of $\mathcal K_0$ are smooth on $\overline\Omega$, so the regularity argument is unchanged and the theorem holds as stated.
  It also follows from Lemma A.3: $\pi_b:\mathcal Y\to\mathcal Y_b$ and $\pi:\mathcal Z_b\to\mathcal Z$ are isomorphisms with inverses $\pi$ and $\pi_b$, and $\pi L_{\phi,\psi}\pi_b:\mathcal Y\to\mathcal Z$, with $L_{\phi,\psi}$ taken at $b$, depends continuously on $b\in C^6(\overline\Omega)$ in operator norm and equals $L_0$ at $b_*$. (Appendix A solves the linear equation only at $b_*$, where this question does not arise.)
* Lemma A.4: on a ball of radius $R$ independent of $b$, $f_b=\pi_bF_b$ is $C^1$ with $\|Df_b(y)-Df_b(y')\|\le C_2\|y-y'\|$ (the norm of $\pi_b$ on $H^3_{x^2,\psi}\times H^2_{x^2,\psi}$ is bounded uniformly in $b$), and $F_b(y)$ is continuous in $b$, uniformly for $y$ in the ball.

Put $R_1=\min\{R,1/(2C_1C_2)\}$. *Solution with a bound.* Note $f_b(0)=0$. By the two facts, for small $\delta$ the map $y\mapsto y-Df_b(0)^{-1}\big[f_b(y)+\pi_b\psi^{-2}\Psi(b)\big]$ is a contraction, with constant $\frac12$, of the ball $\{\|y\|\le R_1\}$ of $\mathcal Y_b$ into itself. Its fixed point $y(b)$ solves the equation, and
$$\|y(b)\|\le2C_1\|\pi_b\psi^{-2}\Psi(b)\|\le C\|\Psi(b)\|_{C^3(\mathcal C)},\qquad C\text{ independent of }b .$$
(At this point the source uses CD Proposition G.1, pp. 77–78, with $(\delta K,\delta g)$ as the unknown, p. 14; this gives the corresponding bound for $(\delta K,\delta g)$, but not for $(Y,N)$.) The same two facts give
$$\|f_b(y)-f_b(y')\|\ge\tfrac1{2C_1}\|y-y'\|\qquad\text{for }y,y'\in\mathcal Y_b,\ \|y\|,\|y'\|\le R_1.\tag{4.2}$$
So $y(b)$ is the only solution in this ball. Put $w(b)=\psi^2\Phi_\varphi^2P^*_by(b)$. Item 2 follows from the embedding (A.12), which holds with $\Phi_\varphi P_b^*$ in place of $T_0$ as well (the coefficients of the scaled operators are bounded in $C^4(B_1)$ for $b$ bounded in $C^6$). *Continuity.* Let $b_j\to b$ in $C^6$,
$y_j=y(b_j)$, $y_j'=\pi_by_j\in\mathcal Y_b$. Since $y_j\perp\mathcal K_0$ in $L^2_\psi(g_{b_j})$ and $g_{b_j}\to g_b$ uniformly, $|\langle y_j,e_a\rangle_{L^2_\psi(g_b)}|\le o(1)\|y_j\|$. So $\|y_j'-y_j\|\to0$. By the
second fact and $\pi_{b_j}\to\pi_b$ in operator norm,
$$f_b(y_j')=f_{b_j}(y_j)+o(1)=-\pi_{b_j}\psi^{-2}\Psi(b_j)+o(1)=-\pi_b\psi^{-2}\Psi(b)+o(1)=f_b(y(b))+o(1),$$
in the norm of $H^3_{x^2,\psi}\times H^2_{x^2,\psi}$. For small $\delta$ the bound above gives $\|y_j\|\le C\|\Psi(b_j)\|_{C^3(\mathcal C)}\le R_1/2$, so $\|y_j'\|\le R_1$ for large $j$ and (4.2) can be applied. It gives $y_j'\to y(b)$, so $y_j\to y(b)$ and $w(b_j)\to w(b)$ in $C^2$ by (A.12). *Smoothness and item 4.* The proof in Section A.5 applies to $y(b)$, which is small in $H^5_{x^2,\psi}\times H^6_{x^2,\psi}$, with $\Phi_\varphi P_b^*$ in place of $T_0$ and $g_b$ in place of $g_*$ in the definition of $\mathsf k$. It shows that $w(b)$ is smooth on $\overline\Omega$ and vanishes to infinite order on $\partial\Omega$, and it gives (A.14). The coefficients of $\Phi_\varphi P_b^*$ contain $\mathrm{Ric}(g)$ and $\nabla K$, which the $m+6$ derivatives of $b$ in item 4 cover.

*Second proof.* Appendix A proves the proposition directly, with $P^*_b$ replaced by the fixed operator $P_0^*$, $\hat g=g_*$, and a Lipschitz bound in item 3. It uses nothing from the source except
the idea. The first proof is not independent of it: it uses the density statement of A.1, Lemma A.4, (A.12) and Section A.5 (and with it (A.9), (A.10) and the rule in A.6). What it takes from the source is the linear isomorphism, CD Theorem 3.6, in place of Lemmas A.2 and A.3. $\square$

### 4.5 The two charges detect the whole residual

**Lemma 4.3.** Let $b$, $w$ be as in Proposition 4.2 and let $U=\mathfrak b^{-1}(b+w)$ be the corresponding pair $(g',P')$. If $\mathcal P(\Phi(U))=0$, then $\Phi(U)=0$.

*Proof.* By (2.3), for $k_a=(N_a,Y_a)$, $e_a=(-Y_a,N_a)$ and $(J,\rho)=\Psi(b+w)$,
$$N_a\mathcal H+2Y_a^j\mathcal M_j=\sqrt{g'}\,\big(N_a\rho-Y_a^jJ_j\big),$$
so $16\pi\,\mathcal P(\Phi(U))_a=\int\big(N_a\rho+(-Y_a)^jJ_j\big)d\mu_{g'}$. Insert (4.1) with $(Y',N')=\sum_ac_ae_a$, multiply by $c_a$ and sum:
$$0=\int_\Omega\psi^2\big(\hat g(Y',Y')+N'^2\big)\,d\mu_{g'} .$$
So $(Y',N')=0$. $\square$

This is an exact positivity statement for the actual, corrected data; no closeness of $g'$ to $g_*$ is used.

