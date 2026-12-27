# Referee report, round 1, step B: exact waves, formula (1), final solve for the two charges

Document: `/workspace/reviews/solution_as_reviewed_round1.md` (line numbers refer to this file).
My scripts: `/workspace/reviews/scratch_b/`. All of them are my own code. I read the author's scripts only after my own tests of the KIDs, the flux, Lemma 5.2 and formula (1) had been written and run. I then re-ran the author's checks 4, 5 (run C) and 7; they reproduce the recorded output.

**Verdict: PASS.** I was asked to assume that this step has a gap. I looked for one and did not find it. The only findings are six TYPO-level remarks on notation and on the description of the checks; none touches the argument.

This verdict takes Proposition 4.2, Lemma 4.3, Lemma 2.2 (exactly two KIDs) and, for Section 6.4, Lemmas A.3, A.4 and Section A.5 as given.

## 1. Items checked

| # | Location | What I did | Verdict |
|---|---|---|---|
| 1 | 2.1, (2.1)–(2.3) | Recomputed by hand, with the trace terms and the factor $-\frac12$ in $\mathcal M_j=-\frac12\sqrt g J_j$. Compared (2.1) with the TeX source of gr-qc/0301073. | CORRECT |
| 2 | 2.2, (2.4)–(2.6) | By hand: sign of $\beta$ and $K$, behaviour at $S$ and at the axis. Exact rational evaluation of $\mathcal H,\mathcal M_j$ at three points for $(m,a)=(1,\frac35)$ and two points for $(\frac75,-\frac45)$: all exactly 0. | CORRECT |
| 3 | 2.3, (2.7)–(2.9) | Derived by hand. Tested with arbitrary $(N,Y)$, an arbitrary non-diagonal, non-vacuum background and arbitrary $(h,p)$ (Lemma 5.2 uses (2.7) away from the KIDs): both sides agree to $6\cdot10^{-53}$ (`b7_green.py`). | CORRECT |
| 4 | (2.10) | Different route: brute-force linearization of (2.2), formal adjoint by the Euler operator, exact rationals. All 12 components vanish for $k_1$ and for $k_2$. With the wrong sign of $\beta$ the test fails, so it has teeth (`lin.py`, `b1_kid.py`). | CORRECT |
| 5 | (2.11), Lemma 2.1 | By hand. The lemma is applied to $V^{(2)}$ and $V_i$ (compact support) and to $\mathsf W$ (flat on $\partial\Omega$); all are covered. | CORRECT |
| 6 | $p=-ma$ | Exact antiderivative in $z$ for symbolic $m,a,r$: $p=-ma$ at every $r$. It is minus the usual $J$, as stated (`b9_spin.py`). | CORRECT |
| 7 | 5.1, R1 (5.3) | Derived from the Gauss equation and the formula for $\mathrm{Ric}(\nu,\nu)$. | CORRECT |
| 8 | 5.1, R2 (5.4), (5.5) | Every line by hand, including the vanishing of the trace and of the cross terms with $P_*$, and $\mathcal M_{r,1},\mathcal M_{z,1}=O(1)$ (not $O(n)$). | CORRECT |
| 9 | (5.6) | By hand. Numerically $|S_n|$ is constant in $n$. | CORRECT |
| 10 | Lemma 5.2 (a), (b) | I did not use (5.8): I transposed my own $L_n$ by integration by parts. The $24\times24$ matrix contains only the powers $n^0,n^{-1},n^{-2}$, and $\mathbf M_\infty$ splits into an $f$-block and an $X$-block, as claimed. | CORRECT |
| 11 | Lemma 5.2 (c), (d) | The symbol argument, including (5.9), by hand. In an orthonormal frame the smallest singular value of $\mathbf M_n$ on the document's tubes is $0.2855$ (ring 1) and $0.0028$ (ring 2), stable from $n=10$ to $10^5$ (`b3_prolong.py`). | CORRECT |
| 12 | Lemma 5.2 (e), (5.7) | By hand, with the sign of the derivative terms in (5.11). In exact arithmetic over $\mathbb Q(i)$, $L_n\mathcal R_nS-S=0$ at three points, two of them inside the document's tubes (`b11_exact.py`). Support, smoothness and reality are clear from (5.11), (5.12). | CORRECT |
| 13 | 5.3, (5.12), (5.13) | Measured with a $C_c^\infty$ bump: $n^2\|h_c\|_{C^j}$ and $n\|p_c\|_{C^j}$ ($j\le2$) and $n\|V_n-V_{\rm raw}\|_{H^1\times L^2}$ stay bounded in $n$ (`b10_norms.py`). | CORRECT |
| 14 | 5.4, (5.14) | By hand: the factor $\frac12$, the sign, and the term $D\Phi_*V^{(2)}$, which has zero charge. | CORRECT |
| 15 | 5.5, (5.15) | All constants by hand: $16\pi$, $8\pi$, the factor 2 in $2\beta\mathcal M_\phi$, the average $\frac12$. Two further derivations are in Section 2. | CORRECT |
| 16 | 5.6, (5.16) | By hand, term by term. The constant does not depend on $n$. | CORRECT |
| 17 | Formula (1), both signs | Own numerical experiment, Section 2. | CORRECT |
| 18 | 5.7, table | Exact fractions: $\kappa_1=-\frac{2475}{16861}$, $\kappa_2=\frac{2280}{48413}$, sum $-\frac{81379095}{816291593}=-0.09969<-\frac1{11}$. On the tubes with $\delta=10^{-3}$, $|N/X+s_i\beta-\kappa_i|\le0.0031$, well inside the allowed $0.01$. | CORRECT |
| 19 | 5.7, (5.18), (5.19) | Worst case allowed by the stated errors: $e_1+e_2<-0.077<0$, and $8.2<c<13$. | CORRECT |
| 20 | 6.1, Lemma 6.1 | (i) Exact integration in $z$ of $B^r$ at $r=\frac{181}{100},3,20,1000$: $\int B^r\,dz=-8$ and $0$ exactly, so the fluxes are $-16\pi$ and $0$. (ii) No Green identity: the nonlinear constraint densities of the interpolated data, integrated directly, give $\mathcal P/\varepsilon=(-1+0.088\,\varepsilon,\,0)$ (`b2_flux.py`). | CORRECT |
| 21 | 6.2, use of Prop. 4.2 | Base data smooth on $\overline\Omega$; $C^6$-distance $O(\sqrt\varepsilon)$; residual supported in $\mathcal C$, since $r_1-\delta\ge1.8026>1.8015$ and $r_2+\delta<21$; residual $O(\varepsilon)$ in $C^3$. All hypotheses hold uniformly in $\xi$. | CORRECT |
| 22 | 6.2, (2) | Every cross term by hand (interpolation–wave, wave–$\mathsf W$, $\mathsf W$–$\mathsf W$, wave–wave): all are $O(\varepsilon^{3/2})$ or zero. End-to-end test in Section 2. | CORRECT |
| 23 | 6.3, final solve | $\mathfrak L(-1,0)=(1,1)$; $G_\varepsilon(Q)\subset Q$; degree $\det(-\mathrm{Id}_2)=1$; Lemma 4.3 then removes the projection residual; gluing at $r_a$ and $r_b$ is smooth because $\mathsf W$ is flat there. | CORRECT |
| 24 | 6.3, item 5 | The interpolation inequality together with Prop. 4.2, item 4, gives $O_k(\sqrt\varepsilon)$. | CORRECT |
| 25 | 6.4 | By hand: $\mathcal G=\partial_\tau\mathcal G=0$ at $\tau=0$; (6.7); (6.8) with signs; block-triangular derivative; $\tau^2y$ lies in the ball of Lemma A.4. | CORRECT |
| 26 | Order of choices | See Section 3. No circular dependence. | CORRECT |

## 2. Formula (1) and formula (2), independently

**Second and third derivation of (1).**
- $\mathcal M$ is bilinear in $(P,g)$. So for every compactly supported $V=(h,p)$, $q(V)_2=\frac1{16\pi}\int p^{ik}\partial_\phi h_{ik}$. For the raw wave the integrand is $\frac{s\,b^2\sqrt{g_*}}X\sin^2n\phi$, which gives $s\int d\mu_b$.
- The effective stress tensor of a high-frequency wave gives energy density $\rho=\frac{b^2}{32\pi X^2}$ and momentum density $-s\rho$ along $\hat\phi$. The Killing energy density $N\rho+s\beta X\rho$ is the first entry of (1). It also explains the sign: $s=+1$ is the counter-rotating packet, which has negative energy in the ergoregion.

**Numerical experiment** (`wavelib.py`, `b4_wave.py`). The second variation is computed from the fully covariant Riemann formula. As a test of this code, a pure-gauge perturbation gives $q=0$ and leaves $q(V_n)$ unchanged, both to $5\cdot10^{-14}$ (`b8_gauge.py`). Values are divided by $\int d\mu_b$.

| Tube | $s$ | limit in (1) | exact wave $V_n$ |
|---|---|---|---|
| $r=1.9\pm0.05$ (ergoregion) | $+1$ | $(-0.050118,\,1)$ | $n=3200$: $(-0.050100,\,1.000000)$ |
| same | $-1$ | $(0.240083,\,-1)$ | $n=3200$: $(0.240101,\,-1.000000)$ |
| ring 1, $\delta=10^{-3}$ | $+1$ | $(-0.146747,\,1)$ | $n=10^5$: $(-0.146738,\,1.000000)$ |
| ring 2, $\delta=10^{-3}$ | $-1$ | $(0.047095,\,-1)$ | $n=10^6$: $(0.047154,\,-0.999995)$ |

The observed error decreases like $n^{-2}$, better than the claimed $O(1/n)$. A tube at $r=3$ and a second Kerr background ($m=\frac75$, $a=-\frac45$) also agree, for both signs.

**End-to-end test of (2)** (`b6_end2end.py`). Setup: the document's two rings, exact waves with $n=10^6$, normalised as in 5.7 ($c=10.033$), full nonlinear constraint densities, tube 2 on the background $U_\varepsilon$. For $\varepsilon=10^{-6},\ldots,10^{-9}$ and four values of $\xi$, the charges agree with $(-1,0)-c(\xi_1q_1+\xi_2q_2)$ to $7\cdot10^{-10}$; at $\xi=(1,1)$ they vanish to the same accuracy. Two limits of this test:
- the correction $\mathsf W$ is not included; its contribution was checked only by the estimate in the text;
- the interpolation part was inserted as its limit $-1$, which row 20 confirms separately.

## 3. The points I attacked hardest

- **Does the argument need exact values that are known only up to $O(1/n)$?** No. $q_1=(e_1,1)$ and $q_2=(e_2,-1)$ have exact second entries by normalisation, and $c$ is defined from the actual $e_1,e_2$ of the exact waves. Formula (1) is used only for the signs of the second entries and for the strict inequality $e_1+e_2<0$, which has a margin of about $0.07$.
- **Terms linear in second-order corrections.** They enter only through $D\Phi_*$ of compactly supported or flat variations, and Lemma 2.1 removes them.
- **Background of the second wave.** $V_2$ is exact on $U_*$ but is added to $U_\varepsilon$. The mismatch is $O(\varepsilon)\cdot O(\sqrt\varepsilon)$, which is inside the stated remainder.
- **Projection residual.** It is part of $\Phi(U_{\varepsilon,\xi})$ and is not dropped anywhere. It is removed at the end by the exact positivity in Lemma 4.3.
- **Order of choices.** $\mathcal C$ is fixed in Section 3; the constants of Prop. 4.2 depend only on $\mathcal C$ and $b_*$. Then come the tube width, $b_i$, $n$, $V_i$, $c$, and last $\varepsilon_0$. Nothing chosen early depends on $\varepsilon$.

## 4. Findings

There is no GAP, ERROR or UNCLEAR item. All findings are severity TYPO: they affect the exposition only, not the theorem.

| # | Location | What is wrong | Repair |
|---|---|---|---|
| T1 | line 23 (table of steps) | "$b_0=(-1,0)$": the symbol $b_0$ is never defined. | Write $\mathcal P(D\Phi_*[\chi u'])=(-1,0)$. |
| T2 | line 438 | $E_1,E_2$ are not defined. | Add "$E_i$ is the first entry of $q(V_n^{(i)})$". |
| T3 | lines 157, 434 against 219, 255, 679; lines 223, 228, 512 against 437; line 91 against 118 | Symbols with two meanings: $\delta$ (tube width; radius in Prop. 4.2 and Lemma A.4), $e_1,e_2$ (KID basis; first entries of $q_1,q_2$, both used in 6.4), $p$ (momentum variation; angular momentum). The clash of $\delta$ matters most, because a reader who checks the order of choices meets both. | Rename one of each pair. |
| T4 | line 753 (check 5) | "three tubes": the script has three runs on two tubes (runs A and B are the same tube with $s=\pm1$). "Within $0.4\%$" holds only for the largest $n$ of each run; in the recorded output the energy is off by 22% in run A at $n=16$ and by 19% in run C at $n=64$. | "three runs on two tubes"; "within $0.4\%$ at the largest $n$". |
| T5 | line 755 (check 7) | "40 digits": `check_flux.py` sets `mp.mp.dps = 30`. | Write 30 digits. |
| T6 | docstrings in `verify/` | `check_wave_numeric.py` calls Lemma 5.2 "Lemma 6.1"; `check_kerr.py` calls (2.9) "(2.6)". | Update the numbers. |

## 5. What I did not check

- Proposition 4.2, the quoted Chruściel–Delay theorem and its hypothesis table, Appendix A. For Lemma 4.3 I checked only the algebra and the signs.
- Lemma 2.2 and Appendix B. If the annulus had more than two KIDs, the two charges would not suffice.
- Sections 7–10.
- The projected solve itself: I did not compute $w$ numerically.
- $n_0$ and $\varepsilon_0$ are not quantified in the document, and I did not quantify them. For the bump I used, $n\approx3\cdot10^5$ already gives an error below $1/1000$ on both rings.

## 6. Final verdict on this step

**PASS.** The exact waves, formula (1) with all constants and both signs, the ring arithmetic, Lemma 6.1 and both versions of the final solve are correct as written, and I could follow every line. The argument uses (1) only for signs and for a strict inequality with a comfortable margin, so the $O(1/n)$ and $O(\sqrt\varepsilon)$ errors cannot spoil it. The remarks T1–T6 are cosmetic.
