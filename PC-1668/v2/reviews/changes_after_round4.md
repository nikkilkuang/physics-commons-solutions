# Changes against `solution_as_reviewed_round4.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text.

## Change 1: Theorem A, self-contained: a Kerr horizon collar with a lighter Kerr end of the same angular momentum (from line 5)

**Status: Theorem A is proved here unconditionally.  ... calculations listed in Section 11. Reviewed in [-three-]{+four+} rounds by AI reviewers with fresh context ...  proof does not rest on floating-point
computation.{+ Remarks on how the document was produced and checked (the status line above, the evidence paragraphs of Section 11,
Sections 12 and 13) are not part of the proof.+}

## Change 2: 1. Statement (from line 32)

**Kerr reference.** $M=1$, $a=3/5$, $r_\pm=1\pm4/5$, so $r_+=9/5$,  ... $\{r\le r_a\}$ or $\{r>R\}$, are subsets of [-$M_+$-]{+$M_+$,+} [-throughout.-]{+unless another space is named.+} The area of
$S$ is $A=4\pi(r_+^2+a^2)=72\pi/5$. The angular momentum is $|J|=Ma=3/5$.

## Change 3: 1. Statement (from line 72)

*Idea of the proof.* On a fixed  ... Killing energy of the two is negative. {+A wave enters the two charges with *minus* its Killing energy
and angular momentum ((5.1) and (2)). +}So{+ the waves contribute a positive multiple of $(1,0)$ to leading order, and+} suitable amplitudes cancel both charges exactly.
Nothing ...  by the negative energy of the waves.

## Change 4: 2.3 Green identity and charges (from line 139)

*Charges.* For a residual $F=(F_0,F_j)$ (densities, in  ...  two entries are $\frac1{16\pi}\int(N_aF_0+2Y_a^jF_j)$ for $k_a=(N_a,Y_a)$, $a=1,2$.{+ The integral is over the region under consideration; in Sections 4.5 and 6 this is $\Omega$.+}

## Change 5: 2.5 Notation used later (for reference) (from line 190)

Symbols with a local meaning: $\kappa_i,\hat\kappa_i$ are  ... the source and its adjoint, not the [-momentum.-]{+momentum; only in the pairs $(g,P)$, $(g',P')$ and the variation $(h,p)$ in the proofs of Lemmas 4.1 and 4.3 are $P$, $P'$ and $p$ the momentum and its variation.+} $\phi$ is the angle; $\phi$ in quotations ... small parameter in Sections 8–10 and Appendix [-B.-]{+B (in Section 8 it is $\eta(\varepsilon)$, in Section 10 an independent parameter).+} $t$ is the time coordinate in Sections ...  constants; $c_q$ are coefficient functions in A.5.

## Change 6: 3. The annulus and the approximate data (from line 211)

*Interpolation.* Fix $\chi\in C^\infty(\mathbb R)$, $\chi=0$ for $r\le5$, $\chi=1$ for [-$r\ge10$,-]{+$r\ge10$.+} [-and-]{+The+} [-put-]{+interpolation+} [-$I_\varepsilon=U_*+\chi(r)(U_\varepsilon-U_*)$.-]{+between the two slices is $U_*+\chi(r)(U_\varepsilon-U_*)$; it is used in (6.2).+}

## Change 7: 4.2 Hypothesis table (from line 274)

| # | Hypothesis | Where in  ... fixed compact set $\mathcal C\subset\Omega$ | $x\ge [-x_0>0$-]{+x_{\mathcal C}>0$+} on $\mathcal C$, so the norm is ...  (CD B.4), because $x^{-3}e^{-1/(2x)}$ is bounded |

## Change 8: 4.4 The solver with parameters (from line 339)

Put $R_1=\min\{R,1/(2C_1C_2)\}$. *Solution with a bound.* Note  ... $$f_b(y_j')=f_{b_j}(y_j)+o(1)=-\pi_{b_j}\psi^{-2}\Psi(b_j)+o(1)=-\pi_b\psi^{-2}\Psi(b)+o(1)=f_b(y(b))+o(1),$$
in the norm of $H^3_{x^2,\psi}\times H^2_{x^2,\psi}$. {+For small $\delta$ the bound above gives $\|y_j\|\le C\|\Psi(b_j)\|_{C^3(\mathcal C)}\le R_1/2$, so $\|y_j'\|\le R_1$ for large $j$ and +}(4.2){+ can be applied. It+} gives $y_j'\to y(b)$, so $y_j\to y(b)$ and ...  derivatives of $b$ in item 4 cover.

## Change 9: 5. Exact compactly supported waves and formula (1) (from line 366)

Everything in this section takes place at  ... the coefficients of $e$ and
$e^2$ in [-$\Phi(U_e)$.-]{+$\Phi(U_e)$, where $U_e=(g_e,P_e)$ is the path defined in Section 5.1.+} $dV_*=\sqrt{g_*}\,dr\,dz\,d\phi$.

## Change 10: 6.2 Base data and expansion of the charges (from line 532)

*Order of the choices.*{+ The cut-off $\chi$, the function $x$ and the set $\mathcal C$ were fixed in Section 3; they do not depend on $\ell$.+} The half-width $\ell$, the profiles $b_1,b_2$ and ...  chosen last and may depend on $\varepsilon$.{+ (In Section 10, $s_c$, $f$, $\chi_1$ and $\eta_0$ depend only on the Kerr reference and on $r_a$, not on $\varepsilon$.)+}

## Change 11: 7. The horizon: outermost and strictly area-minimizing (from line 604)

*Proof.* Let $\bar r=\sup_{E\cap M_+}r$, so $r_+<\bar  ... so $\bar r$ is attained at some [-$x_0\in\overline-]{+$\bar p\in\overline+} E\cap M_+$. Since $E$ is open, $r<\bar r$ on $E\cap M_+$; so [-$x_0\in\partial-]{+$\bar p\in\partial+} E$, and near [-$x_0$-]{+$\bar p$+} the set $E$ lies in $\{r<\bar r\}$. ... E$ is tangent to $S_{\bar r}$ at [-$x_0$,-]{+$\bar p$,+} with the same outward normal, and it ... side $\{r\le\bar r\}$. Comparing second derivatives at [-$x_0$,-]{+$\bar p$,+} $H_{\partial [-E}(x_0)\ge-]{+E}(\bar p)\ge+} H_{S_{\bar [-r}}(x_0)$.-]{+r}}(\bar p)$.+} Also $\mathrm{tr}_{\partial E}\,K=\mathrm{tr}_{S_{\bar r}}\,K$ at [-$x_0$,-]{+$\bar p$,+} because the tangent planes agree. So $\theta_+(\partial [-E)(x_0)\ge\theta_+(S_{\bar-]{+E)(\bar+} [-r})(x_0)>0$-]{+p)\ge\theta_+(S_{\bar r})(\bar p)>0$+} by (7.3). $\square$

## Change 12: 7. The horizon: outermost and strictly area-minimizing (from line 613)

{+Notation in this proof: $\partial^*E$ is the reduced boundary of $E$, $n_E$ its outward unit normal, and $\mathcal H^2$ is the two-dimensional Hausdorff measure (not the density $\mathcal H$ of (2.2)).+}

## Change 13: 9. The Corollary and exterior conditions (from line 644)

{+*Scope.* The Corollary excludes every $J$ that is determined by the data at $S$. It does not exclude a $J$ that also depends on the exterior of $S$. One quantity of that kind, the angular momentum of the designated end, is $3/5$ for these data as well (item 2 of Theorem A), so (1.1) fails for it too, with the same numbers.+}

## Change 14: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 655)

**Corollary 10.1.** There is $\eta_0>0$ such that  ... 2, 4 and 5 of Theorem A [-hold.-]{+hold (for item 4 the change of Section 8 is made as well, with its own parameter $\eta(\varepsilon)$, which is not the $\eta$ here).+} On $M_-\cup S\cup\{r\le r_a\}$ the data are ...  holds with $S_\eta$ in place of $S$.

## Change 15: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 674)

*Conclusion.* The data of Theorem A are  ... large $r$ nothing changes. $\varepsilon_0$ is not [-affected, since-]{+affected:+} the change is made in [-$\{r<r_a\}$.-]{+$M_-\cup S\cup\{r<r_a\}$, and no bound on $\varepsilon$ in Sections 3, 6 and 7 involves this set.+} The fields on $S_\eta$ are those of a cross-section of the Kerr horizon, so $J(S_\eta)=3/5$. $\square$

## Change 16: Appendix A. A direct proof of Proposition 4.2 (from line 681)

The weights are (3.1): $\varphi=x^2$, $\psi=e^{-1/x}$, on  ...  are those of $g_*$. $L^2_\psi$ has the{+ squared+} norm $\int\psi^2|\cdot|^2d\mu_*$. Write $y=(Y,N)$. The first component ...  on $b_*$, $\Omega$, $x$ and $\mathcal C$.

## Change 17: 11. Verification (from line 880)

{+*The projected solver on the Kerr shell itself (numerical evidence for Proposition 4.2, not part of the proof).* I ran the solver of Appendix A on $\Omega$, with $K_*\ne0$, both KIDs, and fields that depend on $r$ and $z$, for axisymmetric base data: those of Section 3 without the waves. The matrix of $L_0$ comes from the AI reviewer's code
for Lemma A.2; $\Psi$, $P_0^*$, the correction and the charges are computed by a separate code of mine. For $\varepsilon=10^{-4}$ the successive corrections have norms $4\cdot10^{-1}$, $9\cdot10^{-6}$, $3\cdot10^{-11}$, and the charges are $\mathcal P(\Phi(U))/\varepsilon=(-0.9999965,\,0.0000000)$; Lemma 6.1 gives $(-1,0)$ up to $O(\varepsilon)$. If instead
$a$ is kept fixed, so that the angular momentum of the end changes, the charges are $(-0.9999966,\,0.6000000)$, as the same computation predicts, $(-1,\partial_\varepsilon\mathsf j)=(-1,\frac35)$. In both cases (4.1) holds at all quadrature points with relative error at most $2.1\cdot10^{-4}$ for $1.95<r<21.4$ and $1.7\cdot10^{-3}$ for $21.4<r<21.8$; near the ends of the trial
functions, at $x_{\min}=0.04$, it is not resolved. The last step was tested in the same class: with an axisymmetric perturbation of size $s=0.002$ in $5.5<r<9.5$ and the mass of the outer Kerr end adjusted so that both charges vanish, the largest value of $|\Psi|$ on $\Omega$ drops from
$2.8\cdot10^{-4}$ to $1.5\cdot10^{-9}$, and the mass is $1+5.48\,s^2$. A separate script that uses only the values of the corrected $g$ and $K$ at the nodes, and differentiates them numerically, finds the same. The mass goes up, the sign one expects for an axisymmetric perturbation; Theorem A lowers the mass with waves that are not axisymmetric, and those are not part of this test. (In this code $x(r)$ is analytic and equals the distance to the boundary only to first order.) Code and outputs: `verify/evidence_kerr_solver/`.+}

## Change 18: 13. Limitations (from line 933)

* $\varepsilon_0$ is not quantified, and $m$  ... * Only $M=1$, $a=3/5$ is treated.
* {+The Corollary excludes every $J$ that is determined by the fields or jets at $S$. It does not exclude a $J$ that also depends on the exterior (Section 9, *Scope*).
* +}Only the negative half of the second  ...  the package). No human has checked it.
