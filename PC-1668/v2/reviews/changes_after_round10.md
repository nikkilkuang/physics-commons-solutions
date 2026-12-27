# Changes against `solution_as_reviewed_round10.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text.

## Change 1: 4.1 The theorem that is used, quoted (from line 253)

CD Proposition 5.10 (pp. 26–27) assumes in  ... and in $H^{k_0+1}_{x^2,x^{-n}e^{t/x}}\times H^{k_0}_{x^2,x^{-n}e^{t/x}}$ for some $t>0$. [-Here-]{+Its conclusion, weighted Hölder regularity of the solution, is not used here. In all these statements+} $\mathcal K_0$ is the kernel of
$\Phi ...  the complement of $\mathcal K_0$ (p. 11).

## Change 2: 4.2 Hypothesis table (from line 274)

| # | Hypothesis | Where in  ... | H14 | interior ellipticity, scaling property, {+inequality (CD 3.4), +}asymptotic [-condition-]{+condition; $\mathrm{Ric}(g_0)\in\phi^{-2}W^{k+2,\infty}_\phi$; differentiability of (CD 3.13)+} | CD Cor. 2.4, p. 6; CD Lemma B.1, p. 61 and the example [-$\varphi=e^{-s/x}$,-]{+$\upsilon=e^{-s/x}$ (their $\varphi$),+} $\phi=x^2$, pp. 61–62;{+ CD Prop. 3.3, p. 11;+} CD Def. 4.1 b), CD Lemma 4.3, pp. [-20–21-]{+20–21; CD Thm 3.6, p. 13; CD Thm 3.9, p. 14+} | – | consequences of H4–H8, [-verified-]{+not+} [-in-]{+separate assumptions: ellipticity is CD Cor. 2.4;+} the [-source-]{+scaling property is stated on p. 25 before CD Thm 5.9 and shown at the end of App. B; (CD 3.4) and the asymptotic condition are verified+} in the proof of CD Thm 5.9 (p. [-26);-]{+26).+} [-not-]{+CD+} [-separate-]{+Thm+} [-assumptions-]{+3.6 (p. 13) also asks for $\mathrm{Ric}(g_0)\in\phi^{-2}W^{k+2,\infty}_\phi$; this holds because $g_*$ is smooth on $\overline\Omega$. CD Thm 3.9 (p. 14) also assumes that the map (CD 3.13) is differentiable near zero; this is (O2), proved in Lemma A.4+} |
| H15 | anything about the ...  (CD B.4), because $x^{-3}e^{-1/(2x)}$ is bounded |

## Change 3: 4.3 What the quoted theorem gives, and what it leaves open (from line 307)

Apply the theorem to $b$ with source  ... fields with covector fields in the pairing. [-Three-]{+Four+} points are not in the printed text, [-or -]are left to its [-reader:-]{+reader, or need a correction:+}

* (O1) continuity of $w$ in $b$ ... 8.1, p. 37; CD Section 8.6, p. {+50) and the similar arguments with one parameter (CD Section 8.6, p. +}50; CD Section 8.9, pp. 55 and 57)
  check the limit{+ or the sign+} of these maps and use their continuity ...  its end on why it works here.){+
* (O4) the weak equation (CD 3.7), p. 12, for $(K,g)\ne(K_0,g_0)$; see the first fact in Section 4.4.+}

(O1) is proved in Section 4.4 and (O2) in Lemma A.4, both in the present setting.{+ (O4) is a harmless slip, corrected in Section 4.4.+} (O3) is not needed: Section A.5 proves ...  smooth on $\overline\Omega$ and extends by zero.

## Change 4: 4.4 The solver with parameters (from line 331)

*First proof: from the quoted theorem.* Take  ... by the density shown in Section A.1). {+Here $P_b^*$ is $P^*$ at $b=(K,g)$, the adjoint with respect to $g_b=g$. The norms formed with $g_b$ and with $g_*$ are equivalent, uniformly for $b$ near $b_*$ in $C^6(\overline\Omega)$; I use those of $g_*$. +}If $f_b(y)=-\pi_b\psi^{-2}\Psi(b)$, then
$w=\psi^2\Phi_\varphi^2P^*_by$ satisfies (4.1). Two  ...  proof of CD Theorem 5.9; see H14.){+
  *A correction to the printed proof (O4).* For the proof the source refers to that of CD Theorem 3.4 (p. 12). There the weak equation (CD 3.7) is stated for all test elements. For $b\ne b_*$ the minimizer satisfies it, in general, only for test elements in $\mathcal K_0^{\perp_{g_b}}$, because $\mathcal K_0$ is the kernel of $P_0^*$ and not of $P_b^*$. So the minimizer $y$ for a right side $v\in\mathcal Z_b$ solves $L_{\phi,\psi}y=v+e'$ with
  $e'=\sum_a\langle\Phi_\varphi P_b^*y,\Phi_\varphi P_b^*e_a'\rangle\,e_a'\in\mathcal K_0$, where $e_1',e_2'$ is an orthonormal basis of $\mathcal K_0$ and all inner products are those of $L^2_\psi(g_b)$. So $|e'|\le C\|y\|$, and $\pi_bL_{\phi,\psi}y=v$. The elements of $\mathcal K_0$ are smooth on $\overline\Omega$, so the regularity argument is unchanged and the theorem holds as stated.
  It also follows from Lemma A.3: $\pi_b:\mathcal Y\to\mathcal Y_b$ and $\pi:\mathcal Z_b\to\mathcal Z$ are isomorphisms with inverses $\pi$ and $\pi_b$, and $\pi L_{\phi,\psi}\pi_b:\mathcal Y\to\mathcal Z$, with $L_{\phi,\psi}$ taken at $b$, depends continuously on $b\in C^6(\overline\Omega)$ in operator norm and equals $L_0$ at $b_*$. (Appendix A solves the linear equation only at $b_*$, where this question does not arise.)+}
* Lemma A.4: on a ball of ... $\Phi_\varphi P_b^*$ in place of $T_0$ as [-well.-]{+well (the coefficients of the scaled operators are bounded in $C^4(B_1)$ for $b$ bounded in $C^6$).+} *Continuity.* Let $b_j\to b$ in $C^6$,
$y_j=y(b_j)$, ... The first proof is not independent of [-it, because-]{+it:+} it uses{+ the density statement of A.1,+} Lemma A.4, (A.12) and Section [-A.5.-]{+A.5 (and with it (A.9), (A.10) and the rule in A.6). What it takes from the source is the linear isomorphism, CD Theorem 3.6, in place of Lemmas A.2 and A.3.+} $\square$

## Change 5: Appendix A. A direct proof of Proposition 4.2 (from line 686)

The weights are (3.1): $\varphi=x^2$, $\psi=e^{-1/x}$, on  ... only on $b_*$, $\Omega$, $x$ and $\mathcal [-C$.-]{+C$, and on the charts, $\lambda$ and the cut-offs, which are fixed once.+}

## Change 6: A.2 Coercivity (from line 725)

*Proof.* *Step 1: near the boundary.* Let  ... small that the terms with $x_0^4$ are [-absorbed:-]{+absorbed (Lemma A.1 remains true with the same $C$ for smaller $x_0$):+} $\|y\|_{\mathfrak H}\le C\|T_0y\|$.

## Change 7: A.3 The linear isomorphism (from line 746)

*$T_0$ in a chart.* $\widehat{(T_0y)}_p=T_p\hat y_p$, where  ... in every $C^m(B_1)$ uniformly in $p$,
$$(T_p\hat [-y)_1=\tfrac{\varphi\circ\kappa_p}{\lambda\varphi(p)}\,\alpha\big(g_{*k(i}\partial_{\zeta_{j)}}\hat-]{+y)_1=\tfrac{\varphi\circ\kappa_p}{\lambda\varphi(p)}\,\alpha\big(2g_{*k(i}\partial_{\zeta_{j)}}\hat+} [-Y^k\cdot2\big)+\varphi(p)\big[(\ldots)\hat-]{+Y^k\big)+\varphi(p)\big[(\ldots)\hat+} Y+(\ldots)\hat N\big],$$
$$(T_p\hat y)_2=\tfrac{(\varphi\circ\kappa_p)^2}{\lambda^2\varphi(p)^2}\,\alpha(\partial_\zeta^2\hat N)+\varphi(p)\big[(\ldots)\partial_\zeta\hat N+(\ldots)\partial_\zeta\hat Y\big]+\varphi(p)^2\big[(\ldots)\hat ...  transposition, $\psi^{-2}P_0\Phi_\varphi\psi^2:H^{m+2}_{\varphi,\psi}\times H^{m+2}_{\varphi,\psi}\to H^{m+1}_{\varphi,\psi}\times H^m_{\varphi,\psi}$ are bounded.

## Change 8: A.4 The nonlinear map and the solution of the projected problem (from line 791)

*Proof of Proposition 4.2, items 1–3.* $\pi$  ... Y$ if $\delta$ and $\|y\|\le R$ are [-small.-]{+small (after making $R$ smaller).+} So for $\delta$ small, $y\mapsto y-L_0^{-1}\mathsf G(b,y)$ ...  with a Lipschitz bound in $C^4$. $\square$

## Change 9: A.5 Smoothness up to and across the boundary (from line 802)

Let $b$ be smooth, $y=y(b)$, and $\psi^{-2}\Psi(b+w)=\mathsf  ... a two-dimensional space of fields smooth on [-$\overline\Omega$,-]{+$\overline\Omega$ (by the bound for $y(b)$ and Lemma A.4, since $\mathsf k=(1-\pi)[\psi^{-2}\Psi(b)+F(b,y(b))]$),+} and $\Psi(b)$ is supported in $\mathcal C$, ... derivatives of every order are bounded for [-$|u|\le1$,-]{+$|u|\le u_0$ with a small $u_0>0$,+} uniformly in $p$ (because [-$\mu_p\le1$-]{+$\mu_p\le1$, the metric part $g\circ\kappa_p+\mu_pu_2$ stays uniformly positive definite,+} and $\hat b$ is bounded in every $C^m$).{+ Here $|u|\le CR\le u_0$ if $R$ is small.+} So the derivative $\mathcal N_p'(u)\dot u$ is ...  $c_q$ stands for smooth functions of $\zeta,u,\ldots,\partial^qu$.

## Change 10: A.5 Smoothness up to and across the boundary (from line 812)

*Bootstrap.* Let $m\ge4$ and suppose that on  ... and $H^t$, where $s=m-q-|\alpha|\ge-\sigma$, $t=|\alpha|-1-i\ge-\sigma$ and $s+t=m-1-\sigma\ge3-\sigma$. {+(For $m=4$ the pairs $(s,t)$ that occur are $(-1,3),(0,2),(1,1),(2,0),(3,-1)$ for $\sigma=1$ and $(-2,3),(-1,2),(0,1),(1,0),(2,-1),(3,-2)$ for $\sigma=2$.) +}In dimension 3 this implies that the  ...  in $H^{m+2}\times H^{m+3}$, on a smaller ball.

## Change 11: A.6 Textbook facts used in this appendix (from line 829)

Rellich's theorem; the Riesz representation theorem; the  ... is an algebra for $m\ge2$ and that {+composition with a +}smooth [-functions-]{+function+} [-act-]{+maps+} [-on-]{+bounded+} [-it;-]{+sets of $H^m(B)$, $m\ge2$, to bounded sets and is a smooth map;+} the contraction principle.

## Change 12: 12. Relation to the earlier package and to the literature (from line 919)

*To the earlier package of this project  ... Chruściel and Delay leave to the reader; {+one step in the printed proof of their linear theorem, stated there for all test fields, is corrected for base data other than the reference data (Section 4.4); +}(iii) a second proof of the final  ...  future cuts. Corvino–Schoen is no longer used.
