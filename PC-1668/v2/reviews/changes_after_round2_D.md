# Changes against `solution_as_reviewed_round2D.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text. Not listed: a purely typographical replacement of `\operatorname{X}` by `\mathrm{X}` with thin spaces, made everywhere.

## Change 1: 1. Statement (from line 39)

1. $(g,K)=(g_K,K_K)$ on $M_-\cup S\cup\{r_+<r\le r_a\}$. So  ... mass $1-\varepsilon$ with the same signed angular
   [-momentum.-]{+momentum (Section 2.3), that is, with the same product $ma=3/5$ of mass and rotation parameter.+} So the designated end has $E=1-\varepsilon$, $P=0$ ...  in the weighted norms of Section 9.

## Change 2: 1. Statement (from line 59)

{+**The proposed inequality.** Let $A$ be the area and $q$ the charge of $S$, let $m$ be the ADM mass of the designated end, and let $J\ge0$ be the angular momentum of $S$ that is to be defined. The inequality of the problem is
$$m^2\ \ge\ \frac A{16\pi}+\frac{q^2}2+\frac{\pi(q^4+4J^2)}A\qquad\text{whenever}\qquad A\ge4\pi\sqrt{q^4+4J^2} .\tag{1.1}$$
The second relation is the *branch condition*. (1.1) is to hold for all asymptotically flat data that satisfy the dominant energy condition and in which $S$ is a connected outermost future marginally outer trapped surface that minimizes area among
its enclosures towards the designated end. The data of Theorem A are of this kind, with $q=0$.

+}**Corollary.** Let $J(S)$ be any quantity determined  ... that equals
$|J_{\mathrm{KN}}|$ on cross-sections of Kerr–Newman [-horizons.-]{+horizons, the bifurcation sphere included.+} For the data of Theorem A, $q=0$, $J(S)=3/5$,
$A\ge4\pi\sqrt{q^4+4J^2}$ holds strictly, and
$$\frac{A}{16\pi}+\frac{q^2}{2}+\frac{\pi(q^4+4J^2)}{A}=\frac9{10}+\frac1{10}=1>(1-\varepsilon)^2=m^2 .$$
So [-no-]{+(1.1) fails for every+} such [-$J$-]{+$J$,+} [-makes the proposed inequality true-]{+already+} for vacuum data, with or without continuity of $J$.{+ (If $J$ is only required to take the Kerr–Newman value on cross-sections that do not meet the bifurcation sphere, use Corollary 10.1.)+}

## Change 3: 2.2 The Kerr slice (from line 98)

Coordinates $(r,z,\phi)$ with $z=\cos\theta$. For mass $m$  ... D(1-z^2)}{\Sigma},\tag{2.4}$$
$$\partial_t=Nn+\beta\eta,\qquad \eta=\partial_\phi,\qquad N^2=\frac{\Sigma\Delta}{\mathsf D},\qquad \beta=-\frac{2mar}{\mathsf D}.\tag{2.5}$$
{+These are the data of the slice $t=0$ of the Kerr metric, which in Boyer–Lindquist coordinates is
$$\mathbf g=-N^2dt^2+A_1dr^2+A_2dz^2+X^2(d\phi+\beta\,dt)^2,\qquad \mathbf g_{tt}=-1+\frac{2mr}\Sigma,\quad \mathbf g_{t\phi}=-\frac{2mar(1-z^2)}\Sigma .$$
+}From $2NK_*=\mathcal L_{\partial_t-\beta\eta}g=-(d\beta\otimes\eta^\flat+\eta^\flat\otimes d\beta)$ on the slice,  ... $K_*$ are
$$K_{r\phi}=-\frac{X^2\partial_r\beta}{2N},\qquad K_{z\phi}=-\frac{X^2\partial_z\beta}{2N},\qquad\text{so } \mathrm{tr}\,K_*=0 .\tag{2.6}$$
[-Check-]{+The slice is vacuum, $\Phi(U_*)=0$: $\mathrm{Ric}(\mathbf g)=0$ holds as an identity of rational functions in $(m,a,r,z)$ (check 11), and a spacelike hypersurface of a vacuum spacetime has vacuum data. (Check+} 1 [-verifies-]{+confirms+} $\Phi(U_*)=0${+ for the formulas (2.4)–(2.6)+} at random points with 60 [-digits.-]{+digits.)+} All these fields are smooth on $\{r>r_+\}\times ...  1-form on $S^2$; and $K_*=-\frac{\mathsf D}{2N\Sigma}(d\beta\otimes\mathring\eta+\mathring\eta\otimes d\beta)$.

## Change 4: 2.4 The KIDs of an open piece of the Kerr slice (from line 158)

(ii) *$\xi^r=\xi^z=0$.* The two quadratic Weyl invariants  ... together with $\mathrm{Ric}=0$). A Killing field annihilates [-both.-]{+both, because its local flow consists of isometries that preserve the orientation.+} $W_1$ is a holomorphic
function of $\zeta=r+iaz$ ... $\xi=c_1\partial_t+c_2\partial_\phi$ locally.
$U$ minus the axis is [-connected,-]{+connected (the axis consists of curves, and $\dim U=3$),+} so the constants are global, and by continuity the formula holds on the axis. $\square$

## Change 5: 2.5 Notation used later (for reference) (from line 187)

Symbols with a local meaning: $\kappa_i,\hat\kappa_i$ are ring values [-(5.7),-]{+(Section 5.7),+} $\kappa_p$ is a chart (A.3), $\kappa(r)$ is ...  from the source is the weight $\varphi$.{+ $s$ is the parameter of the weight in Section 4 (there $s=1$), the sign of a wave in Section 5, the coordinate with $r=r_++s^2$ in Sections 2.2, 7 and 10, and a Sobolev exponent in A.5 and A.6. $n$ is the future unit normal, the wave number in Section 5, and the dimension in
quotations from the source. $b$ is the pair $(K,g)$; in Section 5, $b$, $b_i$ are profiles of waves. $h$ is a variation of $g$; in Appendix B, $h=\mathcal L_\xi\mathbf g$. $c$ is the number (5.19); $c_1$, $c_2$, $c_a$ are constants.+}

## Change 6: 4.1 The theorem that is used, quoted (from line 258)

*The Hölder [-exponent-]{+statements.*+} [-$t$.*-]{+CD Theorem 5.9 belongs to $\psi=e^{-s/x}$.+} CD Proposition 5.10 is printed for every $t>0$, [-without-]{+with+} [-a-]{+the+} [-relation-]{+Hölder weight $e^{t/x}$ and the Sobolev weight $x^{-n}e^{t/x}$, and does not say how $t$ is related to $s$. The text before it (p. 26) says that $e^{s/x}$ can be replaced
by $x^{2a}e^{s/x}$ in CD Theorem 5.9 for any $a\in\mathbb R$ ("we leave the details+} to the [-$s$ of CD Theorem 5.9,-]{+reader"),+} and [-CD-]{+that+} [-Corollary-]{+this+} [-5.11-]{+is+} [-writes-]{+needed+} [-$s$-]{+to+} [-in-]{+pass+} [-its-]{+to+} Hölder spaces. [-The-]{+So I read CD Proposition 5.10 as a statement about $\psi=x^ne^{-t/x}$. For this weight the indicated+} argument [-that the source indicates does not cover $t=s$. It is-]{+closes:+} the scaled interior estimate (CD 5.13), p. 26, which is
(CD B.4), p. 61, [-inserted-]{+is applied+} in CD Proposition 3.16 (p. 17) {+to potentials $(Y,N)\in L^2_\psi$ +}with the Hölder weight [-$\psi^2e^{t/x}$-]{+$\psi^2e^{t/x}$; it needs $\psi^2e^{t/x}x^{-n}\le C\psi$, and here the two sides are equal+} for [-the-]{+$C=1$.+} [-potentials-]{+For+} [-$(Y,N)$. These are only known to lie in $L^2_\psi$, so-]{+$\psi=e^{-s/x}$+} the [-estimate-]{+same+} [-needs-]{+condition+} [-$\psi^2e^{t/x}x^{-3}\le-]{+says+} [-C\psi$,-]{+$t<s$,+} [-that-]{+and+} [-is $x^{-3}e^{(t-s)/x}\le C$, hence $t<s$. The-]{+the+} inclusion (CD 3.25), p. 17, needs
$\int_0x^8e^{(2s-4t)/x}dx<\infty$, [-hence-]{+that is+} $t\ge s/2$. I [-therefore-]{+keep+} [-take-]{+$\psi=e^{-1/x}$, for which+} $t=\frac12$ [-(with-]{+is+} [-$s=1$)-]{+admissible+} [-and-]{+(row H17). The proof in Section 4.4 does not depend on this, because it does not+} use [-CD Proposition 5.10 only in -]the [-following-]{+Hölder+} [-form:-]{+statements:+} [-for every $k$,
$$(\delta K,\delta g)\in x^2C^{k+2,\alpha}_{x^2,e^{1/(2x)}}(g)\times x^4C^{k+2,\alpha}_{x^2,e^{1/(2x)}}(g).$$
This contains the last sentence-]{+smoothness+} of[- CD Corollary 5.11, which is all that is needed:-] the correction[- is smooth-] on $\overline\Omega$ and [-can-]{+its+} [-be extended-]{+extension+} by [-zero.-]{+zero are proved in+} Section [-A.5 proves this again without the source.-]{+A.5.+}

## Change 7: 4.2 Hypothesis table (from line 268)

| # | Hypothesis | Where in  ... 5.10 | $s=1$, $n=3$, $k_0=2$ | $k=2$ [-for-]{+is+} [-existence;-]{+used;+} every $k\ge2$ [-for-]{+is+} [-smoothness-]{+admissible+} |
| H3 | $(K_0,g_0)$ solves the ... | the Kerr slice | $\Psi(b_*)=0$ (Section [-2.2,-]{+2.2; exact, by+} check [-1);-]{+11);+} no cosmological constant in (CD 2.1) | ... $t=\frac12$ | the same: compact support, so [-every-]{+this+} [-$t$ is allowed here;-]{+holds+} for {+every $t>0$; on +}the [-choice-]{+weight+} [-$t=\frac12$-]{+$\psi$ that belongs to $t$+} see 4.1 |
| H12 | $(\delta ... source; smooth base data | the same. [-Conclusion-]{+The+} [-used:-]{+conclusion, that+} the correction extends smoothly by $0$ across [-$\partial\Omega$;-]{+$\partial\Omega$,+} [-obtained-]{+is+} [-with-]{+not+} [-$t=\frac12$,-]{+taken+} [-see-]{+from+} [-4.1-]{+here; it is proved in Section A.5+} |
| H13 | the kernel $\mathcal ...  (CD B.4), because $x^{-3}e^{-1/(2x)}$ is bounded |

## Change 8: 4.3 What the quoted theorem gives, and what it leaves open (from line 305)

* (O1) continuity of $w$ in $b$  ... of CD Theorem 8.1, p. 37; Section {+8.6, p. 50; Section +}8.9, [-p.-]{+pp. 55 and+} 57)
  check the limit of these maps ... the reader" (p. 26). This concerns the [-admissible-]{+weight+} [-exponents $t$-]{+$\psi$+} (Section 4.1), and whether $\epsilon$ depends on ...  its end on why it works here.)

## Change 9: 4.4 The solver with parameters (from line 324)

*First proof: from the quoted theorem.* Take $k=2$. Existence{+ of a small solution+} and (4.1) (with $\hat g=g_b$, the metric of $b$) are CD Theorem [-5.9.-]{+5.9,+} [-Smoothness and the infinite-order vanishing are
CD Proposition 5.10 with $t=\frac12$ for every $k$, as explained in Section 4.1. The-]{+whose+} hypotheses were[- -]{+
+}checked in Section 4.2. [-For-]{+That theorem gives no bound for $(Y,N)$, and it does not say whether+} the [-rest-]{+solution+} [-write-]{+is unique or continuous in $b$. So I go through its proof once more, with $b$ as a parameter. Write+}
$$F_b(y)=\psi^{-2}\big\{\Psi(b+\psi^2\Phi_\varphi^2P_b^*y)-\Psi(b)\big\},\qquad f_b=\pi_bF_b,\qquad \pi_b=\pi_{\mathcal K_0^{\perp_{g_b}}},$$
for $y$ in ... with values in $\mathcal Z_b=\mathcal K_0^{\perp_{g_b}}\cap(H^3_{x^2,\psi}\times H^2_{x^2,\psi})$. [-The-]{+If+} [-solution-]{+$f_b(y)=-\pi_b\psi^{-2}\Psi(b)$,+} [-is-]{+then+}
[-$w=\psi^2\Phi_\varphi^2P^*_by(b)$-]{+$w=\psi^2\Phi_\varphi^2P^*_by$+} [-with-]{+satisfies+} [-$f_b(y(b))=-\pi_b\psi^{-2}\Psi(b)$.-]{+(4.1).+} Two facts are used.

## Change 10: 4.4 The solver with parameters (from line 333)

[-So-]{+Put $R_1=\min\{R,1/(2C_1C_2)\}$. *Solution+} with [-$R_1=\min\{R,1/(2C_1C_2)\}$,-]{+a bound.* Note $f_b(0)=0$. By the two facts, for small $\delta$ the map $y\mapsto y-Df_b(0)^{-1}\big[f_b(y)+\pi_b\psi^{-2}\Psi(b)\big]$ is a contraction, with constant $\frac12$, of the ball $\{\|y\|\le R_1\}$ of $\mathcal Y_b$ into itself. Its fixed point $y(b)$ solves the equation, and
$$\|y(b)\|\le2C_1\|\pi_b\psi^{-2}\Psi(b)\|\le C\|\Psi(b)\|_{C^3(\mathcal C)},\qquad C\text{ independent of }b .$$
(At this point the source uses CD Proposition G.1, pp. 77–78, with $(\delta K,\delta g)$ as the unknown, p. 14; this gives the corresponding bound for $(\delta K,\delta g)$, but not for $(Y,N)$.) The same two facts give+}
$$\|f_b(y)-f_b(y')\|\ge\tfrac1{2C_1}\|y-y'\|\qquad\text{for }y,y'\in\mathcal Y_b,\ \|y\|,\|y'\|\le R_1.\tag{4.2}$$
[-The solution of CD Theorem 5.9 comes from CD Proposition G.1 (pp. 77–78), which also gives $\|y(b)\|\le C\|\pi_b\psi^{-2}\Psi(b)\|\le C\|\Psi(b)\|_{C^3(\mathcal C)}$ with $C$ independent of $b$. -]So [-for small $\delta$ it lies in the ball of (4.2), and it-]{+$y(b)$+} is the only solution [-there.-]{+in this ball. Put $w(b)=\psi^2\Phi_\varphi^2P^*_by(b)$.+} Item 2 follows from the embedding [-(A.12).-]{+(A.12), which holds with $\Phi_\varphi P_b^*$ in place of $T_0$ as well.+} *Continuity.* Let $b_j\to b$ in $C^6$,
$y_j=y(b_j)$, ... and $w(b_j)\to w(b)$ in $C^2$ by (A.12). [-Item-]{+*Smoothness+} [-4-]{+and+} [-is-]{+item+} [-(A.14).-]{+4.*+} The proof in Section A.5 applies {+to $y(b)$, which is small in $H^5_{x^2,\psi}\times H^6_{x^2,\psi}$, +}with $\Phi_\varphi P_b^*$ in place of [-$T_0$;-]{+$T_0$+} [-its-]{+and $g_b$ in place of $g_*$ in the definition of $\mathsf k$. It shows that $w(b)$ is smooth on $\overline\Omega$ and vanishes to infinite order on $\partial\Omega$, and it gives (A.14). The+} coefficients{+ of $\Phi_\varphi P_b^*$+} contain $\mathrm{Ric}(g)$ and $\nabla K$, which the ... nothing from the source except
the idea. {+The first proof is not independent of it, because it uses Lemma A.4, (A.12) and Section A.5. +}$\square$

## Change 11: 6.3 Solving for the amplitudes (from line 556)

*Conclusion.* $\mathcal P(\Phi(U_{\varepsilon,\xi(\varepsilon)}))=0$, so $\Phi(U_{\varepsilon,\xi(\varepsilon)})=0$ on $\Omega$  ... and $m_\varepsilon a_\varepsilon=3/5$. It has $E=1-\varepsilon$ and [-$P=0$.-]{+$P=0$, by (6.1) and because $K=O(r^{-3})$ in an orthonormal frame, by (2.6).+} The manifold is complete, because it is compact apart from two exact Kerr ends.

## Change 12: 8. Data without continuous symmetry (from line 614)

Let $\mathsf U$ be the data of  ... on the graph. The new data are [-smooth,-]{+smooth and complete, and they are vacuum, because the graph lies in a+} vacuum [-and complete.-]{+spacetime.+} They are unchanged for
$r\le r_b+1$ and ...  and Section 7 applies word for word.

## Change 13: 9. The Corollary and exterior conditions (from line 628)

*Corollary.* The fields on $S$, with all  ... and $\frac A{4\pi}-2J=\frac{18}5-\frac65=\frac{12}5>0$, so the branch condition [-is-]{+in+} [-strict.-]{+(1.1) holds strictly.+} By Theorem A, $m=1-\varepsilon$. $\square$ (Check 6.)

## Change 14: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 642)

**Corollary 10.1.** There is $\eta_0>0$ such that  ... $0<\varepsilon<\varepsilon_0$ ($\varepsilon_0$ from Theorem A) there are {+smooth, +}complete vacuum data [-as-]{+on+} [-in-]{+$M_K$ and a sphere $S_\eta\subset\{r_+<r<r_a\}$ with the following properties. Items 2, 4 and 5 of+} Theorem [-A,-]{+A+} [-with-]{+hold.+} [-item 1 replaced by: on-]{+On+} $M_-\cup [-S_\eta\cup\{r\le-]{+S\cup\{r\le+} r_a\}$ the data are those of a ... the future event horizon of the designated [-side.-]{+side that does not meet the bifurcation sphere.+} $S_\eta$ has area $72\pi/5$, $\theta_+=0$ and [-$\theta_-<0$,-]{+$\theta_-<0$. It is outermost, and+} it [-is-]{+has strictly less area than every other enclosure towards+} the [-outermost-]{+designated+} [-MOTS-]{+end; here $M_-$, $S$, $M_+$ in the
definitions of Section 1 are replaced by $M_-^\eta$, $S_\eta$, $M_+^\eta$, where $M_\pm^\eta$ are the two components of $M_K\setminus S_\eta$+} and [-strictly-]{+$M_+^\eta$+} [-minimizes area among enclosures towards-]{+contains+} the designated end. The Corollary of Section 1 holds with $S_\eta$ in place of $S$.

## Change 15: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 648)

*The hypersurfaces.* Let $v=\sqrt{\Sigma(r_+,z)}>0$ on $S$, and let $f$ be a smooth {+axisymmetric +}function on $\Sigma_0$, supported in $|s|<s_c$, [-with $f=v$-]{+that+} near [-$S$.-]{+$S$ is equal to $v$ and independent of $s$.+} Move $\Sigma_0$ along a timelike vector field ... time $\eta f$. For small $\eta$ this [-gives-]{+is an embedding of $M_K=\Sigma_0$ onto+} a smooth spacelike hypersurface $\Sigma_\eta$, [-equal-]{+and+} [-to-]{+it+} [-$\Sigma_0$-]{+is the identity+} for
$|s|\ge s_c$.{+ I identify $\Sigma_\eta$ with $M_K$ by this embedding; $r$ and $s$ remain functions on $M_K$.+} The future horizon $\mathcal H^+$ of the ... initial velocity $v(n+\nu)$ in $\eta$; since $v>0$, {+for small $\eta>0$ +}it{+ lies in $\{r_+<r<r_a\}$ and+} does not meet [-$S$-]{+the+} [-for-]{+bifurcation+} [-small $\eta>0$.-]{+sphere.+} $\mathcal H^+$ is a Killing horizon: its ... along $\nu$ and the effect $\mathcal B [-v$-]{+f$+} of moving the hypersurface with speed [-$v$-]{+$f$+} along [-$n$.-]{+$n$, with $\mathcal B$ linear.+} *First effect:* the spheres $S_{r_++s^2}$ have at ... *Second effect:* the isometry $(t,\phi)\mapsto(-t,-\phi)$ of Kerr {+extends smoothly across $S$. It +}maps $\Sigma_0$ and $S$ to themselves and reverses $n$. So $\mathcal [-B(v\circ\iota)=-(\mathcal-]{+B(f\circ\iota)=-(\mathcal+} [-Bv)\circ\iota$-]{+Bf)\circ\iota$+} with [-$\iota:\phi\mapsto-\phi$-]{+$\iota:\phi\mapsto-\phi$.+} [-on $S$. $v$-]{+$f$+} is axisymmetric, hence so is $\mathcal [-Bv$,-]{+Bf$,+} and $\mathcal [-Bv=-\mathcal-]{+Bf=-\mathcal+} [-Bv=0$.-]{+Bf=0$.+} So $H(S_\eta)=\eta\,\mathsf h+O(\eta^2)>0$ for small $\eta>0$, and
$\theta_-(S_\eta)=\theta_+(S_\eta)-2H(S_\eta)=-2H(S_\eta)<0$.

## Change 16: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 661)

*Conclusion.* The data of Theorem A are [-the-]{+those+} [-Kerr slice-]{+of+} $\Sigma_0$ [-for-]{+on+} [-$r\le-]{+$M_-\cup+} [-r_a$;-]{+S\cup\{r\le r_a\}$;+} replace [-this-]{+them+} [-part-]{+there+} by the data of [-$\Sigma_\eta$ on $M_-\cup\{r\le r_a\}$.-]{+$\Sigma_\eta$.+} The leaves $S_{\eta,s}$ and the spheres $S_r$, $r\ge r_++s_c^2$, foliate [-the-]{+$S_\eta\cup+} [-exterior of $S_\eta$-]{+M_+^\eta$+} with $H>0$ and, outside $S_\eta$, $\theta_+>0$. {+Let $\hat s$ be the function on $S_\eta\cup M_+^\eta$ that is equal to $s$ on $S_{\eta,s}$ and to $\sqrt{r-r_+}$ on $S_r$, $r\ge r_++s_c^2$. It is smooth, and $d\hat s\ne0$.
+}The proofs in Sections 7.2 and 7.3 [-use-]{+hold+} [-only-]{+with+} [-this-]{+$M_\pm^\eta$,+} [-(in-]{+$S_\eta$, $\hat s$ in place of $M_\pm$, $S$, $r$: in 7.2 take the supremum of $\hat s$ over $E\cap M_+^\eta$; in+} 7.3 take [-$\nu$-]{+$\nu=\nabla\hat+} [-to-]{+s/|\nabla\hat+} [-be the unit normal of
the leaves,-]{+s|$,+} extended a little across [-$S_\eta$).-]{+$S_\eta$; for large $r$ nothing changes.+} $\varepsilon_0$ is not affected, since the change ...  of the Kerr horizon, so $J(S_\eta)=3/5$. $\square$

## Change 17: A.5 Smoothness up to and across the boundary (from line 804)

*Remark (a caveat in the source).* Chruściel  ... have enough regularity for the bootstrap" (pp. [-14–15)-]{+14–15;+} [-and-]{+the point there is that the solutions are less regular than the starting data). On p. 18, on the case "when all the objects at hand are smooth",
they repeat+} that it "does not appear to work for solutions in[-
-]{+ +}Sobolev [-spaces" (p. 18),-]{+spaces",+} and they pass to weighted Hölder spaces. [-The reason they-]{+They+} give [-is-]{+no+} [-the-]{+further+} [-limited regularity of the coefficients; in-]{+reason;+} their [-setting-]{+statements+} [-the-]{+are+} [-base-]{+for+} [-data-]{+general+} [-have finite differentiability,-]{+$n$+} and [-$n$,-]{+$k$.+} [-$k$-]{+The+} [-are-]{+argument+} [-general.-]{+above+} [-Here-]{+does not meet this difficulty.+} $b$ is smooth, so the only coefficients ...  C^{4,\alpha}$ on (CD Proposition 3.17, p. 18).

## Change 18: A.6 Textbook facts used in this appendix (from line 811)

Rellich's theorem; the Riesz representation theorem; the interpolation $\|\nabla N\|_{L^2}\le\epsilon\|\nabla\nabla N\|_{L^2}+C_\epsilon\|N\|_{L^2}$; {+density of smooth compactly supported functions (cut-off and mollification); the spaces $H^{-1}$, $H^{-2}$ as duals of $H^1_0$, $H^2_0$, and multiplication by $C^i$ functions on $H^{-i}$; +}the characterization of $H^1$ by difference quotients;{+ difference quotients map $H^s$ to $H^{s-1}$ for every integer $s$, with a bound independent of the step $h$, they satisfy a Leibniz rule, and their commutators (and those of derivatives) with multiplication by a smooth function are of one order less, uniformly in $h$; a covering of Vitali type with bounded overlap (the argument is indicated in A.3); smoothness of a map between $\ell^2$-sums that follows from uniform bounds on the summands (Lemma A.4); a function on $\Omega$ all of whose derivatives are $O(x^N)$ for every $N$ extends by zero to a smooth function;+} Sobolev embedding in dimension 3, and its ...  functions act on it; the contraction principle.

## Change 19: 11. Verification (from line 842)

| Check | Script | What it  ... $<10^{-45}$ |
| 11 | `check_weyl.py` | {+the +}Kerr{+ metric of Section 2.2+} in the coordinates $(t,r,z,\phi)$:{+ its two forms agree;+} $\mathrm{Ric}=0$; the two quadratic curvature invariants are ... on the finest mesh. The third stays [-at-]{+near+} [-$5.8\cdot10^{-8}$.-]{+$5.9\cdot10^{-8}$ ($5.95\cdot10^{-8}$ and $5.85\cdot10^{-8}$).+} For azimuthal numbers $1,2,3$ the smallest ones
are $4.1\cdot10^{-9}$, $5.5\cdot10^{-7}$, $2.5\cdot10^{-6}$.{+ A second AI reviewer recomputed the case $x_{\min}=0.06$ with an independent code: two values below $2\cdot10^{-13}$, then $5.846\cdot10^{-8}$; $4.059\cdot10^{-9}$ and $5.488\cdot10^{-7}$ for azimuthal numbers $1$ and $2$ (`reviews/round2_D_solver.md`).+} This agrees with $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$. Galerkin values ...  not prove it. Code and
outputs: `verify/evidence_eigenvalues/`.{+

*Formula (1) in the two tubes of Section 5.7 (illustration, not part of the proof).* Check 5 uses thicker tubes and moderate $n$. An AI reviewer wrote an independent floating-point code for the exact wave $V_n$ of (5.12); I ran it again at the circles $r_1$, $r_2$ with half-width $10^{-3}$. The charges $q(V_n)$ converge to (1): the largest relative deviation
is $2.7\cdot10^{-4}$ for tube 1 at $n=64000$ and $5.8\cdot10^{-5}$ for tube 2 at $n=6.4\cdot10^6$. The quotients (first entry)/(modulus of the second entry) are $-0.1468$ and $0.0471$, as in the table of Section 5.7. For the single value $n=1.6\cdot10^6$ in both tubes, the normalized charges (5.18) are $(-0.14680,1)$ and $(0.04714,-1)$, so $\hat\kappa_1+\hat\kappa_2\approx-0.0997$ and $c\approx10.03$. Code and outputs: `verify/evidence_waves/`.

*The projected solver in a model (illustration, not part of the proof).* An AI reviewer ran the solver of Appendix A from beginning to end, with an independent code, in a spherically symmetric model: data near the Painlevé–Gullstrand slice of Schwarzschild on the shell $3<r<6$, where $K\ne0$ and there is one KID. I ran it again. For base data that interpolate between the
masses $1$ and $1-\varepsilon$, $\varepsilon=10^{-3}$, the successive corrections of the iteration in A.4 have norms $3\cdot10^{-2}$, $5\cdot10^{-6}$, $10^{-9}$, $2\cdot10^{-13}$; (4.1) holds pointwise up to an error that falls when the mesh is refined; and the remaining charge is $-4\varepsilon(1+8\cdot10^{-5})$, the analogue of Lemma 6.1. Code and outputs: `verify/evidence_solver/`.+}

## Change 20: What the proof rests on (from line 869)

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

## Change 21: 12. Relation to the earlier package and to the literature (from line 891)

*To the earlier package [-(issue-]{+of this project (submitted as Physics Commons issue+} #8757).* The theorem is the same. New ... Theorem 2, whose proof is written out [-only -]near Minkowski [-data;-]{+data, with a remark on the changes for the general case;+} (ii) uniqueness and continuity in the base ...  future cuts. Corvino–Schoen is no longer used.
