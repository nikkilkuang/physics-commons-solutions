# Changes against `solution_as_reviewed_round9.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text.

## Change 1: 1. Statement (from line 72)

*Idea of the proof.* On a fixed  ... fields
$\partial_t,\partial_\phi$ of Kerr. The interpolation contributes [-$\varepsilon\,(-1,0)$-]{+$\varepsilon\,(-1,0)+O(\varepsilon^2)$+} to them. Two compactly supported gravitational waves ...  by the negative energy of the waves.

## Change 2: 2.5 Notation used later (for reference) (from line 190)

Symbols with a local meaning: $E$ is  ... region in $M_K$ (Sections 1, 7 and [-10).-]{+10); with two indices, $E^{ij}$ is the tensor in (2.8) and (5.8), and $E_{ij}$ the symmetrized derivative in Section 5.2 (c).+} $J$ is the angular momentum that is to be defined; in {+Section 2.3 it is the usual angular momentum of Kerr, and in +}Sections 2.1 and 4 and in Appendix A[- it is-] the momentum constraint. $f$ has its own ...  constants; $c_q$ are coefficient functions in A.5.

## Change 3: 5. Exact compactly supported waves and formula (1) (from line 366)

Everything in this section takes place at  ... $U_e=(g_e,P_e)$ is the path defined in Section [-5.1.-]{+5.1; the components of $\Phi_k$ are written $(\mathcal H_k,\mathcal M_{j,k})$.+} $dV_*=\sqrt{g_*}\,dr\,dz\,d\phi$.

## Change 4: 5.2 An exact right inverse on a high angular mode (from line 437)

*(c) $\mathbf M_\infty$ is injective at every  ...  of $n^{-1}\partial_a$ and
$\mathbf D_\phi=-i$; these commute.{+ $\mathbf D^\alpha f$ stands for $f_\alpha$, and likewise for $X^k$; no product of more than two $\mathbf D_a$ occurs.+} An element of the kernel is a ...  $\mathbf D_a\mathbf D_bX_k=0$: all eighteen $X^k_\alpha$ vanish.

## Change 5: 5.7 Two waves with negative total energy (from line 503)

Choose $\ell\le10^{-3}$ so small that $|N/X+s_i\beta-\kappa_i|\le\frac1{100}$ on  ... with $\int d\mu_{b_i}=1$. Apply Proposition 5.1 with [-$(b_i,s_i)$,-]{+$(b_i,s_i)$ (here $\mathsf R$ is the closure of the $(r,z)$ rectangle of $\mathcal T_i$),+} and fix one $n$,
from now on, ...  depend on $\varepsilon$. Put
$$c=-\frac1{\hat\kappa_1+\hat\kappa_2}>0,\qquad\text{so that}\qquad c\,(q_1+q_2)=(-1,0),\qquad\det[q_1\,q_2]=-(\hat\kappa_1+\hat\kappa_2)\ne0.\tag{5.19}$$

## Change 6: 6.1 The charge deficit of the interpolation (from line 516)

*Proof.* $\Phi(U_\varepsilon)=0$ for all $\varepsilon$, so $D\Phi_*u'=0$. By (2.7) with $k_a$, $\partial_iB^i[k_a;u']=0$ on $\{r\ge r_a\}$,{+ where $B^i[k;V]$ is (2.9) with $(N,Y)=k$ and $(h,p)=V$;+} so the flux $\mathfrak F_a(R)=\oint_{r=R}B^r[k_a;u']\,dz\,d\phi$ does not ...  (2.11) gives
$$\mathcal P(D\Phi_*[\chi u'])=\tfrac1{16\pi}\big(\mathfrak F_1,\mathfrak F_2\big).$$

## Change 7: 6.1 The charge deficit of the interpolation (from line 522)

*$\mathfrak F_1$.* For $k_1=(N,\beta\partial_\phi)$ let $R\to\infty$. The  ... terms with $\nabla N=O(r^{-2})$ contribute $O(r^{-3})$ to [-the-]{+$B^r/\sqrt+} [-density,-]{+g$,+} that is, nothing in the limit. For ...  here $-\frac4{r^2}$. So $\mathfrak F_1=\lim4\pi R^2\big(-\frac4{R^2}\big)=-16\pi$. $\square$

## Change 8: 6.3 Solving for the amplitudes (from line 557)

Let $\mathfrak L$ be the inverse of the $2\times2$ matrix [-$c\,[q_1\,q_2]$,-]{+$c\,[q_1\,q_2]$ with the columns $c\,q_1$, $c\,q_2$,+} which exists by (5.19). By (5.19), $\mathfrak L(-1,0)=(1,1)$. So
$$\mathfrak L\,\varrho_\varepsilon(\xi)=(1,1)-\xi+O(\sqrt\varepsilon)\qquad\text{uniformly on }Q.\tag{6.5}$$

## Change 9: 8. Data without continuous symmetry (from line 626)

Let $\mathsf U$ be the data of  ... the compact set $r_b+1\le r\le r_b+2$, and [-they-]{+there both+} depend smoothly on $(\eta,\varepsilon)$, also at $\varepsilon=0$. ...  $\varepsilon\to0$; then item 5 holds as well.

## Change 10: 10. Optional: a strictly future cut ($\theta_-<0$) (from line 666)

*The mean curvature of $S_\eta$ in $\Sigma_\eta$  ... (Directly: $\mathcal Bf=-2K(\nu,\nabla_Sf)$, because $S$ is totally [-geodesic and-]{+geodesic,+} $\mathrm{tr}_{S_r}\,K=0$ for all [-$r$;-]{+$r$, and by (2.6) $K(\nu,\cdot)$ has on $S$ only a $\phi$-component, which does not depend on $\phi$;+} this is $0$ for axisymmetric $f$.) So $H(S_\eta)=\eta\,\mathsf h+O(\eta^2)>0$ for small $\eta>0$, and
$\theta_-(S_\eta)=\theta_+(S_\eta)-2H(S_\eta)=-2H(S_\eta)<0$.
