# Changes against `solution_as_reviewed_round2.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text. Not listed: a purely typographical replacement of `\operatorname{X}` by `\mathrm{X}` with thin spaces, made everywhere.

## Change 1: Theorem A, self-contained: a Kerr horizon collar with a lighter Kerr end of the same angular momentum (from line 7)

How to read this document. Sections 1–9  ... and checks its hypotheses one by one
[-(this-]{+(table+} [-is-]{+H1–H17+} [-the-]{+in+} [-table-]{+Section+} [-asked for).-]{+4.2).+} What that theorem does not state is ...  proof does not rest on floating-point
computation.

## Change 2: 1. Statement (from line 31)

**Kerr reference.** $M=1$, $a=3/5$, $r_\pm=1\pm4/5$, so $r_+=9/5$, $r_-=1/5$. $(M_K,g_K,K_K)$ is the complete two-ended slice
[-$t_{\rm BL}=0$-]{+$t_{\mathrm{BL}}=0$+} of the maximal Kerr extension, $M_K\cong\mathbb R\times ...  is $A=4\pi(r_+^2+a^2)=72\pi/5$. The angular momentum is $|J|=Ma=3/5$.

## Change 3: 1. Statement (from line 39)

1. $(g,K)=(g_K,K_K)$ on $M_-\cup S\cup\{r_+<r\le r_a\}$. So  ... On $\{r\ge22\}\subset M_+$, $(g,K)$ is the slice [-$t_{\rm BL}=0$-]{+$t_{\mathrm{BL}}=0$+} of the Kerr solution of mass $1-\varepsilon$ with the same signed angular
   [-momentum.-]{+momentum (Section 2.3), that is, with the same product $ma=3/5$ of mass and rotation parameter.+} So the designated end has $E=1-\varepsilon$, $P=0$ ...  $C^k$ as $\varepsilon\to0$, at the rate $O_k(\sqrt\varepsilon)$.{+ On the end
   $\{r\ge22\}$ they converge in the weighted norms of Section 9.+}

## Change 4: 1. Statement (from line 59)

{+**The proposed inequality.** Let $A$ be the area and $q$ the charge of $S$, let $m$ be the ADM mass of the designated end, and let $J\ge0$ be the angular momentum of $S$ that is to be defined. The inequality of the problem is
$$m^2\ \ge\ \frac A{16\pi}+\frac{q^2}2+\frac{\pi(q^4+4J^2)}A\qquad\text{whenever}\qquad A\ge4\pi\sqrt{q^4+4J^2} .\tag{1.1}$$
The second relation is the *branch condition*. (1.1) is to hold for all asymptotically flat data that satisfy the dominant energy condition and in which $S$ is a connected outermost future marginally outer trapped surface that minimizes area among
its enclosures towards the designated end. The data of Theorem A are of this kind, with $q=0$.

+}**Corollary.** Let $J(S)$ be any quantity determined  ... of the data at $S$) that equals
[-$|J_{\rm KN}|$-]{+$|J_{\mathrm{KN}}|$+} on cross-sections of Kerr–Newman [-horizons.-]{+horizons, the bifurcation sphere included.+} For the data of Theorem A, $q=0$, $J(S)=3/5$,
$A\ge4\pi\sqrt{q^4+4J^2}$ holds strictly, and
$$\frac{A}{16\pi}+\frac{q^2}{2}+\frac{\pi(q^4+4J^2)}{A}=\frac9{10}+\frac1{10}=1>(1-\varepsilon)^2=m^2 .$$
So [-no-]{+(1.1) fails for every+} such [-$J$-]{+$J$,+} [-makes the proposed inequality true-]{+already+} for vacuum data, with or without continuity of $J$.{+ (If $J$ is only required to take the Kerr–Newman value on cross-sections that do not meet the bifurcation sphere, use Corollary 10.1.)+}

## Change 5: 2.2 The Kerr slice (from line 98)

Coordinates $(r,z,\phi)$ with $z=\cos\theta$. For mass $m$  ... D(1-z^2)}{\Sigma},\tag{2.4}$$
$$\partial_t=Nn+\beta\eta,\qquad \eta=\partial_\phi,\qquad N^2=\frac{\Sigma\Delta}{\mathsf D},\qquad \beta=-\frac{2mar}{\mathsf D}.\tag{2.5}$$
{+These are the data of the slice $t=0$ of the Kerr metric, which in Boyer–Lindquist coordinates is
$$\mathbf g=-N^2dt^2+A_1dr^2+A_2dz^2+X^2(d\phi+\beta\,dt)^2,\qquad \mathbf g_{tt}=-1+\frac{2mr}\Sigma,\quad \mathbf g_{t\phi}=-\frac{2mar(1-z^2)}\Sigma .$$
+}From $2NK_*=\mathcal L_{\partial_t-\beta\eta}g=-(d\beta\otimes\eta^\flat+\eta^\flat\otimes d\beta)$ on the slice,  ... $K_*$ are
$$K_{r\phi}=-\frac{X^2\partial_r\beta}{2N},\qquad K_{z\phi}=-\frac{X^2\partial_z\beta}{2N},\qquad\text{so } \mathrm{tr}\,K_*=0 .\tag{2.6}$$
[-Check-]{+The slice is vacuum, $\Phi(U_*)=0$: $\mathrm{Ric}(\mathbf g)=0$ holds as an identity of rational functions in $(m,a,r,z)$ (check 11), and a spacelike hypersurface of a vacuum spacetime has vacuum data. (Check+} 1 [-verifies-]{+confirms+} $\Phi(U_*)=0${+ for the formulas (2.4)–(2.6)+} at random points with 60 [-digits.-]{+digits.)+} All these fields are smooth on $\{r>r_+\}\times ...  1-form on $S^2$; and $K_*=-\frac{\mathsf D}{2N\Sigma}(d\beta\otimes\mathring\eta+\mathring\eta\otimes d\beta)$.

## Change 6: 2.4 The KIDs of an open piece of the Kerr slice (from line 151)

**Lemma 2.2.** Let $0<|a|<m$, and let $U$  ... the Kerr exterior (for example the slice
[-$t_{\rm BL}=0$).-]{+$t_{\mathrm{BL}}=0$).+} The KIDs of the induced data on ... of $c_1\partial_t+c_2\partial_\phi$, $c_1,c_2\in\mathbb R$. On the slice [-$t_{\rm BL}=0$-]{+$t_{\mathrm{BL}}=0$+} they are
$\mathrm{span}\{k_1,k_2\}$.

## Change 7: 2.4 The KIDs of an open piece of the Kerr slice (from line 158)

(ii) *$\xi^r=\xi^z=0$.* The two quadratic Weyl invariants  ... together with $\mathrm{Ric}=0$). A Killing field annihilates [-both.-]{+both, because its local flow consists of isometries that preserve the orientation.+} $W_1$ is a holomorphic
function of $\zeta=r+iaz$ ... $\xi=c_1\partial_t+c_2\partial_\phi$ locally.
$U$ minus the axis is [-connected,-]{+connected (the axis consists of curves, and $\dim U=3$),+} so the constants are global, and by continuity the formula holds on the axis. $\square$

## Change 8: 2.5 Notation used later (for reference) (from line 174)

| Symbol | Meaning | Where |
 ... | Lemma 4.1; Prop. 4.2 |
| [-$V_{\rm raw}$,-]{+$V_{\mathrm{raw}}$,+} $V_n$, $V_1$, $V_2$ | raw wave, exact ... a local meaning: $\kappa_i,\hat\kappa_i$ are ring values [-(5.7),-]{+(Section 5.7),+} $\kappa_p$ is a chart (A.3), $\kappa(r)$ is ...  from the source is the weight $\varphi$.{+ $s$ is the parameter of the weight in Section 4 (there $s=1$), the sign of a wave in Section 5, the coordinate with $r=r_++s^2$ in Sections 2.2, 7 and 10, and a Sobolev exponent in A.5 and A.6. $n$ is the future unit normal, the wave number in Section 5, and the dimension in
quotations from the source. $b$ is the pair $(K,g)$; in Section 5, $b$, $b_i$ are profiles of waves. $h$ is a variation of $g$; in Appendix B, $h=\mathcal L_\xi\mathbf g$. $c$ is the number (5.19); $c_1$, $c_2$, $c_a$ are constants.+}

## Change 9: 3. The annulus and the approximate data (from line 193)

{+```text
r = 9/5     1801/1000                                                           22
  S ───────────┼───────────── shell Ω (the data are corrected here) ─────────────┼────────►
     Kerr,     │  tube T1       ergoregion      χ: 0 → 1            tube T2      │   Kerr,
     mass 1    │  r ≈ 1.8036    r ≤ 2           for 5 ≤ r ≤ 10      r ≈ 20.208   │   mass 1−ε
               │  wave, s = +1                  (interpolation)     wave, s = −1 │   same m·a
```+}

## Change 10: 3. The annulus and the approximate data (from line 204)

*Outer data.* For small $\varepsilon\ge0$ let $U_\varepsilon$ be the pair $(g,P)$ of the slice [-$t_{\rm BL}=0$-]{+$t_{\mathrm{BL}}=0$+} of Kerr with mass $m_\varepsilon=1-\varepsilon$ and $a_\varepsilon=\frac{3/5}{1-\varepsilon}$, ...  on $\{r\ge r_a\}$, and smooth in $\varepsilon$.

## Change 11: 4.1 The theorem that is used, quoted (from line 258)

{+*The Hölder statements.* CD Theorem 5.9 belongs to $\psi=e^{-s/x}$. CD Proposition 5.10 is printed for every $t>0$, with the Hölder weight $e^{t/x}$ and the Sobolev weight $x^{-n}e^{t/x}$, and does not say how $t$ is related to $s$. The text before it (p. 26) says that $e^{s/x}$ can be replaced
by $x^{2a}e^{s/x}$ in CD Theorem 5.9 for any $a\in\mathbb R$ ("we leave the details to the reader"), and that this is needed to pass to Hölder spaces. So I read CD Proposition 5.10 as a statement about $\psi=x^ne^{-t/x}$. For this weight the indicated argument closes: the scaled interior estimate (CD 5.13), p. 26, which is
(CD B.4), p. 61, is applied in CD Proposition 3.16 (p. 17) to potentials $(Y,N)\in L^2_\psi$ with the Hölder weight $\psi^2e^{t/x}$; it needs $\psi^2e^{t/x}x^{-n}\le C\psi$, and here the two sides are equal for $C=1$. For $\psi=e^{-s/x}$ the same condition says $t<s$, and the inclusion (CD 3.25), p. 17, needs
$\int_0x^8e^{(2s-4t)/x}dx<\infty$, that is $t\ge s/2$. I keep $\psi=e^{-1/x}$, for which $t=\frac12$ is admissible (row H17). The proof in Section 4.4 does not depend on this, because it does not use the Hölder statements: smoothness of the correction on $\overline\Omega$ and its extension by zero are proved in Section A.5.+}

## Change 12: 4.2 Hypothesis table (from line 265)

Setting: $\overline M=\overline\Omega$, $n=3$, [-$s=t=1$,-]{+$s=1$, $t=\frac12$,+} $(K_0,g_0)=b_*=(K_*,g_*)$, $x$ as in Section 3, base ... 5.10 | $s=1$, $n=3$, $k_0=2$ | $k=2$ [-for-]{+is+} [-existence;-]{+used;+} every $k\ge2$ [-for-]{+is+} [-smoothness-]{+admissible+} |
| H3 | $(K_0,g_0)$ solves the ... | the Kerr slice | $\Psi(b_*)=0$ (Section [-2.2,-]{+2.2; exact, by+} check [-1);-]{+11);+} no cosmological constant in (CD 2.1) | ... Prop. 5.10, pp. 26–27 | the same [-source-]{+source, $t=\frac12$+} | the same: compact [-support-]{+support, so this holds for every $t>0$; on the weight $\psi$ that belongs to $t$ see 4.1+} |
| H12 | $(\delta J,\delta\rho)\in C^\infty_{x^2,e^{s/x}}$, ... source; smooth base data | the same. [-Conclusion-]{+The+} [-used:-]{+conclusion, that+} the correction extends smoothly by $0$ across [-$\partial\Omega$-]{+$\partial\Omega$, is not taken from here; it is proved in Section A.5+} |
| H13 | the kernel $\mathcal ...  a Lipschitz bound, in Appendix A |{+
| H17 | conditions on the weights in the abstract theorems behind CD Thm 5.9 and CD Prop. 5.10 (used in the source, not repeated in these statements) | (CD A.2), p. 58; (CD B.1)–(CD B.3), pp. 60–61; (CD 3.15)–(CD 3.18), (CD 3.20), p. 15; CD Def. 3.12, p. 16; (CD 3.25), p. 17 | $\phi=x^2$, $\psi=e^{-1/x}$, Hölder weight $\psi^2e^{t/x}=e^{-3/(2x)}$ | $x^2\partial_x$ multiplies $e^{c/x}$ by the constant $-c$, so the derivative conditions hold; (A.5) gives the comparison on balls of radius comparable to $\phi(p)$; (CD 3.20): $\psi^2\phi^2e^{3/(2x)}=x^4e^{-1/(2x)}$ is bounded; (CD 3.25): the integrand is $x^8$; CD Def. 3.12 follows from (CD B.4), because $x^{-3}e^{-1/(2x)}$ is bounded |+}

## Change 13: 4.2 Hypothesis table (from line 290)

*Proof.* By (2.3), $J=-2\mathcal M/\sqrt g$ and  ... An element of $\mathcal K_0$ is in [-$H^1_{\rm loc}\times-]{+$H^1_{\mathrm{loc}}\times+}
[-H^2_{\rm loc}$-]{+H^2_{\mathrm{loc}}$+} and satisfies $\mathcal L_Yg_*=2NK_*$, $\nabla\nabla N=\Lambda(Y,\nabla Y,N)$ ...  $e_a\in\mathring H^1\times\mathring H^2$, and $e_a\in\mathcal K_0$. $\square$

## Change 14: 4.3 What the quoted theorem gives, and what it leaves open (from line 305)

* (O1) continuity of $w$ in $b$  ... of CD Theorem 8.1, p. 37; Section {+8.6, p. 50; Section +}8.9, [-p.-]{+pp. 55 and+} 57)
  check the limit of these maps ... details are left to the reader" (p. [-26),-]{+26). This concerns the weight $\psi$ (Section 4.1),+} and whether $\epsilon$[- there-] depends on $k$, which matters for CD ...  its end on why it works here.)

## Change 15: 4.4 The solver with parameters (from line 324)

*First proof: from the quoted theorem.* Take $k=2$. [-Existence,-]{+Existence+} [-smoothness,-]{+of+} [-the-]{+a+} [-infinite-order-]{+small+} [-vanishing-]{+solution+} and (4.1) (with $\hat g=g_b$, the metric of $b$) are CD Theorem [-5.9 and
CD Corollary 5.11,-]{+5.9,+} whose hypotheses were[- -]{+
+}checked in Section 4.2. [-For-]{+That theorem gives no bound for $(Y,N)$, and it does not say whether+} the [-rest-]{+solution+} [-write-]{+is unique or continuous in $b$. So I go through its proof once more, with $b$ as a parameter. Write+}
$$F_b(y)=\psi^{-2}\big\{\Psi(b+\psi^2\Phi_\varphi^2P_b^*y)-\Psi(b)\big\},\qquad f_b=\pi_bF_b,\qquad \pi_b=\pi_{\mathcal K_0^{\perp_{g_b}}},$$
for $y$ in ... with values in $\mathcal Z_b=\mathcal K_0^{\perp_{g_b}}\cap(H^3_{x^2,\psi}\times H^2_{x^2,\psi})$. [-The-]{+If+} [-solution-]{+$f_b(y)=-\pi_b\psi^{-2}\Psi(b)$,+} [-is-]{+then+}
[-$w=\psi^2\Phi_\varphi^2P^*_by(b)$-]{+$w=\psi^2\Phi_\varphi^2P^*_by$+} [-with-]{+satisfies+} [-$f_b(y(b))=-\pi_b\psi^{-2}\Psi(b)$.-]{+(4.1).+} Two facts are used.

## Change 16: 4.4 The solver with parameters (from line 333)

[-So-]{+Put $R_1=\min\{R,1/(2C_1C_2)\}$. *Solution+} with [-$R_1=\min\{R,1/(2C_1C_2)\}$,-]{+a bound.* Note $f_b(0)=0$. By the two facts, for small $\delta$ the map $y\mapsto y-Df_b(0)^{-1}\big[f_b(y)+\pi_b\psi^{-2}\Psi(b)\big]$ is a contraction, with constant $\frac12$, of the ball $\{\|y\|\le R_1\}$ of $\mathcal Y_b$ into itself. Its fixed point $y(b)$ solves the equation, and
$$\|y(b)\|\le2C_1\|\pi_b\psi^{-2}\Psi(b)\|\le C\|\Psi(b)\|_{C^3(\mathcal C)},\qquad C\text{ independent of }b .$$
(At this point the source uses CD Proposition G.1, pp. 77–78, with $(\delta K,\delta g)$ as the unknown, p. 14; this gives the corresponding bound for $(\delta K,\delta g)$, but not for $(Y,N)$.) The same two facts give+}
$$\|f_b(y)-f_b(y')\|\ge\tfrac1{2C_1}\|y-y'\|\qquad\text{for }y,y'\in\mathcal Y_b,\ \|y\|,\|y'\|\le R_1.\tag{4.2}$$
[-The solution of CD Theorem 5.9 comes from CD Proposition G.1 (pp. 77–78), which also gives $\|y(b)\|\le C\|\pi_b\psi^{-2}\Psi(b)\|\le C\|\Psi(b)\|_{C^3(\mathcal C)}$ with $C$ independent of $b$. -]So [-for small $\delta$ it lies in the ball of (4.2), and it-]{+$y(b)$+} is the only solution [-there.-]{+in this ball. Put $w(b)=\psi^2\Phi_\varphi^2P^*_by(b)$.+} Item 2 follows from the embedding [-(A.12).-]{+(A.12), which holds with $\Phi_\varphi P_b^*$ in place of $T_0$ as well.+} *Continuity.* Let $b_j\to b$ in $C^6$,
$y_j=y(b_j)$, ... and $w(b_j)\to w(b)$ in $C^2$ by (A.12). [-Item-]{+*Smoothness+} [-4-]{+and+} [-is-]{+item+} [-(A.14).-]{+4.*+} The proof in Section A.5 applies {+to $y(b)$, which is small in $H^5_{x^2,\psi}\times H^6_{x^2,\psi}$, +}with $\Phi_\varphi P_b^*$ in place of [-$T_0$;-]{+$T_0$+} [-its-]{+and $g_b$ in place of $g_*$ in the definition of $\mathsf k$. It shows that $w(b)$ is smooth on $\overline\Omega$ and vanishes to infinite order on $\partial\Omega$, and it gives (A.14). The+} coefficients{+ of $\Phi_\varphi P_b^*$+} contain $\mathrm{Ric}(g)$ and $\nabla K$, which the ... nothing from the source except
the idea. {+The first proof is not independent of it, because it uses Lemma A.4, (A.12) and Section A.5. +}$\square$

## Change 17: 5.1 The raw wave (from line 375)

For small real $e$ let
$$u=\frac{e\,b\cos n\phi}{n},\qquad g_e=\mathrm{diag}(e^uA_1,e^{-u}A_2,X^2),\qquad P_e=P_*+e\,v,$$
$$v=-\frac{s\,b\sqrt{g_*}}{2X}\sin n\phi\,\big(A_1^{-1}\partial_r\otimes\partial_r-A_2^{-1}\partial_z\otimes\partial_z\big).\tag{5.2}$$
The *raw wave* is [-$V_{\rm raw}=\frac-]{+$V_{\mathrm{raw}}=\frac+} d{de}(g_e,P_e)|_{e=0}=(h,v)$ with $h=\frac{b\cos n\phi}n\,\mathrm{diag}(A_1,-A_2,0)$.

## Change 18: 5.1 The raw wave (from line 410)

By (5.4), with $L:=D(\mathcal H,2\mathcal M)_*$,
[-$$L\,V_{\rm raw}=\mathrm{Re}\big(S_n(r,z)e^{in\phi}\big),\qquad\mathrm{supp}\,S_n\subset\mathrm{supp}\,b,\qquad\|S_n\|_{C^j}\le-]{+$$L\,V_{\mathrm{raw}}=\mathrm{Re}\big(S_n(r,z)e^{in\phi}\big),\qquad\mathrm{supp}\,S_n\subset\mathrm{supp}\,b,\qquad\|S_n\|_{C^j}\le+} C_j\ \text{ for all }n.\tag{5.6}$$
Only the ...  in $\cos n\phi,\sin n\phi$ with $\phi$-independent coefficients.

## Change 19: 5.3 R5: the exact wave (from line 450)

Put
[-$$V_n=V_{\rm raw}-\mathrm{Re}\big((\mathcal-]{+$$V_n=V_{\mathrm{raw}}-\mathrm{Re}\big((\mathcal+} R_nS_n)e^{in\phi}\big).\tag{5.12}$$
By (5.6) and Lemma 5.2, $LV_n=0$, ... (5.7), $h_c=O(n^{-2})$ and $\partial_\phi h_c=O(n^{-1})$, $p_c=O(n^{-1})$, so
[-$$\|V_n-V_{\rm raw}\|_{H^1\times-]{+$$\|V_n-V_{\mathrm{raw}}\|_{H^1\times+} L^2}\le [-C/n,\qquad\|V_{\rm raw}\|_{H^1\times-]{+C/n,\qquad\|V_{\mathrm{raw}}\|_{H^1\times+} L^2}\le C,\tag{5.13}$$
where $H^1\times L^2$ refers to the metric and momentum parts.

## Change 20: 5.4 R3: the quadratic charge from the path (from line 458)

The path $U_e=(g_e,P_e)$ satisfies [-$U_e=U_*+eV_{\rm raw}+\frac{e^2}2V^{(2)}+O(e^3)$-]{+$U_e=U_*+eV_{\mathrm{raw}}+\frac{e^2}2V^{(2)}+O(e^3)$+} with $V^{(2)}=\big(\frac{b^2\cos^2n\phi}{n^2}\,\mathrm{diag}(A_1,A_2,0),0\big)$, which has compact support in the tube. So
[-$2\Phi_2=D^2\Phi_*[V_{\rm raw},V_{\rm raw}]+D\Phi_*V^{(2)}$,-]{+$2\Phi_2=D^2\Phi_*[V_{\mathrm{raw}},V_{\mathrm{raw}}]+D\Phi_*V^{(2)}$,+} and by Lemma 2.1
[-$$q(V_{\rm raw})=-\mathcal-]{+$$q(V_{\mathrm{raw}})=-\mathcal+} P(\Phi_2).\tag{5.14}$$

## Change 21: 5.5 R4: evaluation (from line 464)

By (5.14), (2.11) and (5.5),
[-$$q(V_{\rm raw})_1=-\frac1{16\pi}\int(N\mathcal-]{+$$q(V_{\mathrm{raw}})_1=-\frac1{16\pi}\int(N\mathcal+} H_2+2\beta\mathcal M_{\phi,2})=\frac1{16\pi}\int\Big(\frac NX+s\beta\Big)\frac{b^2}X\sin^2(n\phi)\,dV_*+O(n^{-2}),$$
[-$$q(V_{\rm raw})_2=-\frac1{8\pi}\int\mathcal-]{+$$q(V_{\mathrm{raw}})_2=-\frac1{8\pi}\int\mathcal+} M_{\phi,2}=\frac s{16\pi}\int\frac{b^2}X\sin^2(n\phi)\,dV_* .$$
All factors except $\sin^2n\phi$ ... so $\sin^2$ may be replaced by $\frac12$:
[-$$q(V_{\rm raw})=\int\Big(\frac-]{+$$q(V_{\mathrm{raw}})=\int\Big(\frac+} NX+s\beta,\ s\Big)d\mu_b+O(n^{-2}).\tag{5.15}$$

## Change 22: 5.6 R6: the charge form is bounded on $H^1\times L^2$ (from line 479)

By (5.13) and (5.16), [-$|q(V_n)-q(V_{\rm raw})|\le-]{+$|q(V_n)-q(V_{\mathrm{raw}})|\le+} C/n$. With (5.15) this is (1), and Proposition 5.1 is proved. $\square$

## Change 23: 6.3 Solving for the amplitudes (from line 556)

*Conclusion.* $\mathcal P(\Phi(U_{\varepsilon,\xi(\varepsilon)}))=0$, so $\Phi(U_{\varepsilon,\xi(\varepsilon)})=0$ on $\Omega$  ... and $m_\varepsilon a_\varepsilon=3/5$. It has $E=1-\varepsilon$ and [-$P=0$.-]{+$P=0$, by (6.1) and because $K=O(r^{-3})$ in an orthonormal frame, by (2.6).+} The manifold is complete, because it is ... $\|w\|_{C^k}=O_k(\sqrt\varepsilon)$. $\varepsilon_0$ does not depend on $k$. {+On $\{r\ge r_b\}$ the data are explicit; see Section 9. +}$\square$

## Change 24: 6.4 A second proof of the final step, without degree and without continuity in the base data (from line 568)

Let $\tau=\sqrt\varepsilon\in(-\tau_0,\tau_0)$ be the parameter (the formulas  ... with *no* projection left and with correction [-$w=\varepsilon\,\psi^2\Phi_\varphi-]{+$w=\psi^2\Phi_\varphi+} [-T_0y(\tau)$,-]{+T_0(\varepsilon\,y(\tau))$. Here $y(\tau)$ is bounded, so $\varepsilon\,y(\tau)$ is small, and $w$ is+} smooth and flat on $\partial\Omega$ by Section [-A.5.-]{+A.5, applied to $\varepsilon\,y(\tau)$.+} It has all the properties used in Section 6.3. $\square$

## Change 25: 8. Data without continuous symmetry (from line 614)

Let $\mathsf U$ be the data of  ... on the graph. The new data are [-smooth,-]{+smooth and complete, and they are vacuum, because the graph lies in a+} vacuum [-and complete.-]{+spacetime.+} They are unchanged for
$r\le r_b+1$ and ...  and Section 7 applies word for word.

## Change 26: 9. The Corollary and exterior conditions (from line 628)

*Corollary.* The fields on $S$, with all  ... and $\frac A{4\pi}-2J=\frac{18}5-\frac65=\frac{12}5>0$, so the branch condition [-is-]{+in+} [-strict.-]{+(1.1) holds strictly.+} By Theorem A, $m=1-\varepsilon$. $\square$ (Check 6.)

## Change 27: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 639)

In Theorem A both expansions of $S$  ...  trapped surface, $\theta_+=0>\theta_-$, the following corollary applies.{+ It also covers a quantity $J$ that is only required to
take the Kerr–Newman value on cross-sections of the future event horizon that do not meet the bifurcation sphere.+} Nothing else depends on it.

**Corollary 10.1.** ... $0<\varepsilon<\varepsilon_0$ ($\varepsilon_0$ from Theorem A) there are {+smooth, +}complete vacuum data [-as-]{+on+} [-in-]{+$M_K$ and a sphere $S_\eta\subset\{r_+<r<r_a\}$ with the following properties. Items 2, 4 and 5 of+} Theorem [-A,-]{+A+} [-with-]{+hold.+} [-item 1 replaced by: on-]{+On+} $M_-\cup [-S_\eta\cup\{r\le-]{+S\cup\{r\le+} r_a\}$ the data are those of a ... the future event horizon of the designated [-side.-]{+side that does not meet the bifurcation sphere.+} $S_\eta$ has area $72\pi/5$, $\theta_+=0$ and [-$\theta_-<0$,-]{+$\theta_-<0$. It is outermost, and+} it [-is-]{+has strictly less area than every other enclosure towards+} the [-outermost-]{+designated+} [-MOTS-]{+end; here $M_-$, $S$, $M_+$ in the
definitions of Section 1 are replaced by $M_-^\eta$, $S_\eta$, $M_+^\eta$, where $M_\pm^\eta$ are the two components of $M_K\setminus S_\eta$+} and [-strictly-]{+$M_+^\eta$+} [-minimizes area among enclosures towards-]{+contains+} the designated end. The Corollary of Section ... $S_\eta$ in place of $S$.

*Proof.* Let [-$\Sigma_0=\{t_{\rm BL}=0\}$,-]{+$\Sigma_0=\{t_{\mathrm{BL}}=0\}$,+} $s$ the coordinate of Section 2.2, and ... $S$, and let $f$ be a smooth {+axisymmetric +}function on $\Sigma_0$, supported in $|s|<s_c$, [-with $f=v$-]{+that+} near [-$S$.-]{+$S$ is equal to $v$ and independent of $s$.+} Move $\Sigma_0$ along a timelike vector field ... time $\eta f$. For small $\eta$ this [-gives-]{+is an embedding of $M_K=\Sigma_0$ onto+} a smooth spacelike hypersurface $\Sigma_\eta$, [-equal-]{+and+} [-to-]{+it+} [-$\Sigma_0$-]{+is the identity+} for
$|s|\ge s_c$.{+ I identify $\Sigma_\eta$ with $M_K$ by this embedding; $r$ and $s$ remain functions on $M_K$.+} The future horizon $\mathcal H^+$ of the ... over $S$, with initial velocity $v(n+\nu)$ in [-$\eta$.-]{+$\eta$; since $v>0$, for small $\eta>0$ it lies in $\{r_+<r<r_a\}$ and does not meet the bifurcation sphere.+} $\mathcal H^+$ is a Killing horizon: its ... along $\nu$ and the effect $\mathcal B [-v$-]{+f$+} of moving the hypersurface with speed [-$v$-]{+$f$+} along [-$n$.-]{+$n$, with $\mathcal B$ linear.+} *First effect:* the spheres $S_{r_++s^2}$ have at ... *Second effect:* the isometry $(t,\phi)\mapsto(-t,-\phi)$ of Kerr {+extends smoothly across $S$. It +}maps $\Sigma_0$ and $S$ to themselves and reverses $n$. So $\mathcal [-B(v\circ\iota)=-(\mathcal-]{+B(f\circ\iota)=-(\mathcal+} [-Bv)\circ\iota$-]{+Bf)\circ\iota$+} with [-$\iota:\phi\mapsto-\phi$-]{+$\iota:\phi\mapsto-\phi$.+} [-on $S$. $v$-]{+$f$+} is axisymmetric, hence so is $\mathcal [-Bv$,-]{+Bf$,+} and $\mathcal [-Bv=-\mathcal-]{+Bf=-\mathcal+} [-Bv=0$.-]{+Bf=0$.+} So $H(S_\eta)=\eta\,\mathsf h+O(\eta^2)>0$ for small $\eta>0$, and
$\theta_-(S_\eta)=\theta_+(S_\eta)-2H(S_\eta)=-2H(S_\eta)<0$.

## Change 28: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 661)

*Conclusion.* The data of Theorem A are [-the-]{+those+} [-Kerr slice-]{+of+} $\Sigma_0$ [-for-]{+on+} [-$r\le-]{+$M_-\cup+} [-r_a$;-]{+S\cup\{r\le r_a\}$;+} replace [-this-]{+them+} [-part-]{+there+} by the data of [-$\Sigma_\eta$ on $M_-\cup\{r\le r_a\}$.-]{+$\Sigma_\eta$.+} The leaves $S_{\eta,s}$ and the spheres $S_r$, $r\ge r_++s_c^2$, foliate [-the-]{+$S_\eta\cup+} [-exterior of $S_\eta$-]{+M_+^\eta$+} with $H>0$ and, outside $S_\eta$, $\theta_+>0$. {+Let $\hat s$ be the function on $S_\eta\cup M_+^\eta$ that is equal to $s$ on $S_{\eta,s}$ and to $\sqrt{r-r_+}$ on $S_r$, $r\ge r_++s_c^2$. It is smooth, and $d\hat s\ne0$.
+}The proofs in Sections 7.2 and 7.3 [-use-]{+hold+} [-only-]{+with+} [-this-]{+$M_\pm^\eta$,+} [-(in-]{+$S_\eta$, $\hat s$ in place of $M_\pm$, $S$, $r$: in 7.2 take the supremum of $\hat s$ over $E\cap M_+^\eta$; in+} 7.3 take [-$\nu$-]{+$\nu=\nabla\hat+} [-to-]{+s/|\nabla\hat+} [-be the unit normal of
the leaves,-]{+s|$,+} extended a little across [-$S_\eta$).-]{+$S_\eta$; for large $r$ nothing changes.+} $\varepsilon_0$ is not affected, since the change ...  of the Kerr horizon, so $J(S_\eta)=3/5$. $\square$

## Change 29: Appendix A. A direct proof of Proposition 4.2 (from line 668)

The weights are (3.1): $\varphi=x^2$, $\psi=e^{-1/x}$, on  ... $L^2_\psi$ has the norm $\int\psi^2|\cdot|^2d\mu_*$. Write $y=(Y,N)$. {+The first component of $\Psi$ is a covector field; vector and covector fields are identified by $g_*$ throughout this appendix, so that $y$, $\mathcal K_0$ and the values of $\Psi$ lie in the same spaces. +}$C$ denotes constants that depend only on $b_*$, $\Omega$, $x$ and $\mathcal C$.{+

*Plan.* A.1 defines the weighted adjoint $T_0$ of the linearized constraints and $L_0=T_0^*T_0$. A.2 shows that $T_0$ is bounded below modulo the KIDs: near $\partial\Omega$ by weighted integral inequalities, in the interior by compactness. A.3 turns this into an isomorphism of weighted Sobolev spaces.
A.4 solves the nonlinear projected equation by a contraction. A.5 shows that the correction is smooth and vanishes to infinite order at $\partial\Omega$. A.6 lists the textbook facts.+}

## Change 30: A.5 Smoothness up to and across the boundary (from line 800)

By induction $\hat y$ is bounded in  ... 6.4 the same argument applies with $\mathsf [-k=0$.-]{+k=0$ and with the element $\varepsilon\,y(\tau)$, which is small in $H^5_{\varphi,\psi}\times H^6_{\varphi,\psi}$ for small $\varepsilon$, in place of $y(b)$.+} $\square$

*Remark (a caveat in the source).* ... have enough regularity for the bootstrap" (pp. [-14–15)-]{+14–15;+} [-and-]{+the point there is that the solutions are less regular than the starting data). On p. 18, on the case "when all the objects at hand are smooth",
they repeat+} that it "does not appear to work for solutions in[-
-]{+ +}Sobolev [-spaces" (p. 18),-]{+spaces",+} and they pass to weighted Hölder spaces. [-The reason they-]{+They+} give [-is-]{+no+} [-the-]{+further+} [-limited regularity of the coefficients; in-]{+reason;+} their [-setting-]{+statements+} [-the-]{+are+} [-base-]{+for+} [-data-]{+general+} [-have finite differentiability,-]{+$n$+} and [-$n$,-]{+$k$.+} [-$k$-]{+The+} [-are-]{+argument+} [-general.-]{+above+} [-Here-]{+does not meet this difficulty.+} $b$ is smooth, so the only coefficients ...  C^{4,\alpha}$ on (CD Proposition 3.17, p. 18).

## Change 31: A.6 Textbook facts used in this appendix (from line 811)

Rellich's theorem; the Riesz representation theorem; the interpolation $\|\nabla N\|_{L^2}\le\epsilon\|\nabla\nabla N\|_{L^2}+C_\epsilon\|N\|_{L^2}$; {+density of smooth compactly supported functions (cut-off and mollification); the spaces $H^{-1}$, $H^{-2}$ as duals of $H^1_0$, $H^2_0$, and multiplication by $C^i$ functions on $H^{-i}$; +}the characterization of $H^1$ by difference quotients;{+ difference quotients map $H^s$ to $H^{s-1}$ for every integer $s$, with a bound independent of the step $h$, they satisfy a Leibniz rule, and their commutators (and those of derivatives) with multiplication by a smooth function are of one order less, uniformly in $h$; a covering of Vitali type with bounded overlap (the argument is indicated in A.3); smoothness of a map between $\ell^2$-sums that follows from uniform bounds on the summands (Lemma A.4); a function on $\Omega$ all of whose derivatives are $O(x^N)$ for every $N$ extends by zero to a smooth function;+} Sobolev embedding in dimension 3, and its ...  functions act on it; the contraction principle.

## Change 32: Appendix B. KIDs of vacuum data extend to Killing fields (from line 823)

*Proof.* [-The-]{+*Reduction+} [-statement-]{+to acausal $U$.* (Not needed for the slice $t_{\mathrm{BL}}=0$, because $t_{\mathrm{BL}}$+} is [-local:-]{+a time function on $\{r>r_+\}$.) Take a locally finite cover of $U$ by open pieces $U_i$, each acausal in a small spacetime neighbourhood, and open sets $U_i'\Subset U_i$ that still cover $U$. If the lemma holds for each $U_i$, restrict the
extensions to the tubes over $U_i'$ that consist of short pieces of the normal geodesics of $U$, with lengths bounded by one small positive continuous function on $U$. Two such tubes meet in the tube over $U_i'\cap U_j'$, and every component of it meets $U$. So the extensions agree there+} by the uniqueness [-part,-]{+part.
From+} [-local extensions agree-]{+now+} on [-overlaps. So assume that-]{+let+} $U$ [-is-]{+be+} acausal, and let $\mathcal U$ be the ...  and $h(n,e)=\mathbf g(\nabla_n\xi,e)+\mathbf g(\nabla_e\xi,n)$ for $e\in TU$.

## Change 33: 11. Verification (from line 842)

| Check | Script | What it  ... $<10^{-45}$ |
| 11 | `check_weyl.py` | {+the +}Kerr{+ metric of Section 2.2+} in the coordinates $(t,r,z,\phi)$:{+ its two forms agree;+} $\mathrm{Ric}=0$; the two quadratic curvature invariants are ...  over $\mathbb Q(m,a,r,z)$ | identities hold |{+

*Numerical evidence for Lemma A.2 (not part of the proof).* An AI reviewer wrote a Galerkin code for the smallest eigenvalues of $L_0$ on $\Omega$ with the weights (3.1); I compared it with (CD 2.4) and ran it again on finer meshes. The trial functions vanish for $x<x_{\min}$. For azimuthal number $0$ the two
smallest eigenvalues tend to $0$ when $x_{\min}$ decreases and the mesh is refined: from $1.9\cdot10^{-10}$ and $6.1\cdot10^{-10}$ at $x_{\min}=0.09$ to $1.2\cdot10^{-14}$ and $1.8\cdot10^{-11}$ at $x_{\min}=0.06$ on the finest mesh. The third stays near $5.9\cdot10^{-8}$ ($5.95\cdot10^{-8}$ and $5.85\cdot10^{-8}$). For azimuthal numbers $1,2,3$ the smallest ones
are $4.1\cdot10^{-9}$, $5.5\cdot10^{-7}$, $2.5\cdot10^{-6}$. A second AI reviewer recomputed the case $x_{\min}=0.06$ with an independent code: two values below $2\cdot10^{-13}$, then $5.846\cdot10^{-8}$; $4.059\cdot10^{-9}$ and $5.488\cdot10^{-7}$ for azimuthal numbers $1$ and $2$ (`reviews/round2_D_solver.md`). This agrees with $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$. Galerkin values are upper bounds, so this supports the lemma but does not prove it. Code and
outputs: `verify/evidence_eigenvalues/`.

*Formula (1) in the two tubes of Section 5.7 (illustration, not part of the proof).* Check 5 uses thicker tubes and moderate $n$. An AI reviewer wrote an independent floating-point code for the exact wave $V_n$ of (5.12); I ran it again at the circles $r_1$, $r_2$ with half-width $10^{-3}$. The charges $q(V_n)$ converge to (1): the largest relative deviation
is $2.7\cdot10^{-4}$ for tube 1 at $n=64000$ and $5.8\cdot10^{-5}$ for tube 2 at $n=6.4\cdot10^6$. The quotients (first entry)/(modulus of the second entry) are $-0.1468$ and $0.0471$, as in the table of Section 5.7. For the single value $n=1.6\cdot10^6$ in both tubes, the normalized charges (5.18) are $(-0.14680,1)$ and $(0.04714,-1)$, so $\hat\kappa_1+\hat\kappa_2\approx-0.0997$ and $c\approx10.03$. Code and outputs: `verify/evidence_waves/`.

*The projected solver in a model (illustration, not part of the proof).* An AI reviewer ran the solver of Appendix A from beginning to end, with an independent code, in a spherically symmetric model: data near the Painlevé–Gullstrand slice of Schwarzschild on the shell $3<r<6$, where $K\ne0$ and there is one KID. I ran it again. For base data that interpolate between the
masses $1$ and $1-\varepsilon$, $\varepsilon=10^{-3}$, the successive corrections of the iteration in A.4 have norms $3\cdot10^{-2}$, $5\cdot10^{-6}$, $10^{-9}$, $2\cdot10^{-13}$; (4.1) holds pointwise up to an error that falls when the mesh is refined; and the remaining charge is $-4\varepsilon(1+8\cdot10^{-5})$, the analogue of Lemma 6.1. Code and outputs: `verify/evidence_solver/`.+}

## Change 34: What the proof rests on (from line 869)

*Textbook facts*, used without [-proof:-]{+proof, by section:+}
* [-Appendix A:-]{+2.2:+} the [-facts-]{+maximal+} [-listed-]{+Kerr+} [-in-]{+extension,+} [-A.6.-]{+its two-ended slice $t_{\mathrm{BL}}=0$ and its bifurcation sphere.+}
* [-Section-]{+2.2,+} [-2-]{+8, 10: the Gauss+} and [-Appendix-]{+Codazzi+} [-B:-]{+equations (a spacelike hypersurface of a vacuum spacetime has vacuum data).
* 2.3: the first variation of $\sqrt g\,R$;+} the vacuum evolution equations for arbitrary lapse and shift, in Hamiltonian [-form;-]{+form.
* 2.4: the flow of a Killing field preserves curvature invariants; a connected 3-manifold remains connected when curves are removed.
* 5.1: the Gauss equation for a foliation with lapse. (Its consequence (5.3) is also an exact computer-algebra identity, check 4.)
* 6: Taylor's formula and the implicit function theorem in Banach spaces (6.4); Brouwer's theorem, and for its second formulation the homotopy invariance of the degree (6.3); the interpolation inequality between $C^2$, $C^k$ and $C^{2k-2}$ (item 5 in 6.3); the flux integrals that define $E$ and $P$ of an asymptotically flat end (6.3).
* 7: comparison of the mean curvatures of two surfaces that touch from one side; for sets of finite perimeter, the Gauss–Green formula, the coarea formula, and cutting by almost every level set.
* 8 and Appendix B: a Killing field on a connected manifold is determined by its value and first derivative at one point.
* 10 only: the event horizon of Kerr is a Killing horizon and has zero expansion; the isometry $(t,\phi)\mapsto(-t,-\phi)$ extends smoothly across $S$; the first variation of the mean curvature is linear in the speed.
* Appendix A: the facts listed in A.6.
* Appendix B:+} existence, uniqueness and smoothness for linear wave ... acausal hypersurface is such a neighbourhood; the [-maximal-]{+identity+} [-Kerr-]{+$\nabla^\mu+} [-extension.
*-]{+h_{\mu\nu}-\frac12\nabla_\nu\,\mathrm{tr}\,h=\Box\xi_\nu+R_{\nu\mu}\xi^\mu$
  for+} [-Section-]{+$h=\mathcal+} [-6:-]{+L_\xi\mathbf+} [-Taylor's formula and-]{+g$;+} the [-implicit-]{+linearized+} [-function-]{+Ricci+} [-theorem in Banach spaces (6.4); Brouwer's theorem, and for its second formulation the homotopy invariance of the degree (6.3); the interpolation inequality between $C^2$, $C^k$ and $C^{2k-2}$ (item 5 in 6.3).
* Section 7: comparison of the mean curvatures of two surfaces that touch from one side; for sets of finite perimeter, the Gauss–Green formula, the coarea formula, and cutting by almost every level set.
* Section 8 and Appendix B: a Killing field on a connected manifold is determined by its value and first derivative at one point.
* Section 10 only: the event horizon of Kerr is a Killing horizon and has zero expansion;-]{+tensor;+} the first variation of the [-mean-]{+second+} [-curvature-]{+fundamental+} [-is-]{+form+} [-linear-]{+of+} [-in-]{+a hypersurface under a change of+} the [-speed.-]{+ambient metric that vanishes on the hypersurface.+}

*Exact computation:* the ring values (check 6, rational [-numbers)-]{+numbers); $\mathrm{Ric}=0$+} and the curvature invariants (2.12) [-of-]{+for the+} Kerr{+ metric+} (check 11, computer algebra).

## Change 35: 12. Relation to the earlier package and to the literature (from line 891)

*To the earlier package [-(issue-]{+of this project (submitted as Physics Commons issue+} #8757).* The theorem is the same. New ... Theorem 2, whose proof is written out [-only -]near Minkowski [-data;-]{+data, with a remark on the changes for the general case;+} (ii) uniqueness and continuity in the base ...  E. Delay, arXiv:gr-qc/0301073v2, <https://arxiv.org/abs/gr-qc/0301073>. The quoted theorem.{+ The arXiv page (opened 2026-12-27) gives v2 as the latest version, the journal reference Mem. Soc. Math. France 94 (2003) 1–103, and no erratum. The page numbers used here are those of v2; the printed version was not opened.+}
* J. Corvino, R. M. Schoen, arXiv:gr-qc/0301071v1, ...  their (A.2); verified again by check 11.
