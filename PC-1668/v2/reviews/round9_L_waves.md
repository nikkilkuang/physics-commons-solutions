# Round 9, referee L: the waves and the final solve (Sections 5 and 6, with 2.1, 2.3, 3)

Text: `reviews/solution_as_reviewed_round9.md`; line numbers refer to it. I assumed that there is a fatal error (sign, factor, order in n or eps, uniformity) and looked for it. I did not find one. All my findings are small and none touches the theorem.

Taken for granted, as instructed: Proposition 4.2, Lemma 4.3 (I did re-derive its three lines), Lemmas A.3, A.4, (A.12), Section A.5. So every PASS below means "given the solver".

## Verdicts

| Part | Verdict |
|---|---|
| Proposition 5.1, formula (1) (Sections 5.1-5.6) | PASS |
| Section 5.7 | PASS |
| Lemma 6.1 | PASS (one wrong word in the proof, F4) |
| Sections 6.2 and 6.3 (items 1, 2, 5 of Theorem A, given the solver) | PASS |
| Section 6.4 (given Lemmas A.3, A.4, (A.12), A.5) | PASS |
| The ten changed passages | PASS AFTER MINOR FIXES: change 6 overclaims as written (F1), change 9 gives an incomplete reason (F2), change 2 is not exhaustive (F3); parts of changes 8 and 10 I could not check |

## Findings

| # | Line | Severity | What is wrong | Effect on the theorem | Repair (new wording) |
|---|---|---|---|---|---|
| F1 | 629 (change 6) | MINOR | "They differ from the old ones only on the compact set ..., and they depend smoothly on $(\eta,\varepsilon)$, also at $\varepsilon=0$." The subject is the new data on all of $M_K$. On $\overline\Omega$ this is not proved, and at $\varepsilon=0$ it is false: the amplitudes $\xi(\varepsilon)$ come from Brouwer's theorem (no continuity in $\varepsilon$), and the waves have size $\sqrt\varepsilon$. | None. Only the set $r_b+1\le r\le r_b+2$ is needed, and there it is true. | "They differ from the old ones only on the compact set $r_b+1\le r\le r_b+2$, and there both depend smoothly on $(\eta,\varepsilon)$, also at $\varepsilon=0$." |
| F2 | 669 (change 9) | MINOR | "$\mathcal Bf=-2K(\nu,\nabla_Sf)$, because $S$ is totally geodesic and $\mathrm{tr}_{S_r}K=0$ for all $r$". The formula is correct for Kerr (tested numerically), but the two reasons do not suffice. In general there is the extra term $-2f\,[\mathrm{div}_S(K(\nu,\cdot))+K(\nu,\nabla_S\log\lvert\partial_s\rvert)]$. It vanishes here because $K(\nu,\cdot)$ on $S$ has only a $\phi$-component, independent of $\phi$. | None. The remark is in parentheses; the isometry argument before it is complete. | "(Directly: $\mathcal Bf=-2K(\nu,\nabla_Sf)$, because $S$ is totally geodesic, $\mathrm{tr}_{S_r}K=0$ for all $r$, and by (2.6) $K(\nu,\cdot)$ has on $S$ only a $\phi$-component, which does not depend on $\phi$; this is $0$ for axisymmetric $f$.)" |
| F3 | 190 (change 2) | TYPO | The list of local meanings is true but not complete: $E^{ij}$ is the tensor of (2.8) and (5.8), $E_{ij}$ is a symbol in 5.2 (c), and in Section 2.3 $J$ is the usual angular momentum of Kerr. | None | Add: "with two indices, $E^{ij}$ is the tensor in (2.8), (5.8) and $E_{ij}$ the symmetrized derivative in Section 5.2 (c)"; and "in Section 2.3 $J$ is the usual angular momentum of Kerr". |
| F4 | 525 | TYPO | "contribute $O(r^{-3})$ to the density". In the coordinates $(r,z,\phi)$ the density $B^r$ contains $\sqrt g\sim r^2$, so the contribution to it is $O(r^{-1})$; $O(r^{-3})$ is right for $B^r/\sqrt g$. | None, the limit is $0$ either way. | "contribute $O(r^{-3})$ to $B^r/\sqrt g$, that is, nothing in the limit." |
| F5 | 74 | TYPO | "The interpolation contributes $\varepsilon(-1,0)$ to them" holds to leading order only (I find $-0.999991\,\varepsilon$ at $\varepsilon=10^{-4}$). | None; line 547 has the $O(\varepsilon^2)$. | "contributes $\varepsilon\,(-1,0)+O(\varepsilon^2)$ to them" |

No finding is FATAL or MAJOR.

## Task by task

**1. Section 2.3.** *By argument:* I derived (2.3), (2.7), (2.8), (2.9), $E^{ij}$, (2.10) by hand with $K=\frac12\mathcal L_ng$; all signs and factors agree. $\mathsf j=-ma$: $P^r{}_\phi=-\mathsf D^2(1-z^2)\partial_r\beta/(2\Sigma^2)\to-3ma(1-z^2)$ and $\frac1{8\pi}\cdot\frac{8\pi}3$. *Numerically (own 4-variable jets, 40 digits, background without symmetry, random $N,Y,h,p$):* the two sides of (2.7) agree to $8\cdot10^{-41}$; (2.3) to $6\cdot10^{-41}$; $\mathcal A=\mathcal D=0$ for $k_1,k_2$ at a Kerr point to $10^{-41}$. Lemma 2.1: for each of the twelve components of $(h,p)$ both charges vanish, to $10^{-13}$ of the integral of the modulus at the finest quadrature.

**2. Section 5.1.** *By argument:* (5.3) from the Gauss and Riccati equations; (5.4), (5.5) by hand. Nothing of order $e^2$ is missing: $\mathrm{tr}\,P_e=O(e^2)$ enters squared; $\sqrt{g_e}=\sqrt{g_*}$ exactly; the cross term $P_*\cdot v$ is zero because $g_e$ is diagonal and there is no common component; the change of $|P_*|^2$ with the metric is $O(n^{-2})$ at order $e^2$; $\mathcal M_{r,2},\mathcal M_{z,2}$ do not enter, because both KIDs have $Y^r=Y^z=0$. *Numerically (nonlinear map along the exact path of 5.1):* $\mathcal M_{\phi,1}=0$; $\mathcal M_{\phi,2}$ agrees with (5.5) up to the factor $\cosh u$ of line 410, which is of higher order in $e$; $n\sup|\mathcal H_1|$ is constant; the deviation of $\mathcal H_2$ from (5.5) falls by $4.0$ for each doubling of $n$, as $O(n^{-2})$ says.

**3. Lemma 5.2.** *By argument:* the powers of $n$ in $\mathbf M_n=\mathbf M_\infty+\mathbf M'/n+\mathbf M''/n^2$, the injectivity in (c), and the transposition in (e) are correct; the support is that of $S$, because (5.11) is a differential operator applied to $S$. *Numerically:* $\mathbf M_\infty$, built by hand from frozen coefficients at $r=1.80394$, $z=-0.0004$, has rank 24. Smallest singular value: $0.874$ in an orthonormal frame (largest $2.288$, determinant $2048$), $6.2\cdot10^{-4}$ in coordinate components; minimum over the whole rectangle of tube 1: $3.4\cdot10^{-4}$, and the same for $\mathbf M_n$, $n=50,\dots,64000$. The form of $\mathbf M_n$ is exact ($2\cdot10^{-13}$). For a random complex source $S$: $|L_n\mathcal R_nS-S|\le2\cdot10^{-13}$, $n^2|h|$ is constant for $n=300,\dots,3\cdot10^5$, and $n|p|$ tends to a constant ($0.0123$, $0.0117$, $0.0117$ at $n=3\cdot10^3,3\cdot10^4,3\cdot10^5$), as (5.7) says. So the lemma does give an exact solution. For the wave of tube 1 the linear residual drops from $4.9\cdot10^6$ (raw) to $5\cdot10^{-7}$ (exact wave), which is rounding, and the correction is exactly $0$ outside $\mathrm{supp}\,b$.

**4. Sections 5.3-5.6.** *By argument:* $2\Phi_2=D^2\Phi_*[V_{\rm raw},V_{\rm raw}]+D\Phi_*V^{(2)}$, Lemma 2.1 removes the second term, and (5.15) follows with the factor $\frac1{16\pi}\cdot\frac12=\frac1{32\pi}$. For (5.16) I went through all nine types of terms: only $h\,\partial\partial h'$ and $h'\partial\partial h$ need the integration by parts, the derivative then falls on $N\cdot$(coefficient) or on $h$; the divergence in $D^2\mathcal M_\phi$ goes to $\beta$ or integrates to zero. With (5.13), $|q(V_n)-q(V_{\rm raw})|\le C/n$. *Numerically:* see task 10; the observed error is $O(n^{-2})$, better than claimed.

**5. Section 5.7.** *Exact (own fractions, from the 4-metric):* $\kappa_1=-2475/16861$, $\kappa_2=2280/48413$, sum $-81379095/816291593<-\frac1{11}$, both square roots rational as stated. Half-width $10^{-3}$ already suffices: $|N/X+s_i\beta-\kappa_i|\le0.0031$ and $2.3\cdot10^{-6}$. Worst case of the normalization: $\hat\kappa_1+\hat\kappa_2\le-0.0774$, so (5.18), (5.19) hold with room. Tube 1 is $1.80264<r<1.80464$: outside $r_+$ and $r_a$, inside $\mathcal C$, inside the ergoregion. Tube 2 is $20.2073<r<20.2093$: outside the ergoregion, inside $\mathcal C$ and in $\{\chi=1\}$.

**6. Lemma 6.1, second derivation.** *Numerically:* direct integration of the linearized constraints of $\chi u'$ over $5<r<10$ ($C^\infty$ cut-off, my own linear operator, $u'$ by complex step) gives $(-1.0000000000,\,-4\cdot10^{-18})$. The nonlinear map of the interpolation gives $P(\Phi)/\varepsilon=(-0.99912,0)$, $(-0.999912,0)$, $(-0.9999912,0)$ for $\varepsilon=10^{-2},10^{-3},10^{-4}$. If $a$ is kept fixed instead, I get $(-1,+0.6)=(-1,\partial_\varepsilon(-ma))$, which confirms the sign convention of the second entry. *By hand:* change the gauge so that the horizon of $U_\varepsilon$ stays at $S$; this does not alter the flux. At $S$, where $N=0$ and $\delta\mathsf j=0$, one gets $\frac1{16\pi}\mathfrak F_1=\frac{\kappa_H}{8\pi}\delta A$ with $\kappa_H=\frac29$ and, at fixed $J$, $\frac{dA}{dM}=36\pi$. For $\delta M=-1$ this is $-\frac{2/9}{8\pi}\cdot36\pi=-1$.

**7. Section 6.2.** *By argument:* the order of the choices is not circular ($\delta$, $C$ depend on $\mathcal C$, not on $\ell$, $b_i$, $n$). Hypotheses of Proposition 4.2: $b_{\varepsilon,\xi}$ is smooth on $\overline\Omega$, $\|b_{\varepsilon,\xi}-b_*\|_{C^6}=O(\sqrt\varepsilon)$ uniformly on $Q$, and the residual is supported in $\mathcal T_1\cup\mathcal T_2\cup\{5\le r\le10\}\subset\mathcal C$. The remainder is cubic in the $C^2$ norm of $\mathsf A+\mathsf W$, so $O(\varepsilon^{3/2})$. $\mathsf W$ is flat on $\partial\Omega$, so $\mathcal P(D\Phi_*\mathsf W)=0$ exactly and $\mathsf W$ enters only through $D^2\Phi_*[\mathsf A,\mathsf W]=O(\varepsilon^{3/2})$. That $V_2$ sits on $U_\varepsilon$ and not on $U_*$ costs only $O(\varepsilon^{3/2})$. Continuity in $\xi$ follows from item 3. *Numerically (interpolation and both waves, nonlinear map, no $\mathsf W$):* at three points $\xi$ and for $\varepsilon=10^{-6},\dots,10^{-9}$, $\varrho_\varepsilon(\xi)$ agrees with the leading part of (2) to $7\cdot10^{-7}$ or better (to $1.2\cdot10^{-8}$ at $\varepsilon=10^{-7}$; for smaller $\varepsilon$ rounding dominates). The zero is at $\xi=(1,1)$ up to $6\cdot10^{-8}$. With a random compactly supported $\mathsf W$ of size $\varepsilon$ in tube 1: its own charge is $O(\varepsilon^2)$ and its effect on the total is $O(\varepsilon^{3/2})$. (My first version of this last test showed a charge of order $\varepsilon$. That was an error in my script, a field whose derivatives did not belong to it; the corrected test is `t5c_W.py`.)

**8. Section 6.3.** *By argument:* $\mathfrak L(-1,0)=(1,1)$, (6.5), the map $G_\varepsilon:Q\to Q$, and the degree $\det(-\mathrm{Id}_2)=1$ are correct. A zero of $\varrho_\varepsilon$ gives $\Phi(U)=0$ by Lemma 4.3. Near $r_a$ and $r_b$ the data are $U_*+\mathsf W$ and $U_\varepsilon+\mathsf W$ with $\mathsf W$ flat, so they are smooth across. The exponents in the interpolation inequality fit ($\frac12\cdot2+\frac12(2k-2)=k$), and item 4 of Proposition 4.2 is applied with bounds uniform in $\varepsilon$ and $\xi$. *Numerically:* the ADM surface integrals of the end tend to $E=m$, $P=0$.

**9. Section 6.4.** *By argument:* same conclusion. $\mathcal G$ vanishes to second order in $\tau$; (6.7) and (6.8) are correct, including the sign $J=-2\mathcal M/\sqrt g$; the derivative in $(\xi,y)$ is block triangular with invertible diagonal, by (5.19) and Lemma A.3. It does not use item 3 of Proposition 4.2 or any continuity in $\xi$. It is not independent of the rest: it shares Lemma 6.1, (5.18), Lemmas A.3, A.4, (A.12) and Section A.5 with the first proof.

**10. Independent test of the main point.** Own code (`jl.py`, `wave.py`): curvature from Christoffel symbols, jets in $(r,z)$, exact Fourier dependence, finite amplitude $\pm e$; formula (1) is not used. Values of $-\mathcal P(\Phi(U_*+eV_n))/e^2$ for a $C_c^\infty$ profile with $\int d\mu_b=1$:

| tube | $n$ | from the nonlinear map | formula (1) |
|---|---|---|---|
| 1, $s=+1$ | 16000 | $(-0.146639,\ 0.999535)$ | $(-0.146855,\ 1)$ |
| 1 | 64000 | $(-0.146846,\ 0.999998)$ | same |
| 1 | 128000 | $(-0.146852,\ 1.000000)$ | same |
| 2, $s=-1$ | $1.6\cdot10^6$ | $(0.047105,\ -1.000000)$ | $(0.047095,\ -1)$ |
| 2 | $6.4\cdot10^6$ | $(0.047095,\ -1.000000)$ | same |

For the raw wave the agreement is $2\cdot10^{-9}$ or better. Also confirmed: two tubes off the equator, one of them in the ergoregion (negative first entry), and flat space, where the first entry is positive, as it must be. With $n=64000$ in tube 1 and $1.6\cdot10^6$ in tube 2: $q_1=(-0.146846,1)$, $q_2=(0.047105,-1)$, $c=10.026$. The interpolation gives $-\varepsilon$ (task 6), so sign and size match in (2). The waves are resolved only for large $n$: in tube 1 the first entry has the wrong sign at $n=2000$. This does not contradict the text, which takes $n$ large.

**11. The ten passages.**

| Change | Result |
|---|---|
| 1 (line 66) | True, fits. |
| 2 (line 190) | True, not complete: F3. |
| 3 (lines 594-598) | True; the identity in parentheses is exact for every $m$. |
| 4 (line 612) | True. |
| 5 (line 620) | True (take $\varrho_j$ increasing). |
| 6 (line 629) | Overclaims as written: F1. The conclusion is right. |
| 7 (line 633) | True. |
| 8 (line 645 ff.) | The mathematics is true and agrees with Section 2.3. The quotation from issue #6270 and the words "not opened in this run" are not checked. |
| 9 (lines 662-669) | True; the reason in the parenthesis is incomplete: F2. Formula tested at three points of $S$ with a non-axisymmetric $f$: agreement in all 8 printed digits. |
| 10 (lines 884-886) | Not checked: the evidence folder and the cited report were closed to me. The wording is consistent with the lines around it. |

**12. Cold read of Sections 1, 5, 6.** Places where I stopped, all harmless:
1. Line 74: F5.
2. Lines 367, 396: $\mathcal H_k$, $\mathcal M_{j,k}$ are used without definition. Add in line 368: "the components of $\Phi_k$ are written $(\mathcal H_k,\mathcal M_{j,k})$."
3. Line 437: a "formal symbol" acts on a "set of numbers". Add: "$\mathbf D^\alpha f$ stands for $f_\alpha$, and likewise for $X^k$; no product of more than two $\mathbf D_a$ occurs."
4. Lines 214, 366, 503: $\mathcal T_i$ is open in Section 3, while Section 5 needs a closed rectangle $\mathsf R$. Add in line 503: "(here $\mathsf R$ is the closure of the $(r,z)$ rectangle of $\mathcal T_i$)".
5. Line 516: the notation $B^i[k;V]$ is not introduced. Add: "$B^i[k;V]$ is (2.9) with $(N,Y)=k$ and $(h,p)=V$."
6. Line 525: F4.
7. Line 557: say that $q_1,q_2$ are the columns.

Apart from F5 I found no statement in Sections 5 and 6, or in items 1, 2 and 5 of Theorem A, that is stronger than what is proved, given the solver. Items 3 and 4 and the Corollary rest on Sections 7 to 9, which I did not review.

## The supplied scripts

Run from a private copy after my own computations: `check_kerr.py`, `check_wave_symbolic.py`, `check_wave_numeric.py`, `check_numbers.py`, `check_flux.py`. All print `True` everywhere and test what Section 11 says; in check 5 the deviations at the largest $n$ are $0.36\%$, $0.23\%$, $0.27\%$. The numbers in lines 875-876 come from a code I was not allowed to see. My code reproduces them if the profile is $\cos^{10}$ in each variable, which is my guess from "only nine times differentiable": $2.66\cdot10^{-4}$, $5.84\cdot10^{-5}$, $(-0.14680,1)$, $(0.04714,-1)$.

## Not checked

* The solver: Proposition 4.2, Lemmas A.1-A.4, Section A.5, the quotations from Chruściel and Delay.
* Sections 7 to 10 apart from the changed passages; Section 2.4 and Appendix B.
* No run with the true correction $\mathsf W$ of the solver together with the waves; the test in task 7 uses a random $\mathsf W$ of the right size.
* The constants in $O(1/n)$ and $O(\sqrt\varepsilon)$, and any explicit $\varepsilon_0$ (the text claims none).
* The quotation in change 8, the numbers and the cited report in change 10, `verify/evidence_*`.

## My scripts (`reviews/scratch_l/`)

`jl.py`, `wave.py` (library); `t1_numbers.py` (task 5); `t2_wave.py` (tasks 3, 4, 10); `t2_poly.py`, `t2_cos.py` (lines 875-876); `t3_Minf.py` (task 3); `t4_full.py` (tasks 6, 7, 10; its part (iii) contains the error mentioned in task 7); `t5_W.py` (same error), `t5b_W.py` (Lemma 2.1), `t5c_W.py` (corrected test of $\mathsf W$); `t6_green.py` (task 1); `t7_R1R2.py` (task 2); `t8_adm.py` (task 8); `t9_extra.py` (Lemma 5.2 with random source, other tubes, flat space, change 9); `t10_small.py` (change 3, (5.17), (1.1)).
