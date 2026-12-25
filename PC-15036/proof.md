# Running of the static quadrupolar Love coefficients of a Schwarzschild black hole from one graviton loop, in the Boulware vacuum

Physics Commons problem PC-15036 (*Universal quantum contribution to the Schwarzschild gravitational quadrupolar Love number*). **Claim type: partial result.**

This document is the primary text of the submission. Part I (Secs. 0–12) was written for this submission from the write-up of an autonomous AI run (Claude Opus 5.6, 24 h, alone). Part II reproduces, verbatim, the passages of that write-up on which the claimed results depend. It is cited as **App. §n**, with the agent's own section numbers, and its notes E1–E3 list the passages that are corrected here. The agent's work log is `log.md`. The scripts and input data of the checks are in `verify/` (entry point `verify/run.sh`), and the output of its default mode is `check_output.txt`. **No human has read the derivation** (Sec. 11).

Conventions (those of the agent's write-up). $c=1$; $\ell_{\rm pl}^2=\hbar G$; $r_h=2GM$; $d$ is the spatial dimension, $d=3-2\epsilon$ where stated. $E_{ij}$ and $B_{ij}$ are the electric and magnetic parts of the applied Weyl tensor in the region $r_h\ll r\ll R$, where the static tide is a pure $\ell=2$ polynomial. They are normalised by $\mathrm{Weyl}^2=8(E_{ij}E^{ij}-B_{ij}B^{ij})$. $R$ is the length on which the tide varies, and $X$ stands for $E$ or $B$. *Strict $D=4$* means that background, tensor algebra and loop integrals are four-dimensional from the start. *Internal review* means a separate agent of the same model, started by the run.

---

## 0. Summary of the derivation chain

**Quantity.** At distances $\gg r_h$ a compact body is a worldline with the tidal action

$$S_{\rm tid}=\tfrac14\int d\tau\,\big(\lambda_E E_{ij}E^{ij}+\lambda_B B_{ij}B^{ij}\big),\qquad Q_{ij}=-\lambda_E E_{ij}. \tag{1}$$

For Schwarzschild in classical general relativity $\lambda_E=\lambda_B=0$. The calculation computes the one-loop vacuum energy of the massless fields around a point mass $M$ in a static tide of amplitude $T$ ($T^2=E_{ij}E^{ij}$ or $B_{ij}B^{ij}$), at order $(GM)^3T^2$:

$$E_{\rm vac}=\frac{\hbar}{2\pi}\int_0^\infty d\xi\,F(\xi),\qquad F(\xi)=\mathrm{Tr}\log\mathcal D_\xi ,$$

where $\mathcal D_\xi$ is the quadratic operator at Euclidean Killing frequency $\xi$ (ghosts with weight $-2$). By dimensional analysis $F\ni(GM)^3T^2/\xi\times f(\xi R)$. In the *window* $1/R\ll\xi\ll1/r_h$, $f$ is a constant $C^{\rm Killing}$. The window then gives $\frac{\hbar}{2\pi}C^{\rm Killing}(GM)^3T^2\ln(R/r_h)$. A covariant regulator of the ultraviolet end of the $\xi$ integral adds $\frac12A\ln(R/r_h)$, so that $E_{\rm vac}\ni\frac{\hbar}{2\pi}C\,(GM)^3T^2\ln(R/r_h)$ with $C=C^{\rm Killing}+\frac12A$. Comparing with (1) ($-E_{\rm vac}=\frac14\lambda T^2$) gives $\lambda_X(R)=-\frac{C_X}{4\pi}\hbar r_h^3\ln(R/r_h)$, i.e. the running (2) below with $\mu=1/R$. Only $\hbar(GM)^3$ has the dimension of $\lambda$ at one loop (power counting of arXiv:2609.25875, Sec. 3.3); lower orders in $M$ give powers of $R$ and no logarithm.

**The chain** (App. §2, eq. (7)):

$$C^{\rm Killing}=C_{\rm near}-\Delta C+\tfrac14(\alpha\hat c+A),\qquad C=C^{\rm Killing}+\tfrac12A .$$

| step | what | where | graviton E | graviton B | photon E | photon B |
|---|---|---|---|---|---|---|
| 1 | near zone $r\sim1/\xi$: three-loop vacuum integrals in dimensional regularisation, exact limit $d\to3$ | App. §4 | $121/5$ | $-16/15$ | $-1/15$ | $0$ |
| 2 | worldline operators at $r\to0$, finite remainder $\Delta C$ | App. §5 | $0$ (*argued*) | $0$ (*argued*) | $0$ | $0$ |
| 3 | outer region $r\gg1/\xi$: $\alpha$ ($\mathrm{Riem}^2$ coefficient of $a_2$), $\hat c$ (evanescent Gauss–Bonnet), $A$ (Weyl anomaly + frequency cutoff) | App. §6.1–6.2 | $\alpha=\frac{53}{45}$, $\hat c=-\frac{64}5$, $A=-\frac{3388}{225}$ | $\alpha=\frac{53}{45}$, $\hat c=0$, $A=\frac{32}{15}$ | $\alpha=-\frac{13}{180}$, $\hat c=-\frac{64}5$, $A=-\frac{28}{225}$ | $\hat c=0$, $A=0$ |
| | $\frac14(\alpha\hat c+A)$ | | $-113/15$ | $8/15$ | $1/5$ | $0$ |
| 4 | $C^{\rm Killing}$ = step 1 − step 2 + $\frac14(\alpha\hat c+A)$ | App. §2 | $50/3$ | $-8/15$ | $2/15$ | $0$ |
| 5 | covariant regulator, $+\frac12A$ | App. §6.3 | $-1694/225$ | $16/15$ | $-14/225$ | $0$ |
| | $C$ | | $\mathbf{2056/225}$ | $\mathbf{8/15}$ | $\mathbf{16/225}$ | $\mathbf{0}$ |

$A$ is given per unit $B^2$ in the magnetic columns. `verify/code/assemble.py` produces this table (and the rows of the other fields, used as checks) from the stored loop data and the exact outer-region engine.

**What each step rests on.**
- *Step 1* is exact computer algebra. The coefficients are rational functions of $d$ times Gamma functions, reconstructed from 28 exact evaluations and confirmed exactly at 6 further points. For the graviton the run also reproduced the near-zone numbers in two de Donder gauges (scripts not in this package; Sec. 3).
- *Step 2* is the weakest step. For the graviton, $\Delta C=0$ rests on an argument (field redefinition plus a list of the possible worldline operators, Sec. 3). The identity behind the argument holds exactly, at 29 rational values of $d$ and for the closed forms in $d$ reconstructed from them. The argument is *not proved*.
- *Steps 3 and 5* are exact computer algebra on the exact $D=4$ background. Step 5 is derived in two ways and checked by a direct Pauli–Villars calculation to 12 digits (Sec. 4).
- *Steps 1–4 together* are checked for the graviton by a separate calculation in strict $D=4$ (sum over the total angular momentum $J$ of the loop with the tide itself). It gives $16.66667(1)$ and $-0.533333(1)$ against $50/3$ and $-8/15$. This supports $\Delta C=0$ *numerically*. It assumes a local point body whose only degree of freedom is its position (Sec. 5).

**Translation.** $\beta_X\equiv d\lambda_X/d\ln\mu=\frac{C_X}{4\pi}\hbar r_h^3$. With $\lambda_E=\frac{2}{3G}k_2r_h^5$, $dk_2/d\ln\mu=\frac{3C_E}{8\pi}(\ell_{\rm pl}/r_h)^2=\frac{257}{75\pi}(\ell_{\rm pl}/r_h)^2$ for pure gravity.

**Argued, not computed.** (a) In $\ell=2$ graviton scattering the same coefficient multiplies $(\omega r_h)^5\ln(\omega r_h)$, by $\delta_2^X=\frac25G\omega^5\lambda_X(\omega)$ (Sec. 7). (b) The coefficient is the same for every compact body of size of order $r_h$ that is spherical without the tide, neutral, non-rotating and has a vacuum exterior (Sec. 6). (c) Everything holds in the Boulware vacuum only (Sec. 6).

**Minimal reproduction.** `bash verify/run.sh` (default mode `quick`) needs no FORM and takes about 4 minutes on 4 cores. It prints the table above, the closed-form limits of step 1, $A$ and the sum rule of step 3, the Pauli–Villars step 5 for graviton and photon, the operator identity of step 2 at $d=3$, the de Sitter test of step 2 and the strict-$D=4$ totals. Its output is `check_output.txt`. `bash verify/run.sh full` regenerates the stored data and runs the remaining checks (FORM 5, hours; README).

---

## 1. Results claimed

**Result 1 (running in the Boulware vacuum).** Take one-loop low-energy quantum gravity with $r_h\gg\ell_{\rm pl}$, the massless fields in the Boulware vacuum (no incoming and no outgoing quanta) and $\mu r_h\ll1$. Then graviton and photon loops make the coefficients of (1) depend logarithmically on the scale $\mu$ at which the tide probes the body ($\mu\sim1/R$ for a static tide):

$$\mu\frac{d\lambda_X}{d\mu}=\frac{C_X}{4\pi}\,\hbar\,r_h^3,\qquad C_E=\frac{2056}{225}+\frac{16}{225}\,n_1,\qquad C_B=\frac8{15}, \tag{2}$$

where $n_1$ is the number of photons. Numerically, for pure gravity, $\beta_E=\frac{514}{225\pi}\hbar r_h^3=0.72716\,\hbar r_h^3$, $\beta_B=\frac{2}{15\pi}\hbar r_h^3=0.04244\,\hbar r_h^3$, and $dk_2/d\ln\mu=\frac{257}{75\pi}(\ell_{\rm pl}/r_h)^2=1.0907\,(\ell_{\rm pl}/r_h)^2$. In terms of $Mr_h^2\ell_{\rm pl}^2$ (the scaling quoted in arXiv:2609.25875), $\beta_E=\frac{1028}{225\pi}Mr_h^2\ell_{\rm pl}^2$. With one photon, $C_E=\frac{2072}{225}$ and $dk_2/d\ln\mu=\frac{259}{75\pi}(\ell_{\rm pl}/r_h)^2=1.0992\,(\ell_{\rm pl}/r_h)^2$.

Equivalently, in a static tide that varies on the scale $R\gg r_h$, the one-loop vacuum energy of gravitons and photons contains

$$E_{\rm vac}\ni\frac{\hbar}{2\pi}(GM)^3\big(C_EE_{ij}E^{ij}+C_BB_{ij}B^{ij}\big)\ln\frac{R}{r_h}. \tag{3}$$

The coefficient of $\ln r_h$ is the invariant part of (3). Matter that produces the tide contributes further terms of order $\hbar(GM)^3E^2$ from its own position. These contain no $\ln r_h$ (App. §2), and they are absent for a gravitational wave.

*Status.*
- The photon numbers ($\frac{16}{225}$, $0$) and the graviton numbers ($\frac{2056}{225}$, $\frac8{15}$) are exact rational numbers of a *computer-assisted calculation* in dimensional regularisation. They are not a rigorous proof. The closed forms in $d$ are reconstructed from finitely many exact evaluations; the degree bound was not proved, but the limits agree with the loop data at $\epsilon=\pm10^{-15}$ to 27 digits.
- For the graviton the numbers are **conditional on $\Delta C=0$**, which is *argued, not proved* (Result 3). $\Delta C=0$ is supported numerically by Result 4.
- For the photon, $\Delta C=0$ follows from the static $\ell=1$ solution (App. §5). The photon's $C^{\rm Killing}$ was also reproduced in strict $D=4$ by the partial-wave calculation of Sec. 5 (and, in the run, with an analytic regulator; Sec. 8).
- The constant next to the logarithm is **not computed**.

**Result 2 (fixed-frequency coefficient and covariant step).** In the window, the coefficient of $(GM)^3T^2/\xi$ in the strictly four-dimensional $F(\xi)$ is $C^{\rm Killing}=\frac{50}3$ (E) and $-\frac8{15}$ (B) for the graviton, and $\frac2{15}$ and $0$ for the photon. The step to a covariant regulator adds $\frac12A$ with $A$ as in the table of Sec. 0.

*Status.* $C^{\rm Killing}$ has the status of Result 1. The step $+\frac12A$ is derived analytically in two ways, (a) with $D=4$ heat-kernel cutoffs and (b) in dimensional regularisation with the evanescent $\mathrm{GB}_D$ counterterm (App. §6.3). It is confirmed numerically by a brute-force Pauli–Villars calculation for spins $0,\frac12,1,2$ and both tides, to $10^{-12}$ (Sec. 4).

**Result 3 (no finite worldline remainder for the graviton, $\Delta C=0$).** In dimensional regularisation, the two-derivative worldline operators that can carry a pole at order $M^3$ leave no finite contribution to the graviton coefficient.

*Status.* **Argued, not proved** (field redefinition and enumeration of operators, Sec. 3). The identity behind the argument (I + II = 0, Sec. 3) holds *exactly* (computer algebra) for both operators and both tides, at 29 rational values of $d$ and for the closed forms in $d$ reconstructed from them. Two comparisons with exact physical modes in $D=4$ find no remainder: without a tide, and on Schwarzschild–de Sitter space (*numerical evidence*). Result 4 supports it.

**Result 4 (strict $D=4$ check).** A strict $D=4$ sum over the total angular momentum $J$ of the graviton loop, with the tide itself, gives $16.66667(1)$ (E) and $-0.533333(1)$ (B) for $C^{\rm Killing}$. With rational numbers recognised in the fits inserted, it gives $16.666666668(4)$ and $-0.533333333(2)$. The same code gives $\frac19,\frac2{15}$ (E) and $0,0$ (B) for scalar and photon to about $10^{-9}$.

*Status.* **Numerical evidence**, under stated assumptions (Sec. 5). The condition at $r=0$ assumes that the body is local and that its position (recoil) is its only degree of freedom; gauge invariance alone does not fix the result. This calculation tests $C^{\rm Killing}$ only; the step $+\frac12A$ is tested separately (Result 2).

**Statement 5 (scattering; argued, not computed).** In the $\ell=2$ partial waves of graviton scattering off the black hole, the graviton and photon loops give

$$\delta_2^{X}(\omega)\ni\tfrac25G\omega^5\lambda_X(\omega)=\frac{C_X}{10\pi}\Big(\frac{\ell_{\rm pl}}{r_h}\Big)^2(\omega r_h)^5\ln(\omega r_h)+\text{const}\times\omega^5 , \tag{4}$$

with $\frac{C_E}{10\pi}=0.2909$ and $\frac{C_B}{10\pi}=0.01698$ for pure gravity. *Status:* **argued, not computed** (Sec. 7). The relation $\delta_2^X=\frac25G\omega^5\lambda_X$ between (1) and the amplitude is standard and was checked symbolically (`verify/code/checks/partial_waves.py`). That (2) fixes the logarithm in the amplitude rests on a counterterm argument. The full amplitude at this order was not computed.

**Statement 6 (other bodies; argued, not computed).** By an enumeration of worldline operators (App. §8), the graviton and photon coefficients in (2) are expected to be the same for every compact body of mass $M$ and size of order $r_h$ that is spherical when no tide acts, does not rotate, is electrically neutral and has a vacuum exterior. *Status:* **argued, not computed** for any particular body. Bodies with a permanent quadrupole moment or with spin are not covered: a permanent quadrupole adds terms of the same order that were not computed.

---

## 2. Set-up and formula (7)

This section summarises App. §§2–3; the text there is complete.

*Four regions.* At fixed $\xi$ in the window, $F$ receives contributions from four regions. The near zone $r\sim1/\xi$ (point mass plus polynomial tide; three-loop vacuum integrals) gives $C_{\rm near}$. The worldline $r\ll1/\xi$ (poles of worldline operators in dimensional regularisation) gives $-\Delta C$. The outer region $r\sim R\gg1/\xi$ (local heat-kernel expansion) gives $\frac14(\alpha\hat c+A)$. The source of the tide gives local terms on the matter that produces the tide, with no $\ln r_h$; they are dropped. $\alpha$ is the coefficient of $\mathrm{Riem}^2$ in the heat-kernel coefficient $a_2$ of the field. $\hat c$ measures the failure of $\sqrt{-g}\,\mathrm{Riem}^2$ to be a total derivative for $d\ne3$. $A$ is computed from local densities at $d=3$ (App. §6.2).

*Covariant regulator.* The integral over $\xi$ must be regulated covariantly. A cutoff on the Killing frequency is a position-dependent cutoff $\xi/N(x)$ on the local frequency. Converting it to a covariant one adds $\frac12A\ln(R/r_h)$ (App. §6.3). This gives formula (7) of Sec. 0. The term $\frac12A$ comes from frequencies far above $1/r_h$ and from all radii $r_h<r<R$. For gravitons and photons, $C$ is the whole logarithm. (For scalars and Weyl fermions a second logarithm appears; that case is not claimed here, Sec. 10.)

*Background* (App. §3). The background is the $(d+1)$-dimensional point mass plus static electric or magnetic quadrupole tide, solved through orders $M^2$ and $T^2$ in general $d$, with free gauge parameters. `verify/code/checks/ricci_flat.py` checks Ricci flatness.

*Gauge independence.* The quantity used is the $R$-dependence of the on-shell one-loop energy, which is gauge independent on shell. The near-zone and outer contributions scale differently with $R$ ($R^0$ and $R^{-2(d-3)}$), so each is gauge independent by itself (App. §6.1).

## 3. Near zone and $\Delta C$ (App. §§4–5)

**Near zone** (App. §4). Each three-loop word is reduced exactly, in rational arithmetic at rational $d$, to $\Gamma(1-\frac d2)^3$ and one further ratio of Gamma functions. FORM does the vertices and Wick contractions. The graviton values at $\epsilon=\pm10^{-6}$ are $24.2000494649495144$, $24.1999505357920781$ (E) and $-1.06665727193460878$, $-1.06667606143601570$ (B). The exact closed forms in $d$ (App. §4, `verify/data/closed_form.json`) have limits $\frac{121}5$ and $-\frac{16}{15}$; for the photon, $-\frac1{15}$ and $0$. Checks:
- in the run, the graviton was also computed in de Donder gauge with all components, ghosts, source term and recoil, with the flat and with the background-covariant gauge function, and agreed with temporal gauge (these scripts are not in this package);
- all 40 graviton loop integrands were recomputed from the Einstein–Hilbert action in explicit components without FORM (`verify/code/checks/independent_words.py`, target `independent`).

**$\Delta C$ for the photon.** The only operators are the static polarisabilities at $\ell=1$. Their coefficient at relative order $M^3$ in the static $\ell=1$ solution is $O(\epsilon)$, so $\Delta C=0$ (App. §5).

**$\Delta C=0$ for the graviton: the argument** (condensed from App. §5, graviton bullet). At order $M^3$ the operators have two derivatives. Those with gravitons only are $c_R\int d\tau\,\mathcal R$ and $c_V\int d\tau R_{\mu\nu}v^\mu v^\nu$. They vanish by the vacuum equations and contribute nothing. To first order in $c=(c_R,c_V)$ they are produced from the Einstein–Hilbert action by a local field redefinition $g\to g+cZ(g)$ with $Z\propto\delta^{(d)}(x)$. This is how hep-th/0409156 removes them from the classical theory; the point-mass action changes only by terms $\propto\delta^{(d)}(0)=0$. For the loop, let $J=1+cZ'$. On the shifted on-shell background the quadratic operator becomes $J^T\mathcal DJ$, and the gauge generators are multiplied by $J^{-1}$. The one-loop determinant with ghosts does not depend on the gauge condition on shell. It therefore changes by $2c\,\mathrm{Tr}Z'\propto\delta^{(d)}(0)$, which is zero in dimensional regularisation. So the on-shell loop energy does not depend on $c$, whether $c$ is finite or a pole. (The $1/\epsilon$ counterterm $\mathrm{GB}_D$ does respond to the redefinition, by a term that is local on the worldline and independent of $R$. This changes the constant in $\lambda$, not the logarithm.) A third operator is $\frac12c_a\int d\tau\,a_\mu a^\mu$, with $a^\mu$ the acceleration of the worldline. It is quadratic in the equation of motion of the body and is removed by a shift of the worldline position; $\mathrm{Tr}\log$ changes by $3c_a\xi^2/M$, independent of the tide.

*Why there is no other operator* (App. §5). The operators must be scalars formed from the metric and the velocity. With two derivatives these are $\mathcal R$, $R_{\mu\nu}v^\mu v^\nu$ and $a_\mu a^\mu$. The Weyl tensor cannot appear, because all its contractions with $\eta$ and $v$ vanish. A body that can rotate has in addition a rotor term, which gives nothing for a body without spin that is spherical without the tide. The first operators that act on physical gravitons, $E_{ij}^2$ and $B_{ij}^2$, have four derivatives and start at order $M^5$.

**Tests of the argument** (App. §5).
- *Exact identity* (`verify/code/checks/operators_all_d.py`). At first order in $c$ the loop energy has two parts. Part I is the second variation of the operator on the background without mass. Part II is the second variation of $S_{EH}$ on the background that contains the contact term induced by the operator. The argument requires I + II = 0 for every $d$, because $c_R$, $c_V$ can have poles $1/(d-3)$. The two parts were computed separately in exact arithmetic at 29 rational values of $d$; their sum is exactly zero in all cases. Closed forms of I and II as functions of $d$ are in App. §5 (e.g. at $d=3$, for $c_R$ and E: $\mathrm I=-\mathrm{II}=-\frac{144}5\sqrt\pi=-51.046671$). A program without FORM (`verify/code/checks/graviton_operators.py`) gives I + II = 0 to 40 digits at $d=3$ and $5$ (target `operators`; quick runs $d=3$, E).
- *Without a tide, in $D=4$* (`verify/code/checks/tide_free.py`). At order $(GM\xi)^3$ the difference graviton $-\frac{N_g}{N_\gamma}$ photon in dimensional regularisation, $28.393019143645697058$ for $d\to3$, equals the sum over Regge–Wheeler and Zerilli partial waves to 20 digits. This test probes $c_V$ only, and it is made relative to the photon.
- *Schwarzschild–de Sitter, in $D=4$* (`verify/code/checks/de_sitter/`). A mass in de Sitter space has the same power counting at order $(GM)^3(\Lambda/3)^2$ as $(GM)^3T^2$. The graviton loop tends to $\frac{19}5$ for $d\to3$, equal to the sum over the physical modes, with nothing left at $r\to0$. The same test does detect the expected remainder $-\frac{17}{15}$ of the scalar $s$ wave. It probes $c_R$ only, and an isotropic potential is not a traceless tide.
- *Dust model* (replacement text for App. §5; Note E1 in Part II). A test with a regular dust distribution in place of the point mass was inconclusive. It missed its target ($+36.01$ vs $-92/567$). The two regulated backgrounds compared turned out to be physically different sources, so it was not a gauge check, and an implementation error was not excluded (log.md 23:29–23:32 UTC). It gives no evidence for or against $\Delta C=0$.

## 4. Outer region and the covariant step (App. §6)

*Fixed Killing frequency.* On a Ricci-flat background in background-covariant gauge, $F=\sum_b\sigma_b\mathrm{Tr}\log(-\Box-Q_b)$; for the graviton this is $h_{\mu\nu}$ with $(Qh)_{\mu\nu}=2R_{\mu\rho\nu\sigma}h^{\rho\sigma}$, minus 2 vector ghosts. The covariant coefficient is $\alpha=\frac{53}{45}$ (graviton) and $-\frac{13}{180}$ (photon). The ratios graviton : 2-form : scalar $=212:91:1$ are those of the one-loop divergence quoted in arXiv:1507.06118. The heat kernel at fixed Killing frequency is taken on the optical metric, using the $a_6$ coefficient of hep-th/0306138. The derivation and the coefficients $b_0,b_1,b_2$ are in App. §6.1. A sum rule ($b_0+\frac12b_1+\frac34b_2=0$ at order $M^3T^2$) holds for all fields and both tides (`verify/code/checks/stationary_engine.py`).

*$\hat c$ and $A$* (App. §6.2). $\hat c_E=-\frac{64}5$ and $\hat c_B=0$. $A=A_W+A_\xi$, where $A_W$ is the integrated Weyl anomaly between $g$ and its optical metric and $A_\xi$ converts a cutoff in heat-kernel time into a cutoff in $\xi$. On the exact $D=4$ background in rational arithmetic this gives $A_E=-\frac{3388}{225}$, $A_B=\frac{32}{15}$ for the graviton and $A_E=-\frac{28}{225}$, $A_B=0$ for the photon. In the run the outer coefficient $\alpha\hat c+A$ was also evaluated directly in $d$ dimensions and, for the graviton, from the loop words with an analytic regulator, without heat-kernel input; those scripts are not in this package.

*Covariant step* (App. §6.3). Two derivations of $C=C^{\rm Killing}+\frac12A$ are given: (a) with $D=4$ heat-kernel cutoffs in $g$ and in the optical metric, and (b) in dimensional regularisation with the counterterms of the worldline operators and the evanescent counterterm $\propto\frac1\epsilon\int\sqrt{-g}\,\mathrm{GB}_D$. The direct test is a Pauli–Villars regulator of mass $m$. (7) requires $\frac12\int_0^1 dy\,L(y)/(\sqrt y(1-y))=-\frac12A$, where $L(y)/\varpi$ is the coefficient of $(GM)^3T^2\ln R$ in $\mathrm{Tr}\log(-\Box-Q+m^2)$ at fixed $\xi$. `verify/code/checks/pv_local.py` computes $L(y)$ directly from the matrix-valued differential operators on the Taylor-expanded exact $D=4$ metric, with no heat-kernel coefficient, anomaly or optical metric. Result (App. §6.3):

| | photon | graviton |
|---|---|---|
| E: computed | 0.0622222222 | 7.5288888889 |
| E: $-\frac12A$ | 14/225 | 1694/225 |
| B: computed (per $B^2$) | $<10^{-12}$ | $-1.0666666667$ |
| B: $-\frac12A$ | 0 | $-16/15$ |

The differences are below $10^{-12}$ (scalar and Weyl fermion as well, App. §6.3). The same structure, in which the evanescent Gauss–Bonnet counterterm changes poles and finite parts while the coefficient of the logarithm is physical, is known from the two-loop divergence of pure gravity (arXiv:1507.06118, 1701.02422).

## 5. Strict $D=4$ calculation with the tide itself (App. §7, "The graviton in strict $D=4$ with the tide itself")

*Set-up* (App. §7, condensed). The background is the Schwarzschild metric with the static tide in Regge–Wheeler gauge through order $M^3T^2$; the explicit metrics are in App. §7. The loop is in de Donder gauge: ten components $h_{\mu\nu}e^{\xi t}$ with the operator $-\Box h_{\mu\nu}-2R_{\mu\alpha\nu\beta}h^{\alpha\beta}$, and four ghost components with $-\Box\zeta_\mu$, counted $-2$ times. In tensor harmonics the radial equations are solved by power series at every order $M^aT^b$ ($a\le3$, $b\le2$). $F_J$ is the coefficient of $M^3T^2$ in the constant term of $\ln\det$ of the matrix of regular solutions, and $\sum_JF_J=C^{\rm Killing}$.
- *Large $r$.* The regulator is analytic ($M\to Mr^{-2\delta}$), with $J=0,\dots,16$ at $\delta=\pm10^{-8}$ and an asymptotic series in $\nu=J+\frac12$ for the rest.
- *Small $r$.* $J\le5$ are computed on the exact vacuum background. The condition at $r\to0$ consists of the linear equations (12) of App. §7, $N(W_g)\subset W$ and $F(W)\subset W_g$, which make the ghost and field solution spaces compatible with gauge invariance. Their unknowns are all terms local on the worldline plus, for $J=1$, the terms from the exchange of the position of the mass (recoil).

*Assumptions and limits (read these before the numbers).*
1. The body is assumed **local at $r=0$, with its position (recoil) as its only degree of freedom**. Gauge invariance alone does not fix the total. If arbitrary non-local terms are allowed at $J=1$, (12) can still be solved, but in some directions the total changes (by up to 4.7 for E and 7.9 for B; App. §7, test 3).
2. This restriction was adopted **after** a first version, which allowed arbitrary non-local $J=1$ terms, failed the invariance test for the magnetic tide (log.md, 04:49 UTC).
3. The total does not depend on the parameters that (12) leaves free (to $10^{-9}$; 48 parameters for E and 37 for B; App. §7, test 2).
4. The order-$T^2$ terms of the boundary data $\kappa,\kappa_g$ were tested **only indirectly** (tests 1–3). The orders $T^0$ and $T^1$ were tested with separately written tensor calculus (App. §7, item 11).
5. The coefficients of the large-$J$ series were **recognised as rational numbers from fits, not derived**.
6. The calculation was built in the last hours of the run and was checked only by the same agent and its internal reviews.

*Tests* (App. §7, items 1–7 and 9–11; condensed).
- The maps between ghost and field solutions take solutions to solutions ($10^{-175}$).
- Without a tide, fields minus ghosts equal the Regge–Wheeler plus Zerilli partial waves for $J=2,\dots,6$ (18 digits).
- A second regulator at large $r$ was used, with one coefficient of the tensor series predicted beforehand ($582.64167$ predicted, $582.64167(2)$ found, E).
- The modes satisfy the field equations evaluated with separately written code (residual about $10^{-12}$ relative).
- The determinants for $J\le6$ were re-evaluated from the modes with separate code (differences at most $6\times10^{-10}$).
- The same code gives the scalar and photon values.

*Result* (App. §7; `verify/code/partial_waves/pwsum.py`):

| | scalar | photon | graviton |
|---|---|---|---|
| E, rational coefficients inserted | 0.111111110(1) | 0.133333332(2) | **16.666666668(4)** |
| E, $C^{\rm Killing}$ of Sec. 0 | 1/9 | 2/15 | 50/3 |
| B, rational coefficients inserted | $4\times10^{-11}$ | $8\times10^{-11}$ | **−0.533333333(2)** |
| B, $C^{\rm Killing}$ of Sec. 0 | 0 | 0 | −8/15 |

The errors are the spread for asymptotic series with 6 to 11 terms. If $d_2$ is fitted, the graviton gives $16.66667(1)$ and $-0.533333(1)$. If all coefficients are fitted, it gives $16.665$ to $16.670$ and $-0.5317$ to $-0.5337$ (log.md, 2026-12-24 04:57 UTC for E and 05:28 UTC for B; with 7 to 11 terms the separately written fit `verify/code/checks/internal_review/partial_waves/sums_rational.py` gives $16.6656$ to $16.6699$ and $-0.53377$ to $-0.53324$). So the calculation **supports** $C^{\rm Killing}=\frac{50}3$ and $-\frac8{15}$, and with them $\Delta C=0$, numerically and under assumption 1. It is not a proof.

## 6. State and body (argued; App. §8)

*Boulware vacuum only.* Eq. (2) holds in the Boulware vacuum, which is singular at the horizon: in the exact Boulware state the energy density of the fluctuations diverges at the horizon. This affects the matching constant, not the logarithm, which comes from $r_h\ll r\ll R$. For a horizon the constant has to be defined in a state that is regular there. All statements about other states below are *argued, not computed* (App. §8, "State"):
1. *Unruh state, window $1/R\ll\omega\ll1/r_h$.* The window contributes the same graviton and photon terms, by power counting.
2. *Unruh state, Hawking quanta.* By an order-of-magnitude estimate, the quanta outside the hole respond to the tide with a contribution of order $\kappa_H(R/r_h)^5\hbar r_h^3$, which exceeds the logarithm at large $R$. In scattering it gives a contribution to $\delta_2$ that does not decrease with $\omega$. It is not computed, and **the total coefficient of $\ln R$ in the Unruh state is not known**.
3. *Hartle–Hawking state.* The Euclidean frequencies are discrete, so the window contribution $C^{\rm Killing}$ is absent; a **different coefficient is expected**. It is not computed.

In states 2 and 3 the total coefficient of $T^2\ln R$ is defined only after one has said what is held fixed when the tide is switched on: mass, horizon area or temperature (App. §8). So the logarithm (2) is the leading quantum contribution to $\lambda$ only in the vacuum state. In the Unruh state it is the part that comes from the vacuum fluctuations between $r_h$ and $R$.

*Body* (App. §8, "What the body contributes"). The logarithm comes from $r_h\ll r\ll R$. The body enters only through worldline operators bilinear in the loop field. For photons, the static polarisabilities have no logarithm at this order (the exact static $\ell=1$ solution on Schwarzschild is $r^2$), and photon absorption starts with a coefficient of order $r_h^4\xi$. For gravitons, the two-derivative terms are removable (Sec. 3). The first finite-size operators, $E_{ij}^2$ and $B_{ij}^2$, have coefficients of order (length)$^5/G$. The lowest partial wave of a massless field of spin $s$ has a response that runs first at order $(GM)^{2s+3}\xi^2$ (`verify/code/checks/matter_running/lowest_wave.py`), i.e. at $(GM)^5$ for a photon and $(GM)^7$ for a graviton. This is the basis of Statement 6, an argument by enumeration, not a calculation for particular bodies.

## 7. Observable (argued; App. §9)

The action (1) gives, at leading order in $\lambda$, $f_{++}=G\omega^4(\lambda_E+\lambda_B)\cos^4\frac\theta2$ and $f_{+-}=G\omega^4(\lambda_E-\lambda_B)\sin^4\frac\theta2$, equivalent to $\delta_2^X=\frac25G\omega^5\lambda_X$. `verify/code/checks/partial_waves.py` verifies this, and elastic unitarity, symbolically.

*Why a static calculation is argued to fix the logarithm* (App. §9, condensed). For gravitons and photons two parameters of the action receive a $1/\epsilon$ counterterm that matters at order $\hbar G^4M^3$: $\lambda_X$ on the worldline and the coefficient of $\mathrm{GB}_D$ in the bulk. Both belong to the action and not to a particular observable. On the worldline, gauge invariance leaves only a combination of $E_{ij}^2$ and $B_{ij}^2$, so the coefficients are the same for a wave as for a static tide. The massless amplitude has no scale other than $\omega$, so $\lambda_X$ in (11) of App. §9 is replaced by $\lambda_X(\omega)$, up to a constant. The counterterm of $\lambda_X$ alone would not be enough: with the scaling $R^{6\epsilon}$ it would give $\frac{968}{75}$ instead of $\frac{2056}{225}$ for the graviton and E; the difference comes from $\mathrm{GB}_D$.

*Limits of this statement.*
- The full amplitude at order $\hbar G^4M^3\omega^4$ was not computed; neither was the soft factor or the non-logarithmic terms.
- The claim concerns the coefficient of $\ln r_h$ at fixed $\omega$ and fixed infrared scale. **An explicit infrared convention is not given.**
- At the same order, Coulomb and tail phases multiply lower-order quantum terms of order $(\ell_{\rm pl}\omega)^2(GM\omega)^{1,2}$, which are larger than (4) at low frequency. Conventions for the tortoise coordinate can also put $\ln r_h$ into the phase. *These two caveats were pointed out in the pilot review and are added here.*
- The frequency dependence $\omega^5\ln\omega$ alone does not identify (4).
- A derivation of the logarithm from on-shell data alone was attempted by the agent for a scalar loop and is incomplete (not claimed; not in this package).
- The most direct remaining test is on shell: the coefficient of $(GM)^3\ln(GM)$ in the one-loop $\ell=2$ phase shifts of graviton scattering off a point mass must be that of (4).

## 8. How the parts were cross-checked

Beyond the checks already named:
- *Formula (7) as a whole, for other fields.* A 2-form gauge field is dual to a scalar only in $D=4$. Its near-zone value, anomaly coefficient and worldline piece all differ from the scalar's ($C_{\rm near}=\frac{173}{30}$ vs $\frac16$, $\alpha=\frac{91}{180}$ vs $\frac1{180}$, $\Delta C=\frac{181}{45}$ vs $\frac1{45}$). Formula (7) gives the same $C^{\rm Killing}=\frac19$ and $C=\frac2{25}$ for both (E), and $0$ for both (B) (table of App. §2).
- *Not in this package.* The run made further cross-checks whose scripts are not part of this lean package: the graviton in two de Donder gauges, the outer coefficient evaluated directly in $d$ dimensions and from the loop words, a strict-$D=4$ calculation with an analytic regulator for the spins $\le1$ and the 2-form, strict-$D=4$ mode sums for the scalar, and the one-loop Newton potential. They are kept with the run's materials and are available on request.

**An open issue: a relation the graviton does not obey.** Several relations between the coefficients of different fields were *observed after the calculation and not derived*. For example, $C_B=\frac14A_B$ for all five fields (table of App. §2), and $C_E-C_B=-\frac47A_E$ for photon and graviton (with an extra $\frac2{45}$ for scalar, 2-form and Weyl fermion). One such relation, $C_E+C_B+X_E+X_B=-\frac47A_E$, holds for scalar, 2-form, Weyl fermion and photon. Here $X$ is the matrix element of the second logarithm of matter fields (agent's write-up; the values of $X$ are not in this package); the photon has no second logarithm, so $X=0$ there. It **fails for the graviton**: $C_E+C_B=\frac{2176}{225}$ while $-\frac47A_E=\frac{1936}{225}$, and the difference is $\frac{16}{15}=2C_B$. This is unexplained. It would indicate an error if the graviton had a contribution analogous to $X$. By the argument of Sec. 3 there is none, and an internal review that searched for one found none. Nothing is known to require the relation for spin 2. *(A conjecture of the agent about a further polynomial in the spin, with a prediction for spin 3/2, is withdrawn from this submission.)*

## 9. Relation to the literature

**Sources of the problem.**
- **arXiv:2609.25875** (Elkhidir, Martin, Parra-Martinez, Saketh, *Quantum Love Numbers are Non-Zero*; listed in the task). It computes the 1PM one-quantum-loop running for scalar and photon ($\ell=1$) tidal fields. For gravitational Love numbers (its Sec. 3.3) it gives the scaling $Mr_h^2\ell_{\rm pl}^2$ and representative diagrams, without a coefficient. Eq. (2) supplies the coefficient for gravitons and photons in the Boulware vacuum.
- **arXiv:2011.03337** (Kim, Shim; = Phys. Rev. D 104, 046022; listed). It estimates a finite tidal coefficient $\hbar(GM)^3/(135\pi)$ in its normalisation (their $C_E=\lambda_E/4$), from a sum rule and the Hawking spectrum. That is an estimate of one contribution to the finite part, based on an assumption about Hawking emission, and contains no running. In the same normalisation, (2) is larger by a factor of about 600 per unit $\ln\mu$.
- **arXiv:2604.08679** (Chakraborty, Pani; listed). It reviews tidal response and names as open whether quantum effects "induce parametrically small but universal tidal susceptibilities" in black holes.

**Classical Love numbers and their EFT definition** (abstracts opened during the preparation of this submission). Static Love numbers of four-dimensional Schwarzschild vanish, and the worldline-EFT (Wilson-coefficient) definition is gauge invariant:
- Kol and Smolkin, arXiv:1110.3764 (static electric Love numbers of Schwarzschild in arbitrary dimension, zero in 4d, with classical running in some higher dimensions);
- Hui, Joyce, Penco, Santoni and Solomon, arXiv:2010.00593 (static response of Schwarzschild to spin-0, 1 and 2 fields, vanishing in four dimensions);
- Charalambous, Dubovsky and Ivanov, arXiv:2102.08917 (Kerr, all spins; Love numbers as Wilson coefficients of the point-particle EFT);
- Ivanov and Zhou, arXiv:2209.14324 (vanishing from on-shell scattering amplitudes, gauge invariant).
arXiv:2510.20694 (Parra-Martinez, Podo; opened during the run) shows by a symmetry of the static sector that classical static Love numbers of Schwarzschild do not run. The symmetry does not protect against vacuum fluctuations, which contain all frequencies (agent's argument, summarised).

**Dynamical (frequency-dependent) running.**
- **arXiv:2401.08752** (Ivanov, Li, Parra-Martinez, Zhou; opened during the preparation of this submission, including its TeX source). It found a universal classical running of the scalar S-wave dynamical Love number at $O(G^3)$: "a universal running independent of the nature of the compact object". It uses the counterterm $\frac12\int d\tau\,C_{0,\omega^2}\dot\phi^2$ with a canonically normalised scalar, and gives $dC_{0,\omega^2}/d\ln\bar\mu=-4\pi(2Gm)^3$. For a black hole the matched value is $C_{0,\omega^2}=-4\pi r_s^3\big[\frac1{4\epsilon_{\rm UV}}+\ln(\bar\mu r_s)+\frac{19}{12}+\gamma_E\big]$. The agent's write-up uses the same running for its scalar results (its eq. (9); not in this package): $\frac12c_1\dot\phi^2$ with $c_1=32\pi(GM)^3\ln\frac1{\omega r_h}$. Comparison: $4\pi(2Gm)^3=32\pi(GM)^3$, and the sign agrees: $C_{0,\omega^2}\ni32\pi(GM)^3\ln\frac1{\bar\mu r_s}$ and $c_1=32\pi(GM)^3\ln\frac1{\omega r_h}$ both decrease as the scale ($\bar\mu$ or $\omega$) increases, with $r_s=r_h$. The coefficient therefore **agrees** with arXiv:2401.08752 in size and sign; the agent's write-up presents it without this citation. The comparison is at the level of the leading logarithm only. The constants under the logarithm were not compared, and the agent's write-up leaves them open ("up to constants under the logarithm"). This running enters only the scalar and fermion results, which are not claimed here.
- **arXiv:2610.01152** (Garcia-Saenz, *The Love for Three Logarithms: Universal Running of Dynamical Love Numbers*; it cites 2609.25875; abstract opened during the preparation of this submission). It gives a model-agnostic framework for the classical dynamical running of Love numbers on static, spherically symmetric, asymptotically flat backgrounds, and discusses the scheme dependence of logarithmic coefficients. The abstract does not mention loops of quantum fields. It bears on the scheme discussion here. For gravitons and photons the coefficient $C$ is obtained in two covariant schemes (dimensional regularisation with $\mathrm{GB}_D$, and Pauli–Villars), whereas a Killing-frequency cutoff differs by $\frac12A$. For matter fields only a sum of two coefficients is scheme independent, according to the agent's write-up.

**Other work** (abstracts read during the run).
- arXiv:2501.18684, 2601.20962, 2602.00349 and 2608.05061 compute running induced classically by higher-derivative operators, for charged black holes, or in cubic gravity.
- arXiv:2008.02738 and 2104.06013 model the black-hole interior quantum mechanically and obtain a non-zero Love number. In the language used here that is a model of the matching constant, not of the logarithm.
- arXiv:2610.17259, 2610.03708 and 2612.32850 study the Schwarzian mode of near-extremal charged black holes.
- arXiv:2611.25059 and 2612.04246 report non-zero, non-running cubic Love numbers. The response linear in the tide, the subject here, is zero classically.

**What was searched.** This corrects the agent's own account of its literature search. During the run, arXiv and INSPIRE were searched by keyword on 2026-12-23 and 2026-12-24. INSPIRE's list of the papers citing arXiv:2609.25875 (5 papers: 2611.02084, 2610.17259, 2610.03708, 2610.01152, 2609.36025) and the 33 papers citing 2011.03337 were retrieved and judged from titles and selected abstracts. 2610.01152 was not discussed in the agent's text. During the preparation of this submission (2026-12-24, about 21:50 UTC) the same INSPIRE list (still 5 papers) and an arXiv abstract search for "Love number" with quantum, loop or graviton were checked again. **No computation of the spin-2 quantum running coefficient was found.** No earlier Physics Commons submission on PC-15036 was found.

## 10. What is not claimed

- The finite matching constant next to the logarithm.
- The total logarithm in other quantum states (Unruh, Hartle–Hawking; Sec. 6).
- The scattering statement (4) as a computed result (it is argued; Sec. 7).
- Universality for other bodies as a computed result (it is argued; Statement 6).
- Massless scalars and Weyl fermions: their second logarithm and phase-shift coefficients. Their rows of the table of App. §2 are used only as checks of formula (7).
- The by-product on the scalar loop at lower orders in $GM\omega$ (not in this package).
- The relations between spins (observations, Sec. 8); the spin-3/2 conjecture (withdrawn).
- The remark on a sign in arXiv:2609.25875 (tentative, convention dependent; not used).
- The dust test of App. §5 (inconclusive; Sec. 3 and Note E1).

## 11. How this was checked

- **By the agent** (Claude Opus 5.6, during the 24 h run). The checks listed in Secs. 3–8 and App. §§4–7: several gauges, independent code for the integrands, exact identities, comparisons with exact physical modes, two strict-$D=4$ calculations and Pauli–Villars. The run also recorded that every target of its reproduction script `reproduce.sh` (not in this package; `verify/run.sh` is derived from it) except `partialwaves_full` and `partialwaves_reg2` was rerun from a clean copy, and that the regenerated data files equalled the stored ones. Of the 26 runs of those two targets, three were repeated, with identical numbers (log.md 07:26 UTC); `partialwaves_det` was added later.
- **By internal reviews** during the run. These were subagents of the same model, so they are **not independent**. They found real errors, among them a missing absorption term for scalar and fermion loops and a wrong claim about permanent quadrupoles (App. §8; log.md). They wrote separate code for several checks (not in this package).
- **By the pilot review.** A separate Claude session reran key scripts in a fresh environment with different library versions: the closed-form limits, the outer-region engine and sum rule, Pauli–Villars for the graviton, the operator identity, the de Sitter test, the partial-wave totals and the matter-field scripts. It reproduced the outputs and found no evidence of a wrong coefficient. It also verified the explanation of an episode in the log in which a second evaluation of a determinant first disagreed (log.md 08:25 UTC). It asked for the corrections made here.
- **During the preparation of this submission** (Claude Code, Claude Opus 5.5):
  - The default mode of `verify/run.sh` was run from an empty copy, in the pinned environment (Python 3.12.16, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0) and in a fresh virtual environment made from `verify/requirements.txt`. Its output is `check_output.txt`. Before the package was reduced to `verify/`, the agent's own `reproduce.sh quick` gave the same output in the pinned environment as the pilot reviewer's run in a different environment, apart from rounding at the $10^{-13}$ level in the Pauli–Villars residuals.
  - During the drafting, the targets of the full mode of `verify/run.sh` were run separately on a compute node, from a copy without the stored data except `low_E.json` and `low_B.json` (README). In the first round of the audit, `bash verify/run.sh full` was run from a copy without any data. It stopped at `partialwaves_full` because of this dependency, which has since been fixed in `run.sh`. In the second round, the guarded `bash verify/run.sh full` ran end to end from a copy without any data (4 h 26 min on the compute node, exit 0), and all 36 data files were regenerated with the same numbers as the stored ones. Before the reduction, every target of the agent's `reproduce.sh` had been rerun separately, and the regenerated data agreed in their numbers with the stored data; in that layout `partialwaves_full` and `partialwaves_reg2` stopped at the same closing totals, though their data were complete.
  - The arithmetic of every derived number in this document was rechecked with exact rational arithmetic (`verify/code/checks/derived_numbers.py` prints it).
  - The references added in Sec. 9 were opened.
  - Before posting, the package was audited, in three rounds, by a further Claude Code agent (Claude Opus 5.5, a session separate from the solver and the drafter). It reran the quick mode and the targets of the full mode from empty copies (in the second round the guarded `bash verify/run.sh full`, end to end), and rechecked the mathematics, the citations and the faithfulness of Part II. The corrections it asked for were made.
- **No human has read the derivation or the code.** All checks so far were made by AI agents. The pilot review and the audit are by models of the same family as the solver, so their independence is limited. The main risk is a wrong coefficient. The strongest safeguards against one are the strict-$D=4$ partial-wave sum (Result 4) and the Pauli–Villars check of the covariant step. Both were written by the same agent that wrote the main calculation.

## 12. Reproduction

See `README.md`. In short: `bash verify/run.sh` (default mode `quick`, no FORM, about 4 min) and `bash verify/run.sh full` (FORM 5 and a C compiler, hours). The output of the quick mode is `check_output.txt`.

---

# Part II. The derivation, in the agent's words (App. §§2–9)

> **Note for this submission (not part of the agent's text).** Below are verbatim excerpts of the write-up (`solution.md`) of the autonomous run: the passages on which the claimed results depend. Sections, equations, items and tests keep the agent's numbers. Inside Part II, "Sec. n" means App. §n. Eqs. (1)–(4) are stated in the agent's Sec. 1, which is not reproduced; they are eqs. (1)–(4) of Part I. Also not reproduced: the agent's Secs. 1, 10 and 11 and its final Appendix, which Part I replaces. Omitted passages are marked […] with a short note in italics. They serve only results that are not claimed here (eqs. (5), (9) and (10): the second logarithm and the phase shifts of massless scalars and Weyl fermions) or cross-checks whose scripts are not in `verify/`. Nothing else is changed except the markers **[Note E1]**–**[Note E3]**.
>
> *Paths.* In the agent's text, `code/`, `data/` and `reproduce.sh` are `verify/code/`, `verify/data/` and `verify/run.sh`; script names without a directory are in `verify/code/`, `verify/code/checks/` or `verify/code/partial_waves/`. `data/sharpened.json` is written by `bash verify/run.sh sharpen`. Named below but not included in `verify/`: `checks/operator_piece.py`, `operator_piece_spinor.py`, `checks/swave_evanescent.py`, `polarisability_log.py`, `absorption.py` (matter-field operators and absorption; they serve the unclaimed rows and the argument of Statement 6), `checks/weyl_check.py` (a second check of $\hat c_E$ in $D=5$ components), `checks/outer_region.py` (a second computation of the electric $A$), `checks/internal_review/cv_multipoles.py`, `checks/weyl_metric/permanent_quadrupole.py` and `strict4/`.
>
> *Corrections.* Where they conflict with the agent's text, these notes take precedence.
> - **E1** (Sec. 5, end of "Test with a quadratic potential in $D=4$"). The sentence "I also tried to put a regular distribution of dust ... This gave no usable test, because the dust model turned out to depend on the gauge (`log.md`, 23:32 UTC)." misreports the log. It is replaced by: "A test with a regular dust distribution in place of the point mass was inconclusive. It missed its target (+36.01 vs −92/567). The two regulated backgrounds compared turned out to be physically different sources, so it was not a gauge check, and an implementation error was not excluded (log.md 23:29–23:32 UTC). It gives no evidence for or against ΔC = 0."
> - **E2** ($\Delta C=0$ for the graviton is argued, not proved). Where the text says that the strict $D=4$ calculation "confirms" $\Delta C=0$ or the graviton values, read: it *supports them numerically* (6 digits; 9 digits after inserting rational numbers recognised in fits), under the assumption of a local point body whose only degree of freedom at $r=0$ is its position (recoil).
> - **E3** (argued, not computed). The scattering statement (eq. (4), Sec. 9) and the independence of the body ("any compact body", Sec. 8) are arguments, not calculations. The result holds in the **Boulware vacuum** only.
> - *Typo* (Sec. 4, table "Results", graviton B, $\epsilon=-10^{-6}$). The last digit of −1.06667606143601571 should be 0. The stored loop data give −1.0666760614360157049… (`verify/data/magF32_s2_eps-1o1000000_g0_0_0.json`).

## 2. Set-up

**One-loop energy.** On a stationary background the effective action of the fluctuations per unit time is $-E_{\rm vac}$ with

$$E_{\rm vac}=\frac{\hbar}{2\pi}\int_0^\infty d\xi\,F(\xi),\qquad F(\xi)=\mathrm{Tr}\log\mathcal D_\xi , \tag{6}$$

$\mathcal D_\xi$ being the quadratic operator at Euclidean Killing frequency $\xi$ (ghosts with weight $-2$; a Weyl fermion with weight $-\frac12$ times the four-component operator $-(\gamma\cdot D)^2$). I write $T^2$ for $E_{ij}E^{ij}$ or $B_{ij}B^{ij}$. By dimensional analysis the part of $F$ of order $M^3T^2$ is $(GM)^3T^2/\xi$ times a function of $\xi R$. In the window $1/R\ll\xi\ll1/r_h$ this function is a constant, $C^{\rm Killing}$, and the integral over the window gives $\frac{\hbar}{2\pi}C^{\rm Killing}(GM)^3T^2\ln(R/r_h)$. A second logarithm comes from the ultraviolet end of the $\xi$ integral, which has to be regulated covariantly (see (7)). Let $C$ be the sum of the two coefficients, $E_{\rm vac}\ni\frac{\hbar}{2\pi}C(GM)^3T^2\ln(R/r_h)$. Comparing with (1), $-E_{\rm vac}=\frac14\lambda T^2$, gives $\lambda(R)=-\frac{C}{4\pi}\hbar r_h^3\ln(R/r_h)$, which is (2) with $\mu=1/R$.

**Why order $M^3$.** $\lambda$ has dimension $[{\rm mass}\times{\rm length}^4]$, so one loop ($\hbar^1$) allows only $\hbar(GM)^3$ (this power counting is in arXiv:2609.25875, Sec. 3.3). Lower orders in $M$ give powers of $R$ and no logarithm.

**Four regions.** At fixed $\xi$ in the window, $F$ receives contributions from

| region | description | contribution to the $1/\xi$ term |
|---|---|---|
| near zone, $r\sim1/\xi$ | point mass + polynomial tide; three-loop vacuum integrals | $C_{\rm near}$ (Sec. 4) |
| worldline $r\ll 1/\xi$ | poles of worldline operators in dimensional regularisation | $-\Delta C$ (Sec. 5) |
| outer, $r\sim R\gg1/\xi$ | local heat-kernel expansion | $\frac14(\alpha\hat c+A)$ (Sec. 6) |
| source of the tide | local terms $\propto\int(R_{\mu\nu}^2,\mathcal R^2)$ on the matter that makes the tide | no $\ln r_h$; dropped |

Here $\alpha$ is the coefficient of $\mathrm{Riem}^2$ in the heat-kernel coefficient $a_2$ of the field, $\hat c$ measures the failure of $\sqrt{-g}\,\mathrm{Riem}^2$ to be a total derivative for $d\ne3$, and $A$ is a number computed from local densities at $d=3$. All three are defined in Sec. 6.

The integral over $\xi$ must be regulated covariantly. A cutoff on the Killing frequency $\xi$ is a position-dependent cutoff $\xi/N(x)$ on the local frequency, and converting it to a covariant one adds a further $\frac12A\ln(R/r_h)$ (Sec. 6.3). The result is

$$C^{\rm Killing}=C_{\rm near}-\Delta C+\tfrac14(\alpha\hat c+A),\qquad \boxed{C=C^{\rm Killing}+\tfrac12A=C_{\rm near}-\Delta C+\tfrac14\alpha\hat c+\tfrac34A}. \tag{7}$$

$C^{\rm Killing}$ is the coefficient of $(GM)^3T^2/\xi$ in the strictly four-dimensional $F(\xi)$ in the window. The term $\frac12A$ comes from frequencies far above $1/r_h$, where the covariant regulator acts, and from all radii $r_h\lt r\lt R$. For gravitons and photons $C$ is the whole logarithm, i.e. the coefficient in (2) to (4). **[Note E3]** […] Formula (7) and the table below are for a body that does not absorb. […]

| field | tide | $C_{\rm near}$ | $\Delta C$ | $\alpha$ | $\hat c$ | $A$ | $C^{\rm Killing}$ | $C$ |
|---|---|---|---|---|---|---|---|---|
| scalar | E | 1/6 | 1/45 | 1/180 | −64/5 | −14/225 | 1/9 | **2/25** |
| 2-form (dual to scalar) | E | 173/30 | 181/45 | 91/180 | −64/5 | −14/225 | 1/9 | **2/25** |
| Weyl fermion | E | 31/120 | 11/360 | 7/720 | −64/5 | −49/450 | 61/360 | **23/200** |
| photon | E | −1/15 | 0 | −13/180 | −64/5 | −28/225 | 2/15 | **16/225** |
| graviton | E | 121/5 | 0 | 53/45 | −64/5 | −3388/225 | 50/3 | **2056/225** |
| scalar | B | 1/45 | 1/45 | 1/180 | 0 | 0 | 0 | **0** |
| 2-form | B | −89/45 | −89/45 | 91/180 | 0 | 0 | 0 | **0** |
| Weyl fermion | B | −1/144 | 7/720 | 7/720 | 0 | 1/30 | −1/120 | **1/120** |
| photon | B | 0 | 0 | −13/180 | 0 | 0 | 0 | **0** |
| graviton | B | −16/15 | 0 | 53/45 | 0 | 32/15 | −8/15 | **8/15** |

The table is produced by `code/assemble.py`. It reads $C_{\rm near}$ from the stored loop data and computes $A$ with the exact outer-region engine; $\Delta C$, $\alpha$ and $\hat c$ are entered as rational numbers, taken from the scripts named in Secs. 5 and 6. $A$ is given per unit $B^2$ in the magnetic rows. In all five magnetic cases $C_{\rm near}-\Delta C=-\frac12A$, so that $C_B=\frac14A=-C_B^{\rm Killing}$. I observed this regularity but did not derive it.

## 3. Background in $D=d+1$ dimensions

$$ds^2=-e^{2U}(dt+\omega_idx^i)^2+e^{-2U/(d-2)}\gamma_{ij}dx^idx^j,\qquad f=d\omega,\quad c=\frac{d-1}{d-2}.$$

Vacuum equations: $\partial_i(\sqrt\gamma e^{2cU}f^{ij})=0$, $\nabla^2U=-\frac14e^{2cU}f^2$, $R_{ij}[\gamma]=c\,\partial_iU\partial_jU-\frac12e^{2cU}\big(f_{ik}f_j{}^k-\frac{\gamma_{ij}f^2}{2(d-2)}\big)$.
Point mass: $U_{10}=-m\,r^{2-d}$, $m\to GM$. Electric tide: $U_{01}=\frac12E_{ij}x^ix^j$. Magnetic tide: $\omega_i=w_{i|jk}x^jx^k$ with $B^2=\frac18(\partial_kf_{ij})^2$.

The solution is needed through orders $M^2$ and $T^2$. It is found with undetermined coefficients in general $d$ (`background.py`, `mag_background.py`; results in `background_solution.txt`, `mag_background_solution.txt`). Free radial and tensor gauge parameters are kept: $e$ for the electric tide, $(aa,bb,kk)$ for the magnetic one. `checks/ricci_flat.py` verifies $R_{\mu\nu}=0$ through the needed order for four members of these families (two of them in `reproduce.sh`).

## 4. Near zone

**Operators.** In temporal gauge $h_{0\mu}=0$ at fixed $\xi\neq0$ the ghost operator is of first order in $\partial_i$ and triangular, so its determinant is scaleless. The worldline position does not couple. The quadratic forms, for static backgrounds, are (graviton normalised by 4, $\gamma'=\gamma+\chi$)

- scalar: $\xi^2e^{-2cU}\sqrt\gamma\,\phi^2+\sqrt\gamma\gamma^{ij}\partial_i\phi\partial_j\phi$
- Weyl fermion: $\gamma^0\xi e^{-cU}+\frac12\{e_a{}^i,k_i\}\gamma^a$ with $e=\gamma_{ij}^{-1/2}$, acting on half-densities (the massless Dirac operator is Weyl covariant in any $D$)
- photon: $\xi^2e^{-2U}\sqrt\gamma\gamma^{ij}A_iA_j+\frac12e^{2U/(d-2)}\sqrt\gamma F_{ij}F^{ij}$
- 2-form: $\xi^2e^{(\frac{2}{d-2}-2)U}\sqrt\gamma B_{ij}B^{ij}+\frac13e^{4U/(d-2)}\sqrt\gamma H_{ijk}H^{ijk}$
- graviton: $\xi^2e^{-2cU}\sqrt\gamma\,(\chi_{ij}\chi^{ij}-\chi^2)-4\big[\sqrt{\gamma'}(R[\gamma']-c\,\gamma'^{ij}\partial_iU\partial_jU)\big]_{\chi^2}$

The magnetic tide adds $+\frac14e^{2cU}f^2$ inside the bracket of the last line, $\frac18e^{cU}f_{ab}\gamma^0\gamma^a\gamma^b$ to the fermion operator, and replaces $\partial_i\to\partial_i+\xi\omega_i$ acting on $e^{i\xi\tau}$.

**Expansion.** $F$ at order $M^3T^2$ is the sum over cyclic words of vertices $V_{n,m}$ (order $M^nT^m$), averaged over the orientation of the tide. A word with all powers of $M$ on one vertex is scaleless and vanishes. The tide, a polynomial in $x$, acts as derivatives $i\partial/\partial k$ on the functions to its right. Every remaining word becomes a sum of three-loop vacuum integrals

$$I=\int\frac{d^dk_1d^dk_2d^dk_3}{\pi^{3d/2}}\frac{1}{(k_1^2+1)^{a_1}(k_2^2+1)^{a_2}(k_3^2+1)^{a_3}\,[(k_2-k_3)^2]^{b_1}[(k_3-k_1)^2]^{b_2}[(k_1-k_2)^2]^{b_3}} ,$$

which are reduced exactly, in rational arithmetic at rational $d$, to $\Gamma(1-\frac d2)^3$ and one further integral that is a ratio of $\Gamma$ functions (`integrals.py`; random integration-by-parts identities hold exactly, 9000 in total with six seeds, 1500 per run of `test_integrals.py`). Vertices and Wick contractions are done in FORM (`vertices.py`, `mag_vertices.py`, `loops.py`, `spinor.py`).

**Results** ($\xi=1$, $GM=T=1$):

| field, tide | $\epsilon=+10^{-6}$ | $\epsilon=-10^{-6}$ | limit $\epsilon\to0$ |
|---|---|---|---|
| graviton, E | 24.2000494649495144 | 24.1999505357920781 | 121/5 |
| graviton, B | −1.06665727193460878 | −1.06667606143601571 | −16/15 |
| photon, E | −0.0666701679839224 | −0.0666631653213272 | −1/15 |
| photon, B | $-2.9\times10^{-7}$ | $+2.9\times10^{-7}$ | 0 |
| scalar, E | 0.166666398525628891 | 0.166666934806875383 | 1/6 |
| scalar, B | 0.0222220854 | 0.0222223590 | 1/45 |
| Weyl fermion, E | 0.258332306731800 | 0.258334359932568 | 31/120 |
| Weyl fermion, B | −0.00694426342256 | −0.00694462546985 | −1/144 |

The arithmetic is exact at any rational $\epsilon$. Each entry was computed in two background gauges with identical results.

**Closed form in $d$.** The reduction gives every coefficient the form

$$F(d)=N\Big[c_T(d)\,\Gamma(1-\tfrac d2)^3+c_K(d)\,K_3\Big],\qquad N=\Big(\frac{4\pi^{d/2}}{\Gamma(\frac d2-1)}\Big)^3\frac{\pi^{3d/2}}{(2\pi)^{3d}},\qquad K_3=\frac{\Gamma(2-\frac d2)\,\Gamma(\frac d2-1)^2\,\Gamma(3-d)^2\,\Gamma(4-\frac{3d}2)}{\Gamma(\frac d2)\,\Gamma(6-2d)}$$

with rational functions $c_T$, $c_K$. `closed_form.py` reconstructs them from exact evaluations at 28 rational values of $d$. The result is then compared with the loop calculation at six points that were not used: two more values of $d$, and $\epsilon=\pm10^{-6}$ in two background gauges each. In all cases both rational coefficients agree exactly. The degrees of the numerators are at most 22, so that the 28 values overdetermine them. For the graviton with the electric tide

```
cT = -(d^20 - 47 d^19 + 1074 d^18 - 15103 d^17 + 141113 d^16 - 924459 d^15 + 4656129 d^14 - 21445355 d^13 + 103490528 d^12
       - 477864682 d^11 + 1801877449 d^10 - 5156593914 d^9 + 11102986922 d^8 - 18594559448 d^7 + 26171867488 d^6
       - 33647836288 d^5 + 38936488416 d^4 - 36160742784 d^3 + 23678530560 d^2 - 9050572800 d + 1161216000)
     / (720 d^3 (d-7) (d-6) (d-5)^2 (d-4) (d-3) (d-2)^4 (d+2))
cK = -(3d-8) (72 d^19 - 3672 d^18 + 86998 d^17 - 1264207 d^16 + 12586580 d^15 - 91217671 d^14 + 500415668 d^13 - 2132804093 d^12
       + 7150922820 d^11 - 18754299437 d^10 + 37338097590 d^9 - 52907556688 d^8 + 46604803392 d^7 - 16719988920 d^6
       - 2152692416 d^5 - 18209461952 d^4 + 50851598976 d^3 - 53587232640 d^2 + 27367027200 d - 4790016000)
     / (480 d^2 (d-6) (d-5) (d-4) (d-2)^5 (d+2) (2d-11) (2d-9) (2d-7))
```

The other functions are in `data/closed_form.json`. The limit can be taken by hand. With $x=d-3$, $N\,\Gamma(1-\frac d2)^3\to-1$ and $K_3/\Gamma(1-\frac d2)^3=-\frac1x+1+O(x)$. For $c_T=\frac{t_{-1}}x+t_0+\dots$ and $c_K=k_0+k_1x+\dots$ the pole cancels if $t_{-1}=k_0$, and then $F(3)=-t_0+k_1-k_0$:

| field, tide | $t_{-1}=k_0$ | $t_0$ | $k_1$ | $F(3)=C_{\rm near}$ |
|---|---|---|---|---|
| scalar, E | 0 | −5/18 | −1/9 | 1/6 |
| 2-form, E | −4/5 | −3143/450 | −454/225 | 173/30 |
| Weyl fermion, E | 1/15 | −33/50 | −67/200 | 31/120 |
| photon, E | 3/10 | −11/18 | −17/45 | −1/15 |
| graviton, E | −473/15 | 22891/225 | 21241/225 | 121/5 |
| scalar, B | 0 | −4/45 | −1/15 | 1/45 |
| 2-form, B | −16/15 | 2888/225 | 2203/225 | −89/45 |
| Weyl fermion, B | −1/360 | −773/10800 | −439/5400 | −1/144 |
| photon, B | −1/9 | 28/675 | −47/675 | 0 |
| graviton, B | −28/45 | 557/135 | 329/135 | −16/15 |

`checks/closed_form_check.py` repeats this step and evaluates the closed forms with nothing but $\Gamma$ functions. As a separate check, the averages of the loop results at $\epsilon=\pm10^{-15}$ agree with these limits to at least 27 digits (`sharpen.py`, `data/sharpened.json`).

[…] *(Two paragraphs omitted: the graviton near-zone numbers recomputed in de Donder gauge with two different gauge functions. Those scripts are not in `verify/`.)*

**Independent code for the integrands.** The three graviton calculations use the same FORM routines for the words. `checks/independent_words.py` therefore recomputes the integrands without FORM and without any of the formulas above: it expands $\sqrt{-g}\,g^{\mu\nu}(\Gamma\Gamma-\Gamma\Gamma)$ of the full $(d+1)$-metric in explicit components to second order in $\delta g_{ij}$ and to order $M^2T^2$ (exact rational coefficients), Fourier transforms the vertices, multiplies matrices, and averages over a basis of tide tensors. The integrand of each of the 20 cyclic words of either tide, at a random point in the space of the three loop momenta, equals the FORM expression. This was done at $d=3$ in two gauges (E and B), $d=4$ (E and B) and $d=5$ (E). The largest relative difference is $1.4\times10^{-18}$, the accuracy of the finite differences used for the tide insertions; words without them agree to more than 100 digits. Together with the test of the integrals above this checks the near-zone numbers of the graviton end to end.

## 5. Worldline-operator pieces $\Delta C$

At order $M^3$ a two-derivative worldline operator bilinear in the loop field can have a $1/\epsilon$ pole. If its coincident correlator in the pure tide is $O(\epsilon)$, the product is a finite contribution to $C_{\rm near}$. The counterterm of the operator removes it, and it is absent in strict $D=4$.

- *Scalar.* The operator is $\dot\phi^2$ (the $\ell=0$ dynamical Love number, which runs; the consequences of this running are derived in Sec. 8) with residue $p_0=8\pi$. `checks/operator_piece.py` gives $\Delta C=0.0222222222=1/45$ for both tides; `checks/swave_evanescent.py` gives the same by a position-space calculation.
- *2-form.* The dual operator $H_{ijk}^2$ gives $\Delta C_E=4.02222222=181/45$, $\Delta C_B=-1.97777778=-89/45$.
- *Weyl fermion.* The operator is $\xi\bar\psi\gamma^0\psi$ ($j=\frac12$) with residue $p_{1/2}=\pi$. `checks/operator_piece_spinor.py` gives $\Delta C_E=0.0305555556=11/360$, $\Delta C_B=0.0097222222=7/720$.
- *Photon.* The only operators are the static polarisabilities $F_{0i}^2,F_{ij}^2$ at $\ell=1$. In $D$ dimensions the coefficient of relative order $M^3$ in the static $\ell=1$ solution has two vanishing factors in the numerator and one in the denominator, so it is $O(\epsilon)$: no pole, no finite part, $\Delta C=0$.
- *Graviton.* At order $M^3$ the operators have two derivatives. Those with gravitons only are $c_R\int d\tau\,\mathcal R$ ($\mathcal R$ the Ricci scalar) and $c_V\int d\tau R_{\mu\nu}v^\mu v^\nu$. They vanish by the vacuum equations and contribute nothing. To first order in $c=(c_R,c_V)$ they are produced from the Einstein–Hilbert action by a local field redefinition $g\to g+cZ(g)$ with $Z\propto\delta^{(d)}(x)$, which is how hep-th/0409156 removes them from the classical theory; the point-mass action changes only by terms $\propto\delta^{(d)}(0)=0$. For the loop, let $J=1+cZ'$. On the shifted on-shell background the quadratic operator becomes $J^T\mathcal D J$ and the gauge generators are multiplied by $J^{-1}$. The one-loop determinant with ghosts does not depend on the gauge condition on shell, so it changes by $2c\,\mathrm{Tr}Z'\propto\delta^{(d)}(0)$, which is zero in dimensional regularisation. The on-shell loop energy therefore does not depend on $c$, whether $c$ is finite or a pole. Nothing in this argument refers to the form of the tide; it holds for tides with and without sources and for a wave. (The $1/\epsilon$ counterterm $\mathrm{GB}_D$ of Sec. 6.3 does respond to the redefinition, by a term that is local on the worldline and independent of $R$. It changes the constant in $\lambda$ and not the logarithm.) A third operator is $\frac12c_a\int d\tau\,a_\mu a^\mu$ with the acceleration $a^\mu$ of the worldline. It is quadratic in the equation of motion of the body and is removed by a shift of the worldline position; $\mathrm{Tr}\log$ changes by $\frac{c_a}M(3\xi^2+E_{ii})=3c_a\xi^2/M$, independent of the tide.

  *Why there is no other operator.* The operators must be scalars formed from the metric and the velocity. With two derivatives these are $\mathcal R$, $R_{\mu\nu}v^\mu v^\nu$ and $a_\mu a^\mu$; the Weyl tensor cannot appear, because all its contractions with $\eta$ and $v$ vanish. (A body that can rotate has in addition the rotor term $\frac12I\Omega^2$ with $I\sim$ (length)$^3/G$. It gives nothing for a body without spin that is spherical without the tide; see Sec. 8.) The first operators that act on physical gravitons, $E_{ij}^2$ and $B_{ij}^2$, have four derivatives and start at order $M^5$. Hence $\Delta C=0$.

  *Exact test of the argument* (`checks/operators_all_d.py`). At first order in $c$ the loop energy has two parts: (I) the second variation of the operator itself on the background without mass, and (II) the second variation of $S_{EH}$ on the background that contains the contact term $\propto c\,\delta^{(d)}(x)z_{\mu\nu}$ induced by the operator, with $z=-\frac{2}{d-1}\eta$ for $c_R$ and $z=\frac1{d-1}\eta+vv$ for $c_V$. The argument requires I + II = 0 for every $d$ and not only at $d=3$: the coefficients $c_R$ and $c_V$ can have poles $1/(d-3)$, and a pole times the derivative of I + II at $d=3$ would be a finite remainder. I computed the two parts separately with FORM in exact arithmetic (temporal gauge, $\xi=1$, loop measure $d^dk/\pi^{d/2}$) at 29 rational values of $d$, among them $3$, $3\pm2\cdot10^{-6}$ and $5$. Their sum is exactly zero in all cases. As functions of $d$ they are

  | | $\mathrm I/\Gamma(1-\frac d2)=-\mathrm{II}/\Gamma(1-\frac d2)$ | I at $d=3$ |
  |---|---|---|
  | $c_R$, E | $\frac{(d+1)(3d^7-25d^6+87d^5+21d^4+182d^3-1124d^2-392d+384)}{48\,d(d-1)(d+2)}$ | $-\frac{144}5\sqrt\pi=-51.046671$ |
  | $c_V$, E | $-\frac{(d+1)(d^8-13d^7+89d^6-27d^5+1294d^4-2672d^3-8704d^2+10752d-5760)}{720\,d(d-1)(d+2)}$ | $\frac{32}5\sqrt\pi=11.343705$ |
  | $c_R$, B | $\frac{(d+1)(5d^5-18d^4+13d^3-12d+144)}{2\,d(d-1)(d+2)}$ | $-\frac{144}5\sqrt\pi=-51.046671$ |
  | $c_V$, B | $\frac{(d-3)(d-2)(d+1)(d^4-37d^3+164d^2-668d+720)}{360\,d(d-1)}$ | $0$ |
  | $c_R$, no tide | $0$ | $0$ |
  | $c_V$, no tide | $-\frac12(d+1)(d-2)$ | $4\sqrt\pi=7.089815$ |

  at order $T^2$ (last two rows: order $T^0$). Each function is fixed by at most 13 of the values and confirmed by all others. The loop energy therefore does not respond to $c_R$ and $c_V$, whether they are finite or have a pole. The fourth row shows what the test excludes: there part I alone is proportional to $d-3$, and without part II a pole of $c_V$ would leave a finite number, as the pole of $\dot\phi^2$ does for the scalar. Neither part depends on the coordinates used for the tide (second choice: for E, $x\to x+\zeta$ with $\zeta_i=\frac13(E_{ij}x_jx^2-x_i\,x_jE_{jk}x_k)$; for B, another value of the gauge parameter of Sec. 3). In Sec. 4 the contact term belongs to the words with all powers of $M$ on one vertex, which are scaleless and vanish as a whole in dimensional regularisation.

  A separate program without FORM (`checks/graviton_operators.py`, explicit components) gives the same values at $d=3$ (E and B) and $d=5$ (E), with I + II = 0 to 40 digits. In an internal review the identity was checked for $c_V$ with a third program, also for static tides of degree 3 and 4, i.e. for the next terms of a tide that varies on a finite scale $R$ (`checks/internal_review/cv_multipoles.py`). For the quadratic potential of de Sitter space (`checks/de_sitter/sds_operators.py`, explicit components, $d=3$ and $5$) the sums vanish as well; at $d=3$ and second order in the potential part I is $-96\sqrt\pi=-170.155570$ for $c_R$ and $0$ for $c_V$. So of the two comparisons with physical modes that follow, the one without a tide probes $c_V$ only and the one with the de Sitter potential probes $c_R$ only. Together they probe both operators.

  *Test without a tide in $D=4$* (`checks/tide_free.py`). Without a tide, at order $(GM\xi)^3$, the region $r\to0$ produces the same operators with the same coefficients, and the physical modes are known exactly. (a) The residue of $1/\epsilon$ in the loops is $\frac{10}3,\frac{10}3,-\frac{29}3,\frac{32}3,\frac{32}3$ for scalar, 2-form, Weyl fermion, photon, graviton. The region $r\to\infty$ gives $\frac{16}3$ for each physical state, with the opposite sign for the fermion (leading heat-kernel term). What remains comes from $r\to0$: $-2,-2,+1,0,0$. For the scalar and the Weyl fermion this is what the residues given above predict, $p_0\langle\phi\phi\rangle_\xi(0)=-\frac{8\pi}{4\pi}$ and $-p_{1/2}\,\mathrm{tr}[\gamma^0S_\xi(0)]=1$; for the photon and the graviton there is no such term. (b) In the difference graviton $-\frac{N_g(d)}{N_\gamma(d)}$ photon, with $N_g=\frac12(d+1)(d-2)$ and $N_\gamma=d-1$ polarisations, the pole from $r\to\infty$ cancels for every $d$. The loops give $28.393019143645697058$ for $d\to3$. The sum over the partial waves of the Regge–Wheeler and Zerilli equations ($\ell\ge2$) minus twice that of the photon equation ($\ell\ge1$), computed in $D=4$ without any choice of gauge, gives the same 20 digits. (The number is $\frac{56}{27}+\frac{8\pi^2}3$, identified numerically.) So at this order the graviton loop in dimensional regularisation leaves neither a pole nor a finite remainder at $r\to0$. The test says nothing by itself about terms of second order in the tide, and it is made relative to the photon.

  *Test with a quadratic potential in $D=4$* (`checks/de_sitter/`). For a mass in the field of a tide the graviton modes do not separate, but for a mass in de Sitter space they do. Schwarzschild–de Sitter space, $f=1-2GM/\rho-h\rho^2$ with $h=\Lambda/3$, is a vacuum solution with a mass and a quadratic potential, and the order $(GM)^3h^2$ has the same power counting as $(GM)^3T^2$: an operator at $r\to0$ with a coefficient of order $M^3$ and two derivatives acts on the loop at second order in the potential. I computed the loops with the same code; the background replaces the tide, and the term $-2\Lambda\sqrt{-g}$ gives one more vertex. The coefficients of $(GM)^3h^2/\xi$ for $d\to3$ are in the second column:

  | | loop, $d\to3$ | sum over modes, $D=4$ | $r\to\infty$ | $r\to0$ |
  |---|---|---|---|---|
  | scalar | −3/2 | 79/180 | −29/36 | −17/15 |
  | photon | 4/5 | 56/45 | −4/9 | 0 |
  | graviton | 19/5 | 2587/90 | −449/18 | 0 |

  The other columns come from the physical modes, without loops and without heat kernel, and in each row they add up to the second one. In $D=4$ the radial determinant with angular momentum $\ell$ has the coefficient $4\ell(\ell+1)+c$ with $c=-\frac{11}6$ (scalar, $\ell\ge1$), $-\frac56$ (photon) and $-\frac{59}6$ (Regge–Wheeler and Zerilli equations with $\Lambda$), found numerically to more than 20 digits; the sum over $\ell$ is zeta-regularised, which is what dimensional regularisation amounts to. For $\ell\sim\xi r\to\infty$ a factor $d-3$ multiplies a pole. This part follows from the WKB expansion of the radial equations in $d+1$ dimensions, for the graviton those of Kodama and Ishibashi (hep-th/0305147). The last column is the limit $d\to3$ of a single radial determinant minus its value at $d=3$. It is different from zero for the $s$ wave of the scalar only and is the analogue of its $\Delta C$. So the test does detect what the region $r\to0$ leaves behind, and for the graviton it finds nothing. (The value $\frac{19}5$ was obtained from the modes before the loop calculation had finished; the loops at $\epsilon=\pm10^{-12}$ agree with it to $3\times10^{-22}$ in the mean.) What this test does not cover is the difference between the isotropic potential of de Sitter space and a traceless tide on a Ricci-flat background; that case is covered by the calculation in strict $D=4$ with the tide itself in Sec. 7. I also tried to put a regular distribution of dust in place of the point mass, with the tide itself. This gave no usable test, because the dust model turned out to depend on the gauge (`log.md`, 23:32 UTC). **[Note E1]**

  The conclusion can also be put as follows. Replace the point mass by a body of small size $a$. Its loop energy has no divergence at $r\to0$ and is continuous at $d=3$. It differs from that of the point mass by the effect of $c_R$ and $c_V$, which is zero for every $d$, by that of $c_a$, which does not depend on the tide, by that of the rotor term, which is zero for a spherical body without spin (Sec. 8), and by terms that vanish for $a\to0$. So the limit $d\to3$ of the point-mass result is also the result in $D=4$. A further indication: the relation $C_{\rm near}-\Delta C=-\frac12A$ observed for the magnetic tide (Sec. 2) requires the non-zero $\Delta C$ of the scalar, the 2-form and the Weyl fermion, and it holds for the graviton with $\Delta C=0$. The strict $D=4$ calculation in Sec. 7 uses neither the argument nor the list of operators and confirms $\Delta C=0$ for both tides. **[Note E2]**

[…] *(Omitted: "Direct evaluation from the loop words", a split of the loop words into regions with `strict4/`, which by its own account does not test $\Delta C=0$ for the graviton. Those scripts are not in `verify/`.)*

## 6. Outer region

### 6.1 Heat kernel at fixed Killing frequency

On a Ricci-flat background and in background-covariant gauge

$$F=\sum_b\sigma_b\mathrm{Tr}\log(-\Box-Q_b):\quad\text{photon: vector}-2\,\text{scalars},\ Q=0;\qquad\text{graviton: }h_{\mu\nu}-2\,\text{vectors},\ (Qh)_{\mu\nu}=2R_{\mu\rho\nu\sigma}h^{\rho\sigma}.$$

$F$ is gauge independent on shell in any $d$. The near-zone and outer contributions scale differently with $R$ ($R^0$ and $R^{-2(d-3)}$), so each of them is gauge independent by itself, and this form can be used for $r\gg1/\xi$ although the near zone was computed in other gauges. The covariant coefficient is $\sum_b\sigma_b\mathrm{tr}\,a_2=\alpha\,\mathrm{Riem}^2$ with $\alpha=\frac1{180},\frac7{720},-\frac{13}{180},\frac{212}{180},\frac{91}{180}$ for scalar, Weyl fermion, photon, graviton, 2-form (`checks/bundle_traces.py`, `checks/stationary_engine.py`). The ratios graviton : 2-form : scalar $=212:91:1$ are those of the one-loop divergence quoted in arXiv:1507.06118.

Write the metric in Euclidean form $ds^2=N^2(d\tau+a)^2+h_{ij}dx^idx^j$, $U=\log N$, and rescale to the optical metric $h/N^2$. On $e^{i\xi\tau}$ the operator becomes

$$-\hat D^2-(i\xi+\mathcal A)^2-\hat Q,\qquad \hat D_i=\hat\nabla_i-i\xi a_i+w_i,\qquad \mathcal A_\mu{}^\nu=-\nabla_\mu k^\nu,\ k=\partial_\tau ,$$

where $w_i$ is the remaining, $\xi$-independent part of the spin connection of the bundle, with curvature $\Omega_{ij}$, and $f=da$. The heat kernel is $(4\pi s)^{-3/2}e^{-s\xi^2}\big(\dots+s^2\,[b_0+b_1s\xi^2+b_2(s\xi^2)^2]+\dots\big)$. From the $a_6$ coefficient (hep-th/0306138, equation for $a_6$) and the exact constant-field kernel, with $P'=\mathcal A^2+N^2Q+\frac1{24}\hat f^2$, $\mathcal F_{ij}=\Omega_{ij}-f_{ij}\mathcal A$ and hats for optical-frame quantities:

$$b_1=\mathrm{tr}\Big[-2\mathcal A^2P'+\tfrac13(\hat D\mathcal A)^2+\tfrac13f_{ij}\mathcal A\mathcal F_{ij}-\tfrac1{12}\hat f^2P'\Big]-\tfrac{n}{360}\Big[-4(\hat\nabla_kf_{ij})^2+2(\hat\nabla_jf_{ij})^2+6\hat R_{ijkl}f_{ij}f_{kl}-4\hat R_{jk}f_{jn}f_{kn}\Big],$$
$$b_2=\mathrm{tr}\Big[\tfrac23\mathcal A^4+\tfrac16\hat f^2\mathcal A^2\Big]+\tfrac{7n}{1440}(\hat f^2)^2,\qquad b_0=\mathrm{tr}\Big[\tfrac12P'^2+\tfrac1{12}\mathcal F_{ij}^2\Big]+\tfrac n{180}(\hat R_{ijkl}^2-\hat R_{ij}^2) .$$

$n=\sum_b\sigma_b\,\mathrm{tr}_b1$ is $1,-2,2,2,1$ for the fields in the order just given. In $D=4$ the combination $b_0+\frac12b_1+\frac34b_2$ equals $N^4\alpha\mathrm{Riem}^2$ up to total derivatives. At order $M^3T^2$ the density of a total derivative vanishes for dimensional reasons, so the sum must be exactly zero there. This holds for all five fields and both tides (`stationary_engine.py`, "sum rule").

### 6.2 The numbers $\hat c$ and $A$

Notation: $\langle Y\rangle$ is the coefficient of $M^3T^2/r^3$ in the angular average of $\sqrt{-g}\,Y$.

**Gauss–Bonnet number $\hat c$.** For $d\neq3$, $\sqrt{-g}\,\mathrm{Riem}^2$ is not a total derivative on shell. The Killing current $\sqrt{-g}P^t{}_t$, $P^\mu{}_\nu=R^{\mu\alpha\beta\gamma}R_{\nu\alpha\beta\gamma}$, is a total derivative in any $D$, so

$$(d-3)\,\hat c=\big\langle \mathrm{Riem}^2-4P^t{}_t\big\rangle=\Big\langle W^2-4\tfrac{d-3}{d-2}\mathcal E_{ij}\mathcal E^{ij}+4N\omega^iP_{i0}\Big\rangle ,$$

$W$ being the Weyl tensor of the $d$-dimensional spatial metric and $\mathcal E_{ij}=R_{i\mu j\nu}k^\mu k^\nu/N^2$ the electric part of the full background curvature. Electric tide: $\langle\mathcal E^2\rangle=0$ at $d=3$ and $\langle W^2\rangle=-\frac{64}5(d-3)$ (`gb.py`, checked by explicit components in $D=5$, `checks/weyl_check.py`), so $\hat c_E=-\frac{64}5$. Magnetic tide: $W^2=O(B^4)$; the second term gives $+\frac{64}5$ and the third $-\frac{64}5$, so $\hat c_B=0$ (`stationary_engine.py`, line "evanescent Gauss-Bonnet").

**The number $A=A_{\rm W}+A_\xi$.**

$$A_{\rm W}=\int_0^1\!dt\,\big\langle\sqrt{g_t}\,(-U)\,\mathrm{tr}\,a_2[g_t=e^{-2tU}g]\big\rangle=-\alpha\langle U\,\mathrm{Riem}^2\rangle+\tfrac n{180}\big\langle-3(\Box U)^2+4(\nabla U)^2\Box U-2(\nabla U)^4\big\rangle ,$$
$$A_\xi=-\big\langle N^{-4}(\tfrac12b_1+b_2)\big\rangle\ \xrightarrow{\text{static}}\ \big\langle \mathrm{tr}(\mathcal A^2Q)N^{-2}+\tfrac13\mathrm{tr}\mathcal A^4N^{-4}-\tfrac16\mathrm{tr}(\nabla\mathcal A)^2N^{-2}\big\rangle .$$

$A_{\rm W}$ is the integrated Weyl anomaly between $g$ and its optical metric. $A_\xi$ converts a cutoff in $s$ into a cutoff in $\xi$.

For the electric tide $\langle U\mathrm{Riem}^2\rangle=\frac{224}{15}$, $\langle(\nabla U)^4\rangle=-\frac{28}{15}\equiv g_4$. Because $N\mathcal E^2$ is a total derivative on shell, $\langle U\mathrm{Riem}^2\rangle=-8g_4$ and $\langle U^iU^j\mathcal E_{ij}\rangle=g_4$. With $\mathrm{tr}_h(\mathcal A^2Q)=-12\,\mathcal A_i\mathcal A_j\mathcal E_{ij}$ and net $\mathrm{tr}\mathcal A^4=0,-\frac18,2,32$ times $|\mathcal A|^4$ for $s=0,\frac12,1,2$:

$$A_E=\Big(8\alpha-\frac n{90}+\frac{\mathrm{tr}\mathcal A^4}{3|\mathcal A|^4}-12\,\delta_{s,2}\Big)g_4=\frac{g_4}{30},\ \frac{7g_4}{120},\ \frac{g_4}{15},\ \frac{121\,g_4}{15}\quad(s=0,\tfrac12,1,2). \tag{8}$$

For the magnetic tide the engine gives $A_B=0,\frac1{30},0,\frac{32}{15}$. All values come from explicit vector, 2-form and symmetric-tensor matrices on the exact $D=4$ background in rational arithmetic (spinor traces follow from the vector ones). The electric ones were obtained a second time by separate code (`checks/outer_region.py`).

### 6.3 Derivation of formula (7)

**Contribution to $F$ at fixed $\xi$.** Power divergences aside, $F(\xi)$ is finite in three dimensions. Its value in strict $D=4$ is the limit $\epsilon\to0$ of the sum of the near-zone and outer parts, minus the finite operator piece $\Delta C$ of Sec. 5. In $d$ dimensions the outer density at order $M^3T^2$ is $-\frac12\,\xi^{d-4}(d-3)(\alpha\hat c+A)\,r^{-1-2(d-3)}$ plus a total derivative that drops out. Hence

$$-\tfrac12(d-3)(\alpha\hat c+A)\int_0^{R}\!dr\,r^{-1-2(d-3)}=\tfrac14(\alpha\hat c+A)\,R^{-2(d-3)} .$$

This "$0/0$" term is $\frac14(\alpha\hat c+A)$ in (7). […]

**Covariant $\xi$ integral, derivation (a), $D=4$ cutoffs.** Let $\hat g=N^{-2}g$. With heat-kernel cutoffs $s>\delta$ in each metric, $\delta_\sigma(2\pi E_{\rm vac})=-\frac1{8\pi}\int d^3x\sqrt{g}\,\delta\sigma\,\mathrm{tr}a_2$. Integrating from $g$ to $\hat g$ gives $2\pi(E[g]-E[\hat g])=\frac12A_{\rm W}\ln(R/r_h)$ at order $M^3T^2$. For $\hat g$, compare the cutoffs $s>\delta$ and $\xi\lt\Lambda$ on $\int d\xi\int ds\,s^{-1/2}(s\xi^2)^pe^{-s\xi^2}$:

$$\int_0^\Lambda\!d\xi\,\frac{\xi^{2p}}{(\xi^2+m^2)^{p+1/2}}=\ln\frac{2\Lambda}m-h_p,\qquad h_0=0,\ h_1=1,\ h_2=\tfrac43 .$$

The difference is $-\frac12\langle\frac12b_1+b_2\rangle=\frac12A_\xi$ per unit $\ln(R/r_h)$. In total the covariant energy exceeds the Killing-cutoff one by $\frac12A\ln(R/r_h)$.

**Derivation (b), dimensional regularisation.** The loop gives $R^{6\epsilon}\big\{\frac{C_{\rm near}}{6\epsilon}+\frac{\alpha\hat c+A}{8\epsilon}\big\}$. The counterterms of the worldline operators of Sec. 5 add $-\frac{\Delta C}{2\epsilon}\mu^{-4\epsilon}R^{2\epsilon}$. The covariant one-loop counterterm is $\propto\frac1\epsilon\int\sqrt{-g}\,\mathrm{GB}_D$; on shell it contributes $-\frac{\alpha\hat c}{8\epsilon}\mu^{-2\epsilon}R^{4\epsilon}$. The remaining $1/\epsilon$ pole is removed by the counterterm of the worldline operator, i.e. of $\lambda$, which does not depend on $R$. The coefficient of $\ln R$ is $C_{\rm near}-\Delta C+\frac34(\alpha\hat c+A)-\frac12\alpha\hat c$, which is (7). The two derivations agree in the step $+\frac12A$. (The fixed-frequency part $\frac14(\alpha\hat c+A)$ is common to both. For the graviton $C^{\rm Killing}$ is confirmed by a separate calculation in strict $D=4$, see Sec. 7.) **[Note E2]**

**Direct test of the last step.** With a covariant Pauli–Villars regulator of mass $m$ the coefficient of $(GM)^3T^2\ln R$ in $\mathrm{Tr}\log(-\Box-Q+m^2)$ at fixed $\xi$ is $L(y)/\varpi$, with $\varpi^2=\xi^2+m^2$, $y=\xi^2/\varpi^2$. The massless field contributes $C^{\rm Killing}$ and $L(1)=0$; the regulators, whose signs sum to $-1$, contribute $-\int_0^\infty d\xi\,L(y)/\varpi$. So (7) requires

$$\int_0^\infty\!d\xi\,\frac{L(\xi^2/\varpi^2)}{\varpi}=\tfrac12\int_0^1\!\frac{dy\,L(y)}{\sqrt y\,(1-y)}=-\tfrac12A .$$

`checks/pv_local.py` computes $L(y)$ directly from the matrix-valued differential operators $-\Box$ (scalar, spinor, covector) and $-\Box-2\,\mathrm{Riem}$ (symmetric tensor, $10\times10$): the exact $D=4$ vacuum metric is Taylor expanded about a point and the diagonal of $\sum_n\frac{(-1)^{n+1}}n(\Delta V)^n$ is evaluated in momentum space. No heat-kernel coefficient, anomaly or optical metric enters. $L(y)$ is a polynomial of degree 5 in $y$ and all integrals are done with Gauss rules that are exact for it.

| | scalar | Weyl fermion | photon | graviton |
|---|---|---|---|---|
| E: computed | 0.0311111111 | 0.0544444444 | 0.0622222222 | 7.5288888889 |
| E: $-\frac12A$ | 7/225 | 49/900 | 14/225 | 1694/225 |
| B: computed (per $B^2$) | $\lt10^{-12}$ | −0.0166666667 | $\lt10^{-12}$ | −1.0666666667 |
| B: $-\frac12A$ | 0 | −1/60 | 0 | −16/15 |

The differences are below $10^{-12}$, and $L(1)=0$ holds to the same accuracy. This confirms the values of $A$ as well as the step $+\frac12A$, for the graviton too.

This is the mechanism known from the two-loop divergence of pure gravity (arXiv:1507.06118, arXiv:1701.02422): the evanescent Gauss–Bonnet counterterm changes poles and finite parts, while the coefficient of the logarithm is physical.

## 7. Checks

[…] *(Omitted: the other checks of this section — duality, fermion continuations, scalar mode sums, strict $D=4$ with an analytic regulator, the graviton $r\to\infty$ parts from the loop words, the spin dependence of $A$ and $C_B$, the relations between the coefficients and the withdrawn spin-3/2 conjecture, photon continuations, signs, formalism. The relation that fails for the graviton is summarised in Part I, Sec. 8. The "previous paragraph" named in the next paragraph is the omitted one on the graviton $r\to\infty$ parts from the loop words with the analytic regulator; it leaves the region $r\to0$ untested, which is the gap meant there.)*

**The graviton in strict $D=4$ with the tide itself** (`partial_waves/`). This calculation closes the gap left by the previous paragraph. It uses no dimensional continuation, no heat-kernel coefficient and no list of worldline operators. The loop is resolved by its total angular momentum $J$. The condition at $r\to0$ is fixed by gauge invariance, by locality, and by the assumption that the only degree of freedom of the body is its position (a point mass; the response of a black hole to gravitons, absorption included, starts at higher orders in $M$, Sec. 8).

*Set-up.* The background is the Schwarzschild metric with the static tide in Regge–Wheeler gauge through order $M^3T^2$; at order $T^2$ only the average over directions enters. With $u=M/r$ ($G=1$ in this paragraph), the electric tide with $Q=E_{ij}x^ix^j$, $E_{ij}E_{ij}=T^2$ is
$$-g_{tt}=f\big[1+fQ+T^2r^4p\big],\quad g_{rr}=f^{-1}\big[1-fQ+T^2r^4q\big],\quad g_{\theta\theta}=r^2\big[1-(1-2u^2)Q\big],\quad p=\tfrac{1-2u-4u^2+8u^3}{15},\ \ q=\tfrac{-3+2u+12u^2-8u^3}{15},$$
and the magnetic tide with $B_{ij}B_{ij}=\frac32b^2$ is
$$g_{t\phi}=b\,f\,r^3\sin^2\!\theta\cos\theta,\qquad -g_{tt}=f\big[1-b^2r^4(\tfrac1{10}-\tfrac{4u}{15})\big],\qquad g_{rr}=f^{-1}\big[1+\tfrac1{30}b^2r^4\big] .$$
In de Donder gauge the loop contains ten components $h_{\mu\nu}e^{\xi t}$ with the operator $-\Box h_{\mu\nu}-2R_{\mu\alpha\nu\beta}h^{\alpha\beta}$ and, counted $-2$ times, four ghost components with $-\Box\zeta_\mu$. (Here $\Box=g^{\alpha\beta}\nabla_\alpha\nabla_\beta$. A factor $\sqrt{-g}$ in front would change the single $F_J$ below but not their sum.) In tensor harmonics $(J;L,S)$ the radial equations are solved by power series at every order $M^aT^b$, $a\le3$, $b\le2$; the tide couples $J$ to $J$, $J\pm1$, $J\pm2$. $F_J$ is the coefficient of $M^3T^2$ in the constant term, for $r\to\infty$, of $\ln\det$ of the matrix of regular solutions, with the multiplicity $2J+1$ included. Terms with two different angular momenta are divided equally between them. In the window of Sec. 2 the sum $\sum_JF_J$ (fields minus twice the ghosts) is $C^{\rm Killing}$. (The code uses $E_{ij}E_{ij}=\frac32T^2$ and an imaginary magnetic amplitude; its sums are multiplied by $\frac23$ for E and $-\frac23$ for B.)

*Large $r$.* The regulator is again analytic, here $M\to Mr^{-2\delta}$ in all places. For large $\nu=J+\frac12$ one finds $F_J(\delta)=(\nu/2)^{-6\delta}\sum_k(c_k+\delta\,d_k)\,\nu^{3-2k}$ with $c_2=0$, so that $\sum_JF_J=\sum_JF_J|_\zeta+\frac16d_2$ for $\delta\to0$, where the first sum is zeta-regularised. The violation of the vacuum equations by this regulator is harmless at $r\to\infty$, for the reason given in the previous paragraph (at fixed $\xi$ the relevant density is the covariant one up to total derivatives, Sec. 6.1). For the same reason the ghosts can be computed there with the operator of the photon, $-\Box\zeta_\mu+R_{\mu\nu}\zeta^\nu$, as was done. Both statements are tested below. $J=0,\dots,16$ were computed at $\delta=\pm10^{-8}$.

*Small $r$.* For $J\ge6$ nothing depends on $r\to0$. For $J\le3$ the solutions that are regular and singular at $r=0$ mix at the orders needed (this is where worldline operators act), and $J=4,5$ are affected through products with $J\le3$. A regulator that violates the vacuum equations gives wrong finite terms there. These $J$ are therefore computed on the exact vacuum background, $\delta=0$, with powers of $\ln r$ in the series. (The constant term then includes the coefficient $\rho_J$ of $R^{-6\delta}$ in $\ln\det$, which belongs to $r\to\infty$; it is known from the regulated calculation and is subtracted.) Let $I_i\sim r^{L_i}$ and $K_i\sim r^{-L_i-1}$ be the solutions of a channel $i$. The admissible solutions form spaces $W=\{I+K\kappa\}$ for $h_{\mu\nu}$ and $W_g=\{I+K\kappa_g\}$ for the ghosts. Two maps carry solutions into solutions,
$$N:\ \zeta_\mu\mapsto\nabla_\mu\zeta_\nu+\nabla_\nu\zeta_\mu,\qquad F:\ h_{\mu\nu}\mapsto\nabla^\mu h_{\mu\nu}-\tfrac12\partial_\nu h ,\qquad FN\zeta=0 ,$$
and gauge invariance of the loop requires
$$N(W_g)\subset W,\qquad F(W)\subset W_g . \tag{12}$$
These are linear equations for $\kappa$ and $\kappa_g$ at every order $M^aT^b$ and for every pair $J,J'$. The unknowns are all terms local on the worldline, i.e. with a non-negative power of $\xi$, and for $J=1$ the terms that come from an exchange of the position $\mathbf z$ of the mass, i.e. its recoil. (The propagator of $\mathbf z$ is $1/M\xi^2$, and $\mathbf z$ couples to a channel $L$ first at order $M^{\max(1,L)}$; the counting is in `pwbc.py`.) With these terms (12) has a solution at every order through $M^3T^2$ (residuals $10^{-177}$). It has none without the recoil, and none without the local ghost term $\kappa_g=-2M$ of $\zeta_t$ at $J=0$. Free parameters remain only inside $J=0$, inside $J=1$ and in one entry at $J=2$. By (12) the sequence $W_g\xrightarrow{N}W\xrightarrow{F}W_g$ is exact up to the physical modes. The maps act on the growing parts of the solutions at $r=R$ as matrices that do not know about $r=0$. Hence
$$\ln\det{}_W(h)-2\ln\det{}_{W_g}(\zeta)+\ln\det v=\ln\det(\text{physical modes},\ J\ge2)+(\text{terms from }r=R),\qquad v=(G\,|\,\varphi\,|\,D),$$
where the columns of $v$ are the coefficients of $I$ in $N\zeta_i$, in the physical solutions $\varphi$ ($F\varphi=0$, one coefficient of $I$ per polarisation set to 1) and in solutions with $FD_i=\zeta_i$, for a basis $\zeta_i$ of $W_g$. What is computed is thus the determinant over the physical gravitons with $J\ge2$, regular at $r=0$. If the solution of (12) is even under time reversal, as the one with all free parameters zero is, $\ln\det v$ does not contribute: $v$ is a rational function of $\xi$, and the order $M^3T^2$ is odd, proportional to $1/\xi$.

*Tests.*

1. $N$ and $F$ carry solutions into solutions through order $M^3T^2$ for all $J\le3$ and both tides, to $10^{-175}$. This tests the background, the curvature, the operators, the harmonics and the radial solutions together.
2. The total does not depend on the parameters that (12) leaves free (`pwtest.py invariance`, `pwchoices.py`). With all of them random, $\ln\det$ changes by up to 8.8 and $\ln\det v$ by the opposite amount; the sum is the same to $10^{-9}$. There are 48 parameters for E and 37 for B. For B, 18 of them are restricted by (12) at the next order in $T$ to a space of dimension 13, and all of it was tested. For one choice the non-local part of $(2L_i+1)\kappa_{ij}$ at order $M$ is exactly $V_iV_j$, the exchange of a single coordinate, as the recoil should be; the total is the same.
3. Locality is a necessary input. If arbitrary non-local terms are allowed at $J=1$, (12) can still be solved, but in some directions the total then changes (in 11 of 140 directions for E, by up to 4.7, and in 12 of 92 for B, by up to 7.9).
4. Without a tide, at order $M^3$, fields minus ghosts vanish for $J=0,1$ and equal the sum of the Regge–Wheeler and Zerilli partial waves for each $J=2,\dots,6$, to 18 digits.
5. At $J=6$ the two ways of computing $F_J$ agree to $10^{-9}$.
6. The same code with the plain analytic regulator reproduces the known values for the scalar and the photon (table).
7. The totals do not depend on the regulator at $r\to\infty$. With a second one, $M\to Mr^{-2\delta}$ and $T\to Tr^{-2\delta}$ at the same time, $\frac16d_2$ is replaced by $\frac1{10}d_2$ and $\rho_J$ becomes the coefficient of $R^{-10\delta}$. For $\delta\to0$ only $F_J+\rho_J$ is independent of the regulator. *Electric tide* (all numbers in the units of the code). For the tensor $\rho_J/(2J+1)$ changes from $-\frac{40}3$ to $-\frac{352}{25}$ for $J\ge2$, from $-\frac{196}{15}$ to $-\frac{344}{25}$ for $J=1$ and from $-\frac{20}3$ to $-\frac{176}{25}$ for $J=0$. The zeta-regularised sum of the $F_J$ then changes by $-\frac{106}{225}$, and the total can stay the same only if $d_2$ changes from $\frac{41611}{120}$ to $10\big(\frac16\cdot\frac{41611}{120}+\frac{106}{225}\big)=\frac{69917}{120}=582.64167$. This was worked out before the run was complete; the result was $582.64166(1)$. For scalar ($-\frac2{15}\to-\frac4{25}$) and vector ($-\frac{28}{15}\to-\frac{48}{25}$, all $J$) the same argument gives $d_2=\frac{1577}{240}$ and $-\frac{369}{20}$, as found (to $10^{-7}$). The totals (times $\frac23$) are 0.11111111, 0.13333333 and 16.66667(1) for scalar, photon and graviton. *Magnetic tide.* $\rho_J$ vanishes with both regulators. The $F_J$ then stay the same, and $d_2$ must change by the factor $\frac{10}6$. For scalar, vector and tensor this gives $-\frac{17}{2160}=-0.00787037$, $\frac{101}{180}=0.5611111$ and $\frac{5743}{216}=26.587963$. This too was worked out before the runs were evaluated; they gave $-0.00787038$, $0.5611111$ and $26.587963$, and the totals $7\times10^{-10}$, $1\times10^{-9}$ and $-0.5333333(1)$ for scalar, photon and graviton. With the ghost operator $-\Box\zeta_\mu-R_{\mu\nu}\zeta^\nu$ at large $r$ the $d_k$ are different again, and the vector total agrees to $10^{-7}$.
8. […] *(Omitted: separately written code of an internal review, not in `verify/`.)*
9. The modes satisfy the field equations evaluated with separate code (`pwsubst.py`). Only the radial coefficients and the definition of the tensor harmonics are taken from the main code. The field is rebuilt in Cartesian components and inserted into $\Box\phi$, $\Box\zeta_\mu$ and $\Box h_{\mu\nu}+2R_{\mu\alpha\nu\beta}h^{\alpha\beta}$; the metric (the formulas above), Christoffel symbols, Riemann tensor and covariant derivatives are computed anew. At every order $M^aT^b$, $a\le3$, $b\le2$, the residual is a rounding error: at most about $10^{-12}$ of the largest single contribution for the tensor and $3\times10^{-11}$ for scalar and vector. This was done for both tides, for $J=0,\dots,6$, 10 and 16 on the exact background (for $J\le3$ including the solutions that are singular at $r=0$) and for $J=6$ (both regulators) and $J=16$ (the first one) on the regulated background with $\delta=\frac17$. Without the curvature term the equation for the tensor fails by 0.3 % (E, $J=16$) or more. The evaluation of the determinants from these modes is the subject of item 10.
10. The determinants were evaluated from the modes a second time with separate code (`pwdetcheck.py`: summation of the series, matrix algebra, sums over $m$, constant term for $R\to\infty$) on the exact background. For $J=6$, and for the tensor also for $J=10$, no solution singular at $r=0$ enters. For $J=0,\dots,5$ they do; the numbers $\kappa$, $\kappa_g$ that solve (12) are then taken from the main code, and all products are formed anew. The values of vector and tensor agree with the stored ones for both tides and all these $J$. The largest difference is $6\times10^{-10}$ (tensor, E, $J=6$, where the value is $-3439.37$); this is the error of the stored fit. Not evaluated by separate code are $\ln\det v$, which does not contribute to the total, and the determinants of vector and tensor for $J>6$, apart from the tensor at $J=10$.
11. The solution of (12) was tested with the tensor calculus of item 9 (`pwbccheck.py`). Fields $I+K\kappa$ and ghosts $I+K\kappa_g$ are rebuilt in Cartesian components, $F h$ and $N\zeta$ are formed with the separately written Christoffel symbols, and the result is expanded in ghosts and fields that obey the boundary conditions. For all sectors with $J\le3$, $m=0,1$ and both tides this succeeds at every order $M^aT^0$ and $M^aT^1$, $a\le3$, with relative residuals of at most $5\times10^{-14}$. With $\kappa=\kappa_g=0$ it fails in 6 of the 7 sectors ($J$, parity) for E and in 5 of 7 for B, with relative residuals between 0.004 and 2; in the others these terms have no effect at the orders tested. The terms of order $T^2$ in $\kappa$, $\kappa_g$ are not covered by this test.

*Result.* The coefficients $c_0,c_1,d_0,d_1,d_2$ are rational numbers. They were recognised from fits, not derived. With them the totals are

| | scalar | photon | graviton |
|---|---|---|---|
| E: computed | 0.111111110(1) | 0.133333332(2) | **16.666666665(5)** |
| E: $C^{\rm Killing}$ of Sec. 2 | 1/9 | 2/15 | 50/3 |
| B: computed | $4\times10^{-11}$ | $8\times10^{-11}$ | **−0.533333333(2)** |
| B: $C^{\rm Killing}$ of Sec. 2 | 0 | 0 | −8/15 |

The errors are the spread for asymptotic series with 6 to 11 terms. If $d_2$ is fitted, the graviton gives $16.66667(1)$ and $-0.533333(1)$; if all coefficients are fitted, $16.665$ to $16.670$ and $-0.5317$ to $-0.5337$. So the graviton coefficients $C^{\rm Killing}=\frac{50}3$ and $-\frac8{15}$, and with them $\Delta C=0$, are confirmed in strict $D=4$ with the tide itself. **[Note E2]** The remaining step $C=C^{\rm Killing}+\frac12A$ is the one tested by the Pauli–Villars calculation. (A first version, in which arbitrary non-local terms were allowed for $J=1$, failed test 2 for the magnetic tide; see test 3 and `log.md`, 04:49 UTC.)

## 8. Universality, matching data, state

**What the body contributes.** The logarithm in (2) comes from $r_h\ll r\ll R$, where the metric is the exterior vacuum metric at orders $M^{\le3}$. The body itself enters through worldline operators bilinear in the loop field, multiplied by coincident correlators of that field. At first order in such an operator the $1/\xi$ term can receive two kinds of contributions.

*(i) Operators with a coefficient of order (length)$^3$, times the correlator in the pure tide at order $M^0T^2$.* For matter they are $\dot\phi^2$, $(\partial_i\phi)^2$, $\bar\psi\gamma^0\dot\psi$ and the static electromagnetic polarisabilities $F_{0i}^2,F_{ij}^2$. In the window $1/R\ll\xi\ll1/r_h$ all these correlators vanish at $D=4$ for both tides (`checks/operator_piece.py`, `operator_piece_spinor.py`, `polarisability_log.py`, `absorption.py`), so nothing is added to the $1/\xi$ term. (For the scalar and the fermion the reason is general: this coefficient is the logarithmic divergence of $\langle\partial_\mu\phi\,\partial_\nu\phi\rangle$ or of its analogue for the fermion. It vanishes on a Ricci-flat background, where $a_1=0$ and $\int\!\sqrt{-g}\,a_2$ is topological. For the photon this covers only the combination that enters the stress tensor; that $\langle F_{0i}^2\rangle$ and $\langle F_{ij}^2\rangle$ vanish separately is the result of the calculation.) The static polarisabilities have no logarithm at this order, because the exact static $\ell=1$ solution on Schwarzschild is $r^2$ (and has no pole for $d\to3$, Sec. 5). So for photons nothing else has to be considered. The coefficients of $\dot\phi^2$ and $\bar\psi\gamma^0\dot\psi$ do contain a logarithm, and then the region $\xi\sim1/R$ matters as well; this is treated separately below. For the graviton all terms with two derivatives can be removed (Sec. 5), and the first finite-size operators, $E_{ij}^2$ and $B_{ij}^2$, have coefficients of order (length)$^5/G$. The exact radial equations say the same. The lowest partial wave of a massless field of spin $s=0,1,2$ has the static solution $r^{s+1}$ (photon and graviton in Regge–Wheeler form), and its response runs first at order $(GM)^{2s+3}\xi^2$ (`checks/matter_running/lowest_wave.py`). This is $(GM)^3$ for a scalar, which is (9) below, but $(GM)^5$ for a photon and $(GM)^7$ for a graviton. (The rotor term $\frac12I(\Omega-\frac12\nabla\times h_0)^2$, $I\sim$ (length)$^3/G$, vanishes once the rotation angle is integrated out, if the body has no spin and is spherical without the tide.)

*(ii) Absorption.* […] Absorption of photons starts at $\ell=1$ with $K\sim r_h^4\xi$ and of gravitons at $\ell=2$ with a still higher power of $r_h$, so their terms in (2) are not changed.

*Permanent multipoles and spin.* A body that is not spherical by itself is not covered by (2). A permanent quadrupole moment $Q_{ij}$ has $GQ\sim$ (length)$^3$ and contributes at the same order as $(GM)^3$, already linearly, through terms proportional to $\hbar G\,Q_{ij}E_{jk}E_{ki}\ln R$ and $\hbar G\,Q_{ij}B_{jk}B_{ki}\ln R$: the second variation of its coupling $-\frac12Q^{ij}E_{ij}$ has a correlator that does not vanish in the window. (Earlier versions of this document denied this, because the averages that enter $\hat c$ and $A$ vanish at order $QT^2$, `checks/weyl_metric/permanent_quadrupole.py`. They are not the whole contribution. The error was found in an internal review.) These terms have another tensor structure than (3) and vanish on average over the orientation of the body. I did not determine their coefficients. A spinning body is not covered either. Its spin $S$ can enter through recoil terms of order $GS^2/M\sim$ (length)$^3$, which I did not compute.

Hence (2) holds for any compact body of mass $M$ that is spherical when no tide acts, does not rotate, is electrically neutral, has a vacuum exterior and a size of order $r_h$. This is an argument by enumeration of the worldline operators, not a calculation for particular bodies. **[Note E3]** For the graviton the strict $D=4$ calculation of Sec. 7 supports it without an enumeration: at $r=0$ it admits every local term that gauge invariance permits through order $M^3T^2$, i.e. every local response of the body, and the total does not depend on the parameters that remain free. (If the radius of the body is much larger than $r_h$, the logarithm in (3) starts at that radius.) […]

[…] *(Omitted: "Scalars and Weyl fermions: the second logarithm", eqs. (9) and (10) and the phase shifts (5) of these fields, which are not claimed.)*

**Finite part.** Let $\lambda_X$ be defined through the scattering phase. Then for a black hole no unknown short-distance coefficient enters at order $\hbar r_h^3$. $\mathcal R^2$ and $R_{\mu\nu}^2$ vanish on shell (inside the matter of a star they do not). The Gauss–Bonnet term is a total derivative in $D=4$ and does not affect a phase shift. A cubic curvature term $L_c^4\,{\rm Riem}^3/G$ changes $\lambda$ by $O(L_c^4r_h/G)$, which is smaller than $\hbar r_h^3$ if $L_c^2\ll\ell_{\rm pl}r_h$. The constant $\lambda_X(1/r_h)$ is therefore calculable in principle from the one-loop problem on the full Schwarzschild metric. It has not been calculated. It depends on the scheme that defines $\mu$ (for example on the finite coefficient of $\mathrm{GB}_D$ in dimensional regularisation). If $\lambda_X$ is defined through the energy (3) instead, the coefficient of the Gauss–Bonnet term enters the constant as well: the integral of this term outside a horizon is $32\pi\kappa$ per unit time, and the surface gravity $\kappa$ may depend on the tide. This contribution does not depend on $R$. The constant also depends on the state at $r\sim r_h$. In the exact Boulware state the energy density of the fluctuations diverges at the horizon (a known property, not rechecked here), so for that state the constant is finite only if the body has a surface outside $r_h$; for a horizon it has to be defined in a state that is regular there. The logarithm comes from $r\gg r_h$ and is not affected.

**State** *(argued, not computed)*. Eq. (2) holds in the Boulware vacuum. In other states:

1. *Unruh state, modes in the window $1/R\ll\omega\ll1/r_h$.* The horizon enters the graviton loop through quadrupole absorption, $O((GM\omega)^{6})$, or its thermally enhanced version, $O((GM\omega)^{5})$. For photons the enhanced $\ell=1$ absorption has a coefficient of order (length)$^3$, and the correlators it multiplies vanish (item (i) above). So the window contributes the same graviton and photon terms as in the Boulware vacuum. For scalars and Weyl fermions it does not: the enhanced $s$-wave term of a scalar is of order (length)$^1$, and the absorption term of a fermion, of order (length)$^2$, depends on the occupation of the horizon modes.
2. *Unruh state, Hawking quanta.* Quanta emitted with $\omega\sim1/r_h$ fill the space around the hole with the energy density $L_H/4\pi r^2$, where $L_H=\kappa_H\hbar/r_h^2$ is the luminosity and $\kappa_H$ a small number. A tide displaces them by a relative amount of order $E r^2$, so their contribution to $\lambda$ is of order $L_HR^5=\kappa_H(R/r_h)^5\,\hbar r_h^3$. At sufficiently large $R$ this is larger than the logarithm (2). In the scattering of a wave, $R\sim1/\omega$, it gives a contribution of order $\kappa_H(\ell_{\rm pl}/r_h)^2$ to $\delta_2$, independent of $\omega$. It is the response of the radiation around the hole and not a coefficient on its worldline. It can contain its own logarithm at relative order $(r_h/R)^5$, which is the order of (3). None of this is part of (2), and none of it is computed. The total coefficient of $\ln R$ in the Unruh state is therefore not known.
3. *Hartle–Hawking state.* Euclidean frequencies are discrete with gap $2\pi T_H=1/(4GM)$, so the window closes and the contribution $C^{\rm Killing}$ is absent. The ultraviolet step $+\frac12A$ of Sec. 6.3 does not depend on the state and remains, and the thermal bath adds terms of the same order (from the static mode at order $T_H(GM)^4T^2$ and from the local thermal energy), besides larger ones that grow with powers of $R$. A logarithm with a different coefficient is therefore expected. It is not computed.

There is a further difference. In states 2 and 3 the energy of the quanta outside the hole contains $\ln R$ already without a tide, because of the redshift factor: $-\frac{g}{1440\pi}\frac{\hbar}{r_h}\ln R$ in the free energy of a thermal gas with $g$ massless bosonic states, $\kappa_H\frac{\hbar}{r_h}\ln R$ in the energy of the Hawking flux (`checks/state_log0.py`). If $r_h$ is redefined at second order in the tide, $r_h\to r_h(1+c\,r_h^4T^2)$, these terms change by $\hbar r_h^3T^2\ln R$ times a number, which has the form of (3). In these states the total coefficient of $T^2\ln R$ is therefore defined only after one has said what is held fixed when the tide is switched on: mass, horizon area or temperature. In the Boulware vacuum the $R$-dependent energy without a tide is, for dimensional reasons, of order $\hbar(GM)^k/R^{k+1}$ with $k\ge0$ (possibly times logarithms) and vanishes at large $R$, so the same redefinition produces nothing of the form (3). The coefficient $C_X$ does not have this ambiguity.

So the logarithm (2) is the leading quantum contribution to $\lambda$ only if no quanta are present, that is, in the vacuum state. In the Unruh state it is the part that comes from the vacuum fluctuations between $r_h$ and $R$. In the Hartle–Hawking state this part is different (item 3).

A massive field contributes only for $\mu$ above its mass.

## 9. Observables

**Graviton scattering.** The action (1) gives, for the helicity-preserving and helicity-flip amplitudes at leading order in $\lambda$,

$$f_{++}=G\omega^4(\lambda_E+\lambda_B)\cos^4\tfrac\theta2,\qquad f_{+-}=G\omega^4(\lambda_E-\lambda_B)\sin^4\tfrac\theta2 , \tag{11}$$

equivalent to $\delta_2^X=\frac25G\omega^5\lambda_X$. `checks/partial_waves.py` verifies (11), the phase shifts, and the normalisation: with the Burke–Thorne radiation-reaction field the response becomes $\lambda/(1-i\tan\delta_2)$ with the same $\delta_2$, as elastic unitarity requires. For pure gravity the logarithms are

$$f_{++}\ni\frac{G\omega^4\hbar r_h^3}{4\pi}\,\frac{2176}{225}\ln(\omega r_h)\cos^4\tfrac\theta2,\qquad f_{+-}\ni\frac{G\omega^4\hbar r_h^3}{4\pi}\,\frac{1936}{225}\ln(\omega r_h)\sin^4\tfrac\theta2 .$$

*Why a static calculation fixes this logarithm.* For gravitons and photons two parameters of the action receive a $1/\epsilon$ counterterm that matters at order $\hbar G^4M^3$: $\lambda_X$ on the worldline and the coefficient of $\mathrm{GB}_D$ in the bulk (Sec. 6.3, derivation (b)). Both belong to the action and not to a particular observable. (The couplings $c_R$, $c_V$ of Sec. 5 run too, already classically. In a graviton loop they have no effect. In a photon loop $c_V$ is equivalent to a polarisability of the body, because $R_{\mu\nu}=8\pi G\,T_{\mu\nu}$ there. The total polarisability does not run at this order, since the exact static $\ell=1$ solution has no logarithm.) In $D=4$ $\mathrm{GB}_D$ is a total derivative. For $d\ne3$ its matrix element with three powers of $M$ and two of the external field is $d-3$ times an integral with a pole at $r\to0$. The product of the factor and the pole is local on the worldline. (The non-local remainder is of order $d-3$; multiplied by the pole of the coefficient it gives a finite term without a logarithm.) The ultraviolet pole of the loop at the worldline is local too. In both cases gauge invariance leaves only a combination of $E_{ij}^2$ and $B_{ij}^2$: these are the only parity-even operators with two curvatures and no further derivatives that do not vanish by the vacuum equations, $\int\mathcal R$ and $\int R_{\mu\nu}v^\mu v^\nu$ vanish in a vacuum field, and operators with additional time derivatives have a higher dimension. The coefficients are therefore the same for a wave as for a static tide, and so is the total dependence on $\mu$, which is compensated by $\lambda_X(\mu)$ with the $\beta$ function (2). The massless amplitude contains no other scale than $\omega$, so $\mu$ enters it as $\ln(\mu/\omega)$, and $\lambda_X$ in (11) is replaced by $\lambda_X(\omega)$ up to a constant. This gives (4). **[Note E3]** The counterterm of $\lambda_X$ alone would not be enough: its pole is $\frac16C_{\rm near}+\frac18A$ and, with the scaling $R^{6\epsilon}$ of the loop, would give $\frac{968}{75}$ instead of $\frac{2056}{225}$ for the graviton and the electric tide. The difference $\frac14\alpha\hat c$ comes from $\mathrm{GB}_D$. The same conclusion follows without counterterms. A logarithm of $r_h$ can only come from distances $r_h\ll r\ll1/\omega$. There the wave is a tide with an electric and a magnetic part $E_{ij}(t)$, $B_{ij}(t)$ that varies slowly compared with the fluctuations of frequency $\xi\sim1/r\gg\omega$, so the static coefficients apply. […]

For gravitons and photons the angular dependence is that of a contact term, polynomial in the momentum transfer. The amplitude at the same order $\hbar G^4M^3\omega^4$ also contains infrared logarithms: the universal soft-graviton factor multiplies the classical amplitude, and the Coulomb phase multiplies the quantum amplitudes of lower order in $GM$. They depend on the infrared resolution and must be divided out, as in any gravitational scattering problem. I did not compute the full amplitude; the claim is about the coefficient of the ultraviolet (worldline) logarithm. […]

*Lower orders in $GM$.* By power counting, one-loop quantum corrections contribute to $\delta_2$ at orders $(\ell_{\rm pl}\omega)^2(GM\omega)^k$ with $k=1,2,3$. The terms $k=1,2$ are larger than (4) at low frequency. They come from the long-range field of the body. At $k=1$ the only worldline operators of the right dimension are $\int\mathcal R$ and $\int R_{\mu\nu}v^\mu v^\nu$, which vanish for a vacuum wave, and at $k=2$ there is none. […] So these terms contain neither $\ln r_h$ nor a tidal coefficient. The first $\ln r_h$ appears at $k=3$. The frequency dependence $\omega^5\ln\omega$ alone does not identify the term (4), because the infrared logarithms at the same order have it too. The coefficient of $\ln r_h$ at fixed $\omega$ and fixed infrared scale does.

*Sign.* $\beta_E$ and $\beta_B$ are positive, so $\lambda(i\xi)$ grows with the Euclidean frequency $\xi$. For a passive system with spectral density $\rho\ge0$, $\lambda(i\xi)=\int_0^\infty d\omega'\,2\omega'\rho/(\omega'^2+\xi^2)$ would decrease. This is no conflict with unitarity. The probability that an $\ell=2$ graviton is converted into two quanta in the field of the body begins at order $(\ell_{\rm pl}\omega)^2(GM\omega)^2$, one order below the logarithm, and positivity constrains that leading term only.

**Two-body potential.** For a static companion of mass $M'$ at distance $r$, $E_{ij}E^{ij}=6G^2M'^2/r^6$, and graviton and photon loops give

$$V(r)\ni\frac{3C_E}{\pi}\,\frac{\hbar G^5M^3M'^2}{r^6}\ln\frac r{r_h}+(M\leftrightarrow M').$$

Since $\lambda_E$ decreases logarithmically towards the infrared, "the" static Love number is not a constant in quantum gravity; a scale has to be quoted with it.

**Size.** $(\ell_{\rm pl}/r_h)^2\approx3\times10^{-77}$ for a solar mass, so the effect is of conceptual interest only.
