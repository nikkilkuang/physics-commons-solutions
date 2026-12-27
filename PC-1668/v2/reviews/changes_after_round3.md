# Changes against `solution_as_reviewed_round3.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text.

## Change 1: Theorem A, self-contained: a Kerr horizon collar with a lighter Kerr end of the same angular momentum (from line 5)

**Status: [-revised-]{+Theorem+} [-after-]{+A is proved here unconditionally. The gluing step, which the earlier package took as+} a [-first-]{+"standard+} [-round-]{+extension"+} of [-review-]{+a published theorem, is now proved. The proof rests on the textbook facts and the two exact computer calculations listed in Section 11. Reviewed in three rounds+} by AI reviewers with fresh [-context;-]{+context+} [-the second round is pending.-]{+(`reviews/`).+} No human has checked it.**

How to ... strictly future cut) is an optional short [-corollary-]{+corollary;+} [-and-]{+Theorem+} [-is-]{+A
does+} not[-
used-] [-elsewhere.-]{+use it.+} "Check $n$" refers to the scripts in ... charges | 2.1–2.3 | derived here; checks [-1–3-]{+1–3, 11+} |
| Killing initial data (KIDs) of ...  | 9 | arithmetic; check 6 |

## Change 2: 1. Statement (from line 31)

**Kerr reference.** $M=1$, $a=3/5$, $r_\pm=1\pm4/5$, so $r_+=9/5$,  ... over $(r_+,\infty)$, and the other side $M_-$. {+Sets that are
described by $r$ alone, such as $\{r\le r_a\}$ or $\{r>R\}$, are subsets of $M_+$ throughout. +}The area of
$S$ is $A=4\pi(r_+^2+a^2)=72\pi/5$. The angular momentum is $|J|=Ma=3/5$.

## Change 3: 2.5 Notation used later (for reference) (from line 188)

Symbols with a local meaning: $\kappa_i,\hat\kappa_i$ are  ... of $g$; in Appendix B, $h=\mathcal L_\xi\mathbf [-g$.-]{+g$; as an index of $D_h$ and $V_h$ in Appendix A it is the step of a difference quotient. $\eta$ is the field $\partial_\phi$ in Sections 2–6 and a small parameter in Sections 8–10 and Appendix B. $t$ is the time coordinate in Sections 1, 2, 8, 10 and Appendix B, a parameter of the weights in Section 4, and a Sobolev exponent in A.5 and A.6.+} $c$ is the number (5.19); $c_1$, $c_2$, $c_a$ are [-constants.-]{+constants; $c_q$ are coefficient functions in A.5.+}

## Change 4: 4.1 The theorem that is used, quoted (from line 225)

Source: P. T. Chruściel, E. Delay, *On  ...  with $\phi^i|\nabla^{(i)}u|\in L^\infty$, $i\le k$ (p. 58).{+ The weighted Hölder space $C^{k,\alpha}_{\phi,\upsilon}$, with a second weight $\upsilon$, has the norm
$$\sup_x\sum_{i\le k}\Big(\upsilon\phi^i|\nabla^{(i)}u|(x)+\sup_{0<d(x,y)\le\phi(x)/2}\upsilon(x)\phi^{i+\alpha}(x)\frac{|\nabla^{(i)}u(x)-\nabla^{(i)}u(y)|}{d(x,y)^\alpha}\Big)$$
(p. 58), and $C^\infty_{\phi,\upsilon}$ consists of the $u$ that are in $C^{k,\alpha}_{\phi,\upsilon}$ for every $k$ (p. 27). These spaces occur only in the quotations below and in rows H5, H11, H12 and H17 of the table; the proof
does not use them.+}

## Change 5: 4.2 Hypothesis table (from line 272)

| # | Hypothesis | Where in  ... | $\phi=x^2$, $\psi=e^{-1/x}$, Hölder weight $\psi^2e^{t/x}=e^{-3/(2x)}$ | {+(CD B.1) is the inclusion $\kappa_p(B_1)\subset\Omega$ of Section A.3; the factor $\lambda$ there is allowed (footnote 15 on p. 60); +}$x^2\partial_x$ multiplies $e^{c/x}$ by the constant $-c$,  ...  (CD B.4), because $x^{-3}e^{-1/(2x)}$ is bounded |

## Change 6: 4.3 What the quoted theorem gives, and what it leaves open (from line 309)

* (O1) continuity of $w$ in $b$  ... (proof of CD Theorem 8.1, p. 37; {+CD +}Section 8.6, p. 50;{+ CD+} Section 8.9, pp. 55 and 57)
  check ... its end on why it works here.)

[-All-]{+(O1)+} [-three are-]{+is+} proved[- below: (O1)-] in Section [-4.4,-]{+4.4 and+} (O2) in Lemma A.4, [-(O3)-]{+both+} in {+the present setting. (O3) is not needed: +}Section [-A.5.-]{+A.5 proves without Hölder spaces that the correction is smooth on $\overline\Omega$ and extends by zero.+}

## Change 7: 4.4 The solver with parameters (from line 328)

*First proof: from the quoted theorem.* Take  ... H^6_{x^2,\psi})$, with values in $\mathcal Z_b=\mathcal K_0^{\perp_{g_b}}\cap(H^3_{x^2,\psi}\times [-H^2_{x^2,\psi})$.-]{+H^2_{x^2,\psi})$ (the source has the closures $\mathring H$ of the compactly supported elements; here they are the same spaces, by the density shown in Section A.1).+} If $f_b(y)=-\pi_b\psi^{-2}\Psi(b)$, then
$w=\psi^2\Phi_\varphi^2P^*_by$ satisfies (4.1). Two facts are used.

## Change 8: 6.2 Base data and expansion of the charges (from line 530)

{+*Order of the choices.* The half-width $\ell$, the profiles $b_1,b_2$ and the frequency $n$ were fixed in Section 5.7, in this order; they determine $V_1,V_2$, $\hat\kappa_1,\hat\kappa_2$ and $c$. The numbers $\delta$ and $C$ of Proposition 4.2 depend only on the Kerr reference, the
function $x$ and the set $\mathcal C$, which contains the tubes for every $\ell\le10^{-3}$. Only then is $\varepsilon$ taken small, depending on all of these. The $\varepsilon_0$ of Theorem A is the smallest of the finitely many bounds on $\varepsilon$ in Sections 3, 6 and 7. The number $\eta$ of Section 8 is chosen last and may depend on $\varepsilon$.+}

## Change 9: 6.4 A second proof of the final step, without degree and without continuity in the base data (from line 572)

From the solver this version uses only  ... data), Lemma A.4 (smoothness of the nonlinear [-map)-]{+map), (A.12) (size of the correction)+} and Section A.5 (smoothness up to the ...  H^6_{\varphi,\psi})$, and $\mathcal X=H^3_{\varphi,\psi}\times H^2_{\varphi,\psi}=\mathcal K_0\oplus\mathcal Z$.

## Change 10: 7. The horizon: outermost and strictly area-minimizing (from line 602)

*Proof.* Let $\bar r=\sup_{E\cap M_+}r$, so $r_+<\bar  ... $x_0$, $H_{\partial E}(x_0)\ge H_{S_{\bar r}}(x_0)$. Also $\mathrm{tr}_{\partial [-E}\,K=\mathrm{tr}\,_{S_{\bar-]{+E}\,K=\mathrm{tr}_{S_{\bar+} [-r}}K$-]{+r}}\,K$+} at $x_0$, because the tangent planes agree. So $\theta_+(\partial E)(x_0)\ge\theta_+(S_{\bar r})(x_0)>0$ by (7.3). $\square$

## Change 11: 8. Data without continuous symmetry (from line 621)

Let $\mathsf U$ be the data of  ...  and Section 7 applies word for word.{+ Take such an $\eta=\eta(\varepsilon)>0$ with $\eta(\varepsilon)\to0$ as $\varepsilon\to0$; then item 5 holds as well.+}

## Change 12: 9. The Corollary and exterior conditions (from line 640)

*Exterior conditions.* Let $k\ge2$, and use on  ... true for the data of item 4, [-if-]{+since+} [-$\eta=\eta(\varepsilon)$-]{+$\eta(\varepsilon)\to0$+} [-is-]{+(Section+} [-chosen to tend to $0$.-]{+8).+} So every condition on the exterior that ...  only. No sufficient exterior condition is claimed.

## Change 13: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 646)

In Theorem A both expansions of $S$  ... that do not meet the bifurcation sphere. [-Nothing-]{+Theorem+} [-else-]{+A+} [-depends-]{+does not depend+} on it.

**Corollary 10.1.** There is $\eta_0>0$ ... and a sphere $S_\eta\subset\{r_+<r<r_a\}$ with the following [-properties.-]{+properties (here $r$ is the function on $M_K$ of Section 1, a label of the points of $M_K$; it is not the Boyer–Lindquist radius along the hypersurface $\Sigma_\eta$ below).+} Items 2, 4 and 5 of Theorem ...  holds with $S_\eta$ in place of $S$.

## Change 14: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 665)

*A foliation.* Choose surfaces $S_{\eta,s}\subset\Sigma_\eta$, $0\le s\le  ... $S_{0,s}=S_{r_++s^2}$, and with $S_{\eta,s}=S_{r_++s^2}$ for $s$ near [-$s_c$-]{+$s_c$,+} [-(possible,-]{+where+} [-since-]{+$\Sigma_\eta=\Sigma_0$.+} [-$\Sigma_\eta=\Sigma_0$-]{+For+} [-there).-]{+example, let $s'$ be the coordinate $s$ as a function on $M_K$, write $S_\eta=\{s'=\sigma_\eta\}$ with a function $\sigma_\eta$ on $S^2$, and take $S_{\eta,s}=\{s'=s+(1-\chi_1(s))\,\sigma_\eta\}$ with a cut-off $\chi_1$ that is $0$ near $0$ and $1$ near $s_c$; for small $\eta$ this is increasing in $s$.+} Their mean curvature $H(\eta,s)$ and expansion $\theta_+(\eta,s)$ ...  s\le s_c$, and $\theta_+(\eta,s)>0$ for $0<s\le s_c$.

## Change 15: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 671)

(Check 9 recomputes $\mathsf h$ in two  ... is to first order a cut $\{r=r_+,\ {+\mathsf +}v=\mathrm{const}\}$ of the [-horizon.-]{+horizon ($\mathsf v$ is the advanced time).+} The values are $0.42$–$0.44$ at the latitudes tested.)

## Change 16: A.5 Smoothness up to and across the boundary (from line 795)

*Structure of $\mathcal N_p$.* By the form  ... a sum of terms
$$c_q\,\partial^i\dot u,\qquad q+i=1\ [-\text{in-]{+\text{ in+} the [-$J$-]{+row+} [-row},\qquad-]{+}J,\qquad+} q+i=2\ [-\text{in-]{+\text{ in+} the [-$\rho$-]{+row+} [-row},\qquad-]{+}\rho,\qquad+} [-q,i\ge0,\tag{A.15}$$-]{+q,i\ge0,\tag{A.13a}$$+}
where $c_q$ stands for smooth functions of ... in the norm of $C^{2-q}$. A term [-(A.15)-]{+(A.13a)+} with $q+i=\sigma$ and $c_q\in C^{2-q}$ is bounded ...  and $H^5\times H^6$. It is imposed once.

## Change 17: Appendix B. KIDs of vacuum data extend to Killing fields (from line 830)

*Proof.* *Reduction to acausal $U$.* [-(Not-]{+(Theorem+} [-needed-]{+A does not need this step. The slice $t_{\mathrm{BL}}=0$ and the graph $t=\eta f$ of Section 8 are level sets of $t_{\mathrm{BL}}$ and $t_{\mathrm{BL}}-\eta f$. These are time functions on $\{r>r_+\}$, the second+} for [-the-]{+small+} [-slice $t_{\mathrm{BL}}=0$,-]{+$\eta$,+} because [-$t_{\mathrm{BL}}$-]{+$\mathbf g^{-1}(dt-\eta\,df,dt-\eta\,df)=-N^{-2}+O(\eta)$, uniformly, since nothing depends on $t$ and $f$+} is{+ supported in a compact range of $r$. Level sets of+} a time function [-on-]{+are+} [-$\{r>r_+\}$.)-]{+acausal.)+} Take a locally finite cover of $U$ ...  and $h(n,e)=\mathbf g(\nabla_n\xi,e)+\mathbf g(\nabla_e\xi,n)$ for $e\in TU$.

## Change 18: 11. Verification (from line 863)

*Numerical evidence for Lemma A.2 (not part  ... $5.488\cdot10^{-7}$ for azimuthal numbers $1$ and $2$ [-(`reviews/round2_D_solver.md`).-]{+(`reviews/round2_D_solver.md` in the package that contains this document).+} This agrees with $\mathcal K_0=\mathrm{span}\{e_1,e_2\}$. Galerkin values ...  the circles $r_1$, $r_2$ with half-width $10^{-3}$.{+ (In this code the profile $b$ is only nine times differentiable, and because the tubes are thin the wave is resolved only for large $n$.)+} The charges $q(V_n)$ converge to (1): the ... $10^{-9}$, $2\cdot10^{-13}$; (4.1) holds pointwise up to [-an-]{+a+} [-error-]{+numerical+} [-that-]{+error,+} [-falls-]{+which+} [-when-]{+at+} the [-mesh-]{+printed points with $x>0.28$+} is [-refined;-]{+between $3\cdot10^{-3}$ and $0.16$ in the coarse run and between $10^{-5}$ and $5\cdot10^{-3}$ in the run with a finer mesh and a smaller $x_{\min}$ (near $x_{\min}$ it is not resolved);+} and the remaining charge is $-4\varepsilon(1+8\cdot10^{-5})$, the analogue of Lemma 6.1. Code and outputs: `verify/evidence_solver/`.

## Change 19: What the proof rests on (from line 876)

*Textbook facts*, used without proof, by section:
 ... an acausal hypersurface is such a neighbourhood; {+level sets of a time function are acausal; only for hypersurfaces that are not known to be acausal, which do not occur in Theorem A: every point of a spacelike hypersurface has a spacetime neighbourhood in which a piece of the hypersurface is acausal, and the normal exponential map is injective on a tube whose radius is a positive continuous function on the hypersurface; +}the identity $\nabla^\mu h_{\mu\nu}-\frac12\nabla_\nu\,\mathrm{tr}\,h=\Box\xi_\nu+R_{\nu\mu}\xi^\mu$
  for $h=\mathcal L_\xi\mathbf  ...  ambient metric that vanishes on the hypersurface.

## Change 20: 12. Relation to the earlier package and to the literature (from line 898)

*To the earlier package of this project  ... directly in this setting (Appendix A), including {+what is needed in place of +}the points that Chruściel and Delay leave  ...  future cuts. Corvino–Schoen is no longer used.

## Change 21: 12. Relation to the earlier package and to the literature (from line 908)

*Related work* (full texts{+ of the first four+} opened in the earlier run; in this run [-only-]{+the sources of the first two and+} the abstracts [-were-]{+of+} [-opened-]{+all+} [-again).-]{+five). A longer comparison is in the earlier package, Section I.9 of its `proof.md`.+}
* S. R. Green, S. Hollands, A. Ishibashi, R. M. Wald, arXiv:1512.02644, <https://arxiv.org/abs/1512.02644>. They construct {+perturbations with compactly supported +}initial data [-of-]{+and+} negative canonical energy where the {+horizon +}Killing field [-of the horizon -]is [-spacelike, by-]{+spacelike:+} a WKB [-approximation followed-]{+approximation,
  corrected+} by the[-
  -]{+ +}Corvino–Schoen technique. Their theorem is about asymptotically anti-de Sitter black holes. [-The-]{+In+} [-mechanism-]{+the introduction they add that "by the same construction, we could obtain another perturbation" with negative energy for the stationary Killing field $T^a$, "whenever $T^a$+} is {+spacelike".
  So a vacuum wave of negative energy in +}the [-one-]{+ergoregion, as the inner wave+} of Section [-5;-]{+5,+} [-there-]{+is anticipated there. Section 5 differs in two points:+} the [-second step-]{+correction+} is [-the-]{+an+} algebraic right inverse [-of-]{+(Lemma+} [-Lemma-]{+5.2),+} [-5.2.-]{+and both charges, energy and angular momentum, are computed.+}
* S. Hirsch, L.-H. Huang, arXiv:2510.10306, <https://arxiv.org/abs/2510.10306>. {+Theorem 7 and the paragraph after it: because of the ergoregion, data in a +}Kerr [-data-]{+spacetime with $J\ne0$ whose boundary lies on the event horizon+} do not minimize the ADM mass among [-extensions-]{+nearby+} [-with-]{+data that satisfy the dominant energy condition (matter is allowed) and have+} the same Bartnik boundary [-data if matter is allowed (dominant energy condition).-]{+data.+}
* S. Czimek, I. Rodnianski, arXiv:2210.09663, <https://arxiv.org/abs/2210.09663>. ...  to gluing in the asymptotically flat region.{+ For example, asymptotically flat data can be glued to
  Schwarzschild data of every sufficiently large mass (abstract). Theorem A goes in the other direction: the mass of the end is lowered, and this uses a wave in the ergoregion.+}
* D. Xu, arXiv:2512.06918v4, <https://arxiv.org/abs/2512.06918>. The inequality ...  can be chosen without any continuous symmetry.{+
* L.-H. Huang, R. Schoen, M.-T. Wang, arXiv:1008.4996, <https://arxiv.org/abs/1008.4996>. Asymptotically flat vacuum data can be perturbed to vacuum data with the same energy and linear momentum and any prescribed angular momentum
  and center of mass. So without symmetry the angular momentum of the end is not tied to the interior. Theorem A is a different statement: it keeps the angular momentum of the end equal to that of the horizon and lowers the mass.+}

## Change 22: 13. Limitations (from line 921)

* $\varepsilon_0$ is not quantified, and $m$  ... and checked by AI agents (reviews in [-`reviews/`).-]{+the folder `reviews/` of the package).+} No human has checked it.
