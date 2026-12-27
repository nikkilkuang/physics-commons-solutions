## 3. The annulus and the approximate data

```text
r = 9/5     1801/1000                                                           22
  S ───────────┼───────────── shell Ω (the data are corrected here) ─────────────┼────────►
     Kerr,     │  tube T1       ergoregion      χ: 0 → 1            tube T2      │   Kerr,
     mass 1    │  r ≈ 1.8036    r ≤ 2           for 5 ≤ r ≤ 10      r ≈ 20.208   │   mass 1−ε
               │  wave, s = +1                  (interpolation)     wave, s = −1 │   same m·a
```

*Annulus.* $r_a=1801/1000$, $r_b=22$, $\Omega=\{r_a<r<r_b\}\subset M_+$, $\overline\Omega=[r_a,r_b]\times S^2$. The ergoregion $\{\Delta<a^2(1-z^2)\}$ reaches $r=2$ on the
equator, so $\overline\Omega$ meets it.

*Outer data.* For small $\varepsilon\ge0$ let $U_\varepsilon$ be the pair $(g,P)$ of the slice $t_{\mathrm{BL}}=0$ of Kerr with mass $m_\varepsilon=1-\varepsilon$ and $a_\varepsilon=\frac{3/5}{1-\varepsilon}$, written in the same
coordinates $(r,z,\phi)$. Then $m_\varepsilon a_\varepsilon=3/5$: the signed angular momentum is that of $U_0=U_*$. Its horizon radius
$m_\varepsilon+\sqrt{m_\varepsilon^2-a_\varepsilon^2}$ is decreasing in $\varepsilon$ and equals $9/5$ at $\varepsilon=0$. So $U_\varepsilon$ is smooth on $\{r\ge r_a\}$, and smooth in $\varepsilon$.

*Interpolation.* Fix $\chi\in C^\infty(\mathbb R)$, $\chi=0$ for $r\le5$, $\chi=1$ for $r\ge10$. The interpolation between the two slices is $U_*+\chi(r)(U_\varepsilon-U_*)$; it is used in (6.2).

*Tubes.* Section 5 uses two thin tubes around equatorial circles,
$$\mathcal T_i=\{|r-r_i|<\ell,\ |z|<\ell\},\qquad r_1=\tfrac{496}{275}=1.8036\ldots,\quad r_2=\tfrac{485}{24}=20.208\ldots,\quad 0<\ell\le10^{-3}.$$
$\mathcal T_1$ lies in $\{\chi=0\}$ and $\mathcal T_2$ in $\{\chi=1\}$.

*Compact set for all sources.* $\mathcal C=\{\tfrac{18015}{10000}\le r\le21\}\subset\Omega$. It contains both tubes and $\{5\le r\le10\}$. Every constraint residual to be corrected below is supported in $\mathcal C$.

*Defining function and weights.* $x\in C^\infty(\overline\Omega)$, a function of $r$ alone, $x=r-r_a$ for $r\le r_a+\frac14$, $x=r_b-r$ for $r\ge r_b-\frac14$, and $\frac14\le x\le\frac12$
in between. Put
$$\varphi=x^2,\qquad \psi=e^{-1/x}.\tag{3.1}$$

