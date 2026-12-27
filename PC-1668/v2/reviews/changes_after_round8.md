# Changes against `solution_as_reviewed_round8.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text.

## Change 1: 1. Statement (from line 66)

**Corollary.** Let $J(S)$ be any quantity determined by the fields induced on $S$ [-(or-]{+(the metric of $S$, the values of $g$ and $K$ along $S$, the electromagnetic field on $S$), or+} by any jet of the data at [-$S$)-]{+$S$,+} that equals
[-$|J_{\mathrm{KN}}|$-]{+$|J_{\mathrm{KN}}|=m_0|a_0|$+} on cross-sections of {+the horizon of the +}Kerr–Newman [-horizons,-]{+solution with mass $m_0$ and rotation parameter $a_0$,+} the bifurcation sphere included. For the data ...  meet the bifurcation sphere, use Corollary 10.1.)

## Change 2: 2.5 Notation used later (for reference) (from line 190)

Symbols with a local meaning:{+ $E$ is the energy of an end (Sections 1 and 6.3) and a region in $M_K$ (Sections 1, 7 and 10). $J$ is the angular momentum that is to be defined; in Sections 2.1 and 4 and in Appendix A it is the momentum constraint. $f$ has its own meaning in each section where it occurs.+} $\kappa_i,\hat\kappa_i$ are ring values (Section 5.7), $\kappa_p$ ...  constants; $c_q$ are coefficient functions in A.5.

## Change 3: 7. The horizon: outermost and strictly area-minimizing (from line 594)

**7.1 The spheres $S_r$.** For a Kerr  ... so
$$H(S_r)=\sqrt{\frac\Delta\Sigma}\,\frac{\partial_r\mathsf D}{2\mathsf D}>0,\qquad\partial_r\mathsf D=4r(r^2+a^2)-a^2(1-z^2)(2r-2m)\ge4r^3+2a^2r>0,\tag{7.1}$$
$$\mathrm{tr}_{S_r}\,K=A_2^{-1}K_{zz}+X^{-2}K_{\phi\phi}=0 .\tag{7.2}$$
{+(In (7.1), $\partial_r\mathsf D-(4r^3+2a^2r)=2a^2rz^2+2a^2m(1-z^2)\ge0$.)
+}On $\{r_+<r\le r_a\}$ the data are Kerr with $m=1$, and on $\{r\ge r_b\}$ Kerr with [-$m=1-\varepsilon$;-]{+$m=1-\varepsilon$ (for the modified data see Section 8);+} there $H(S_r)>0$ and $\theta_+(S_r)=H(S_r)>0$. On $\overline\Omega$ the ...  geodesic with $\mathrm{tr}_S\,K=0$ and $\theta_\pm(S)=0$ (Section 2.2).

## Change 4: 7. The horizon: outermost and strictly area-minimizing (from line 612)

*Proof.*{+ If $\mathrm{Per}(E)=\infty$, there is nothing to prove.+} The unit field $\nu=\nabla r/|\nabla r|$ is ...  is smooth across $S$. On $M_+$, $\mathrm{div}\,\nu=H(S_r)>0$.

## Change 5: 7. The horizon: outermost and strictly area-minimizing (from line 620)

*Unbounded enclosures.* Let $E_\varrho=E\cap(M_-\cup S\cup\{r<\varrho\})$. For almost  ... M_-|<\infty$, so $\mathcal H^2(E\cap S_{\varrho_j})\to0$ for some [-$\varrho_j\to\infty$.-]{+$\varrho_j\to\infty$ outside the exceptional null set.+} Apply the first case to $E_{\varrho_j}$ and let [-$j\to\infty$.-]{+$j\to\infty$; since $H>0$, the integrals over $E_{\varrho_j}\setminus M_-$ increase to the integral over $E\setminus M_-$.+} $\square$

## Change 6: 8. Data without continuous symmetry (from line 626)

Let $\mathsf U$ be the data of  ... hold as stated in item 4. They {+differ from the old ones only on the compact set $r_b+1\le r\le r_b+2$, and they depend smoothly on $(\eta,\varepsilon)$, also at $\varepsilon=0$. So they +}are [-$O(\eta)$-close-]{+$O_k(\eta)$-close+} to the old ones in [-$C^2$,-]{+every+} [-so-]{+$C^k$,+} [-for-]{+uniformly in $\varepsilon\in(0,\varepsilon_0)$. For+} small $\eta$ (7.3) persists, and [-Section-]{+7.2+} [-7-]{+and+} [-applies-]{+7.3 apply+} word for word. Take such an $\eta=\eta(\varepsilon)>0$ ...  $\varepsilon\to0$; then item 5 holds as well.

## Change 7: 8. Data without continuous symmetry (from line 633)

*Proof.* $(0,X)$ is a [-KID.-]{+KID, since $\mathcal D=-\mathcal L_Xg$ in (2.7) and $\mathcal A=\mathcal L_XP$ in (2.8) for $N=0$, $Y=X$.+} By Lemma 2.2, applied to the connected ...  the connected manifold $M_K$, hence everywhere. $\square$

## Change 8: 9. The Corollary and exterior conditions (from line 645)

*Scope.* The Corollary excludes every $J$ that  ... induced on $S$ (Physics Commons issue #6270, [-as-]{+<https://github.com/OpenRSI-Foundation/physics-commons/issues/6270>;+} [-described-]{+not opened+} in{+ this run). According to the statement of+} the problem [-file).-]{+that+} [-That-]{+I+} [-version-]{+worked+} [-also-]{+from, the issue+} asks [-that-]{+"that+} [-$J$-]{+J+} [-depend-]{+be+} [-continuously-]{+a quasi-local angular momentum of S, computed only from the fields induced+} on {+S (its metric, the extrinsic curvature of the data along S, and the electromagnetic field on S), not from m or other exterior information, continuous in +}these [-fields;-]{+fields, and equal to+} the{+ Kerr-Newman |J| on every Kerr-Newman horizon cross-section". The+} Corollary does not use [-this.-]{+the continuity.+} The Corollary does not exclude a $J$ ... k}r^{1+j}|\partial^j(g-g_*)|+\sum_{j\le k-1}r^{2+j}|\partial^j(K-K_*)|\Big)$$
is finite, and for which [-$\frac1{8\pi}\oint_rP^i{}_jY^j\,dS_i$,-]{+$\frac1{8\pi}\oint_rP^r{}_\phi\,dz\,d\phi$+} [-$Y=\partial_\phi$,-]{+(Section 2.3)+} has a limit as $r\to\infty$ that equals ...  only. No sufficient exterior condition is claimed.

## Change 9: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 662)

*The hypersurfaces.* Let $v=\sqrt{\Sigma(r_+,z)}>0$ on $S$, and  ... future horizon $\mathcal H^+$ of the designated [-side-]{+side, continued smoothly through $S$,+} is a [-smooth -]null hypersurface[- through $S$-] with tangent direction $n+\nu$ at $S$. So ... $v>0$, for small $\eta>0$ it lies in [-$\{r_+<r<r_a\}$-]{+the future half of $\mathcal H^+$+} and{+ in $\{r_+<r<r_a\}$, and it+} does not meet the bifurcation sphere. $\mathcal ... Kerr extends smoothly across $S$. It maps [-$\Sigma_0$-]{+$\Sigma_0$, $S$+} and [-$S$-]{+$M_+$+} to [-themselves-]{+themselves, so it preserves $\nu$,+} and{+ it+} reverses $n$. So $\mathcal B(f\circ\iota)=-(\mathcal Bf)\circ\iota$ with ... is $\mathcal Bf$, and $\mathcal Bf=-\mathcal Bf=0$. {+(Directly: $\mathcal Bf=-2K(\nu,\nabla_Sf)$, because $S$ is totally geodesic and $\mathrm{tr}_{S_r}\,K=0$ for all $r$; this is $0$ for axisymmetric $f$.) +}So $H(S_\eta)=\eta\,\mathsf h+O(\eta^2)>0$ for small $\eta>0$, and
$\theta_-(S_\eta)=\theta_+(S_\eta)-2H(S_\eta)=-2H(S_\eta)<0$.

## Change 10: 11. Verification (from line 884)

* *Solver.* For $\varepsilon=10^{-4}$ the successive corrections  ... the base data, $3.6\cdot10^{-8}$ after the solver [-(this-]{+(for $1.95<r<21.8$; this+} is the right side of (4.1)), and ... of mine and one of another AI [-reviewer,-]{+reviewer (Section 4 of the report `reviews/round5_H_evidence.md` in the package that contains this document),+} confirm the first and the third of ...  gives the same $\|T_0y\|^2$ as my code.
