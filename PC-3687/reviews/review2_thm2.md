> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked Theorem 2 (M_II):
> Sections 0, 1, 3, 4, 5, in the present design (17:15 UTC) of the text; line and section numbers refer to that version.
> The report is unchanged below the line, except that the container path of the run folder is removed (paths are now
> relative to the run folder) or replaced by "the run folder" (1 places; `../EDITS.md`). The reviewer's own scripts are
> in `scripts2_thm2/` (same path edits). Its session record is `../trace/subagents/review2_thm2-a188de79c7b9f6c29/`. See
> `README.md` in this folder.

---

# Review 2, Theorem 2 of `solution.md` (Sections 0, 1, 3, 4, 5)

Read: `task.md`, `gj/S-Matrix_AG.tex`, `solution.md`. Not read: the older reviews, the author's code. (I grepped `data/mii_real_bp.txt` once, after my own computation, to trace finding 8.)
"D" = verified by my own derivation, "N" = verified numerically with my own code (`reviews/scripts2_thm2/`), "–" = not checked.

## 1. Verdict

| Part | Verdict |
|---|---|
| Theorem 2(a) (positive S-matrix) | **proved as written** (D, N) |
| Theorem 2(b) (PIE on $D_{\rm II}$, finite-order singularities) | **proved as written on $D_{\rm II}$, in the sense of the problem statement.** The stronger intermediate claim "(PIE) for all $t\in D'$" needs a one-word fix (finding 2); three one-line additions are advisable (findings 3, 4, 9) (D, N) |
| Theorem 2(c) (isolated branch point of infinite order at $-\frac12$) | **proved as written**; one sentence should be added in Step 3 (finding 5) (D, N) |

I tried to break every step and found no gap that endangers a statement. The one point of substance is not a gap in the proof but the *scope*: everything depends on the clause "away from finite-order algebraic branch points" (finding 1).

**Answers to the specific questions.**

* *Is $f_0$ a zero function to which (PIE) applies, and is $-\frac12$ reached from $D$?* Yes. For $\frac12<t<1$, $(f_0(t),t)$ is a simple zero over $D_{\rm II}$, so its germ is one of the germs of (PIE). By Step 1 of Section 5 it is real analytic on $(-\frac12,1)$, so $-\frac12$ is reached along the real axis without leaving the sheet. With the cut convention that [GJ, Sec. 2.3] use in their examples (no cut at $t=0$, cuts directed away from the origin) this is the principal sheet of $f_0$.
* *Does $M_{\rm II}$ satisfy every condition of `task.md`?* Yes: reality, crossing, meromorphy on $\mathbb C^2$ (no accumulation point), poles $n\in\mathbb N$ with $4m_\phi^2=\frac12<m_1^2=1$, residues polynomial and positive for $t\ge\frac12$, no constant zeros, PIE on the open connected set $D_{\rm II}\supset[1,\infty)$ with a bound that is even uniform in $n$. (Consistency: [GJ] show that the degrees of the residues of a PIE S-matrix grow by exactly 1; here the degree is $n+1$.)
* *Is Assumption 2 refuted?* Yes for PIE as defined in `task.md`. No conclusion for the literal text of [GJ, Def. 5]; see finding 1.

## 2. Findings, ordered by severity

**1. (Scope; disclosed, but not completely.) The function that violates Assumption 2 is itself unbounded in derivative on $[m_1^2,m_2^2]$.** Place: Theorem 2(b), Section 5 Step 1 ("one of the zero functions to which (PIE) applies"), Section 7 table, Section 9.
The text says that $M_{\rm II}$ has square-root branch points on the segments $[n,n+1]$. It does not say that $f_0$ is affected. Following $f_0$ from $(\frac12,1)$ along the real axis I find that it runs into
$$t^*=1.5595059047,\qquad s^*=-0.3851652459,\qquad N_{\rm II}=\partial_sN_{\rm II}=0$$
($f_0'=0.96,\,2.4,\,8.1,\,18.2$ at $t=1.54,\,1.555,\,1.559,\,1.5594$; one turn around $t^*$ exchanges two zeros, two turns restore them). So in the literal reading "$|f_i'|$ is bounded within $\mathcal D$ for all $i$" PIE fails already for $f_0$, for *every* admissible $\mathcal D$, because $t^*\in[1,2]\subset\mathcal D$. The literal version of the question for Assumption 2 stays open, as Section 9 says.
*Repairs.* (i) State this for $f_0$ explicitly. (ii) The text undersells its reading; there is a stronger argument than the sentence below Def. 5. [GJ] themselves treat recombinations at real $t$ as compatible with PIE and IE: Lemma "PIE without accumulating poles is NIR" and the text after it ("Any zeros of $\tilde S_i$ that could potentially recombine are confined within $C$, and these are finitely many"), the clause "if the IE S-matrix is also NR" in the Regge theorem, and the footnote on branch cuts along the real axis in Sec. 3.1. A recombination of two real zeros at real $t$ is a finite-order branch point with $|f'|=\infty$; in the literal reading PIE would trivially give NR and these statements would be pointless. This strongly suggests that the reading of `task.md` is the intended one.

**2. (Minor; one-word fix.) $m_0$ is defined over $D'$ but used on $\overline{D'}$.** Place: Section 4, Step 4, first paragraph and last bullet. The multiplicities are bounded "for $t_j\in D'$", $m_0$ is the largest one, and then "multiplicity $m\le m_0$" is used at $t_\infty\in\overline{D'}$. On $\partial D'$ the multiplicity could be larger, and then $\kappa=\max(\frac12,1-\frac1{m_0})$ would be too small near that point. *Repair:* define $m_0$ over $\overline{D'}$; Steps 1–3 hold verbatim there, since the open $\frac1{16}$-discs about points of $\overline{D'}$ lie in $D^*$. Theorem 2(b) itself is not affected: it needs only $t_j\in D_{\rm II}$, so $t_\infty\in\overline{D_{\rm II}}\subset D'$.

**3. (Minor omission.) Case $t_j=t_j^*$.** Place: Step 4, second bullet. (B) gives a derivative bound only for $t_j\ne t_j^*$. *Add:* if $t_j=t_j^*$, the zero set near $(s_j,t_j)$ is the graph $\theta=\mathcal T_j(\omega)$ with a simple critical point of $\mathcal T_j$ at $\omega_j$, so no holomorphic germ in $t$ passes through it; the $f_j$ are holomorphic germs, hence $t_j\neq t_j^*$ and $r_j\le|t_j-t_j^*|$.

**4. (Minor omission.) Use of Lemma 4.** Place: Step 4, last bullet. $r_j$ may exceed the $r_0$ of the Weierstrass polynomial, and one must know that $f_j$ stays a root of it. *Add:* let $\Delta$ be a disc about $s_\infty$ with $N_{\rm II}\ne0$ on $\partial\Delta\times\{|t-t_\infty|\le2r_0\}$. For large $j$, $f_j$ cannot leave $\Delta$ on $|t-t_j|<\rho_j:=\min(r_j,r_0)$, so Lemma 4 applies with $\rho_j$, and $\rho_j^{-(1-1/m)}\le C\,r_j^{-(1-1/m)}$ because $r_j\le1$.

**5. (Minor omission.) Range of $f_0=-\zeta(\log\tau)^2$ and choice of $\rho$.** Place: Section 5, Step 3. The identity is shown only when $\sqrt{-f_0}\ge\ell_0$, i.e. for sufficiently small $\tau>0$, not for all $0<\tau<\rho$. *Add:* "hence on $(0,\rho)$ by the identity theorem". Also list the conditions on $\rho$: $\rho\le\frac18$, $\ell_0-1\ge\max(R_3,1)$, $C\ell_0^{-1/2}\le\frac12$, $\frac12\log\frac1\rho-C>\ell_0+1$.

**6. (Incomplete remark, and an objection to pre-empt.) Branch points in $D_{\rm II}$.** Place: Remark 4.1. Only the real ones ($k$ even) are mentioned. There are also non-real ones, some very close to the segments: $t^*=3.860079\pm0.013691i$ ($s^*=-0.27626\mp0.07091i$), $t^*=5.941652\pm0.172098i$. For large $\mathrm{Re}\,t$ they occur for every $k$: (4.6), (4.7) give $\mathrm{Im}\,s^*\cdot\log T\equiv\pi k+O(1/\log T)\pmod{2\pi}$ up to the phase of $E/\Gamma(1-s)$, so $D_{\rm II}\cap\{|\mathrm{Re}\,t-k|<\frac12\}$ contains about $\frac{\log T}{4\pi}\to\infty$ of them (e.g. $t^*-2\cdot10^6=0.8397\pm0.2198i$; $\pm0.1646i$ at $2\cdot10^8$). A reader may then suspect that "bounded away from the branch points" is vacuous for $\mathrm{Re}\,t\to\infty$. It is not: (4.8) contains the factor $|\Lambda_j|^{-1/2}$ that is thrown away in its last step. *Suggestion:* keep it. The proof gives, for $T$ large, $|f'|\le C\,(1+(r\log|t|)^{-1/2})$, so exceptional discs of radius $c/\log|t|$ suffice.

**7. (Claim about numerics slightly inaccurate; harmless.)** Place: Section 0 ("the only computer-algebra input is ... two resultants") and 3.1 (values). 3a and 3b also use $\beta(\frac14)<0.976$, $\beta(-\frac18)<0.603$ without proof. The values are right ($0.97499$, $0.60279$), but they are not needed: (3.2) gives $\beta(\frac14)\le\frac43$, $\beta(-\frac18)\le\frac89$, hence $|r|\le0.755+0.177+o(1)<0.94$ in 3b (so $0.06\le|E|\le1.94$; only two-sided bounds are used afterwards), and in 3a the first term is $\ge\frac38(1-0.504)-o(1)>0.18>0.067$.

**8. (Cosmetic numbers.)** Remark 4.1: $s^*=-0.365$ and $0.012$ should be $-0.364$ ($-0.36427$) and $0.013$ ($0.01272$). Section 0: $\beta$, $f$ are not "elementary" functions ($\psi$ and $U$).

**9. (Clarity.)** "Singularities over $D'$": (i) "critical values of the projection" must refer to the *reduced* curve (on a multiple component $\partial_sN\equiv0$); (ii) the path may leave $D'$, only its end part matters, and that part must lie in the disc of radius $\frac1{16}$ (true, since the path converges to $t_1$).

## 3. Step-by-step

### Section 1 (conventions)
Correct. The quotations from Def. 5 and the text below it are exact. The statement "finite limit $\Rightarrow$ isolated and of finite order" is Weierstrass plus Puiseux. The limit set of a zero function at $t_1$ is a connected subset of the totally disconnected set $\{N(\cdot,t_1)=0\}\cup\{\infty\}$, hence a point; so singular means finite order or $f\to\infty$.

### Section 3.1
* Series, residues $(-1)^n$, (3.1), (3.2) (valid for $\mathrm{Re}\,s<2$; $|q|\le\frac12$ for $\mathrm{Re}\,s\le1$): correct (D, N).
* $\kappa_n=L^{(5/2)}_{n-1}(1)$, residue $-\kappa_n$, $f=\Gamma(1-s)U(1-s,\frac72,1)$: correct (D, N). The quoted values of $\beta$ are right (finding 7).
* Lemma 3(i): correct.
* (3.3) and $|h|=\sqrt e\,d^{-7/2}e^{-(1-|z|^2)/(2d^2)}$: correct; $\sup_d$ gives $C(1-|z|)^{-7/4}$.
* Lemma 3(ii): correct, uniform for $\mathrm{Re}\,\zeta\ge1$. The rotated integral is holomorphic in $\mathrm{Re}\,\zeta>0$ and agrees with $f$ for real $\zeta$. For $|u|\ge1$: $\mathrm{Re}\,u\ge1/|\zeta|$, contribution $\le C|\zeta|^{7/4}e^{-|\zeta|\mathrm{Re}\zeta}$, and $e^{-(|\zeta|-2)\mathrm{Re}\zeta}\le e^{-(|\zeta|-2)}$. Main term $2K_{5/2}(2\zeta)=\sqrt{\pi/\zeta}\,e^{-2\zeta}(1+O(1/|\zeta|))$; the $g_0$ error is $|\zeta|^{3/2}\,2K_{3/2}(2\mathrm{Re}\zeta)$. The true error is $O(1/|\zeta|)$.
* Lemma 3(iii), contour argument: correct. Rotating $[0,1]\cup\gamma_\pm$ to $\arg z=\pm\pi$ needs $-\frac52<\mathrm{Re}\,s<1$; elimination of $H$ gives the formula with the stated signs; both sides are holomorphic for $\mathrm{Re}\,s>-\frac52$. The path in $u$ leaves $0$ at angle $-\alpha$ ($|\alpha|\le\frac\pi4$, flat sector), passes above $0$, ends at angle $\pi-\alpha$ and goes left at height $\sin\alpha$, far from $2\pi i\mathbb Z\setminus\{0\}$. For $\alpha<0$ it crosses $u<0$, i.e. the cut of $h$; this is legitimate because $k$ continues analytically (the text says so before (ii)).
* Uniformity: $\mathrm{Re}(su-\frac1u)-\mathrm{Re}(2i\sqrt s)=-2\varrho[\sin\alpha(\cosh\lambda\cos\vartheta-1)+\cos\alpha\sinh\lambda\sin\vartheta]\le-2\varrho\cos\alpha\,E(\lambda)$, $E'=2\sinh\lambda\cos\lambda$: correct; $E\ge0.52\lambda^2$ on $|\lambda|\le\frac\pi2$, $\ge0.27e^{|\lambda|}$ beyond. Prefactor: $e^{-5\pi i/4}e^{i\pi/4}=-1$, so $T_-\sim\sqrt{\pi e}\,s\,e^{2i\sqrt s}$. Correct.
* $2|\mathrm{Im}\sqrt s|\le\sqrt2\,|\mathrm{Im}\,s|$ for $\mathrm{Re}\,s\ge0$, $|s|\ge1$, and the formula for $\sin(\pi t)f(t)$: correct.

### Sections 3.2, 3.3
* $N_{\rm II}$ entire, symmetric, real: correct.
* $\mathrm{Res}_{s=n}V=(t)_n/(n-1)!$ and $R_n^{\rm II}$: correct (D, N). $p_n\ge\frac12\sqrt n$ is $\binom{2n}n4^{-n}\ge\frac1{2\sqrt n}$.
* $|\kappa_n|\le3.2n^{5/4}$: correct. $\varrho^{-(n-1)}\le\sqrt e$; $b_0\ge0.5353$; $(7/2e)^{7/4}=1.5563$; the bracket is $\le(5.15+2.05)n^{5/4}$; times $\frac e{2\pi}$ gives $3.11$.
* Positivity: $R_n\ge\frac14n^{3/2}-0.032n^{5/4}>0$ for all $n\ge1$, $t\ge\frac12$: correct.
* No constant zeros: correct; $R_1,R_2$ and the resultant $-\frac{461057}{5120000}$ confirmed exactly. By symmetry $N_{\rm II}(\cdot,t)\not\equiv0$ for *every* $t$ (used in Section 4).

### Section 3.4
(3.4), (3.5): correct (D, N). Lemma 4: correct ($|a_i'|\le2A_0/r_0$ on $|t-t_2|\le\frac{r_0}2$; a component of $m$ discs of radius $\rho$ has diameter $\le2m\rho$; Cauchy).

### Section 4
* $D\subset D'\subset D^*$ with distances $\frac1{16}$: correct.
* **Step 1:** correct. $\sin(\pi s)\beta(s)=\pi-\sin(\pi s)\beta(1-s)$, $|\beta(1-s)|\le1/|s|$; $|\mathrm{Im}\,s|\le|\mathrm{Im}\,w|+\frac38$; $B\to0$ uniformly for $\mathrm{Re}\,s\ge\frac1{16}$, $\mathrm{Re}\,t\ge\frac38$ (bounded real parts force $|s|\to\infty$). Rouché on $|w-k|=\frac1{16}$ stays in $\mathrm{Re}\,s\ge\frac1{16}$, $|s|+|t|\ge R_1-1$; Schwarz gives $|w'|\le1$.
* **Step 2:** correct. $\Gamma(u)/\Gamma(u-t)$, $\mathrm{Re}\,u\ge\frac34$, $t$ bounded, $|u|\to\infty$: $|\arg(u-t)|\le\frac\pi2+o(1)$, so Stirling is legitimate.
* **(4.1)–(4.3):** correct; $\cosh\frac{3\pi}8=1.77803$; $\frac{\sqrt{\pi e}}{25\pi}\cdot1.7781=0.06616$; $|r|\le0.5524+0.1766<\frac34$. The Cauchy discs of radius $\frac1{16}$ stay where (4.2) holds.
* **3a:** correct; $\frac38\cdot0.658=0.2467>0.0662$; the function is holomorphic because $(s+\frac12)p$ is. $T_1$ cannot be taken below about $34$: over $D^*$ there is a double zero inside the disc at $t^*\approx33.965\pm0.359i$, $s^*\approx-0.404\pm0.097i$ (N).
* **3b, (4.4):** correct (differentiate $4G+E=0$).
* **Claim. Coverage:** after conjugation $\mathrm{Im}\,w\ge0$, $\mathrm{Re}\,u\ge\frac34$, so $\chi\in\{\infty\}\cup\{\mathrm{Re}\ge0,\mathrm{Im}\le0\}$. The cases $\infty$, non-real, $>1$, $(0,1)$, $1$, $0$ exhaust this set, and (a), (b), (c) exhaust $\chi=0$. Every sequence is covered.
  * $\chi=\infty$: correct; $\mathrm{Re}(t\psi(z))=T\log|z|+O(1)$, all arguments have $|\arg|\le\frac{3\pi}4$.
  * $\chi\notin\mathbb R$: correct; $f'\to-\frac{\log(\chi-1)}{\log(\chi-1)-\log\chi}$ (N: agrees within $0.036,\,0.012,\,0.010$ at $T=60,120,200$).
  * $\chi>1$, $0<\chi<1$: correct. In the second case Stirling is used only after reflection, for $\Gamma(w)$, $w/t\to1-\chi>0$.
  * $\chi=1$: correct. Near the negative axis only $\psi(v)=\psi(1-v)-\pi\cot\pi v$ is used. $|\pi\cot\pi v|\ge\log\frac T{1+m}-C$ gives $|\xi|\le C/\log\frac T{1+m}$. For the product I get $|\xi|\,\big(\frac{1+m}T\big)^me^{O(m^2/T)}(1+m)^C\big(\frac T{1+m}\big)^{|\xi|}$, which is the stated bound and tends to $0$ for bounded $m$ and for $m\to\infty$, $m=o(T)$.
  * $\chi=0$, (4.5): correct ($\psi(w)-\psi(t)\to0$, $|\ell|\ge\log\frac T{1+|u|}-C\to\infty$). (a) correct. (b) correct: $\mathrm B(a,T+1-a)$ is decreasing for $a\le\frac{T+1}2$, and $T\,\mathrm B(2,T-1)=\frac1{T-1}$; (4.6) and the formula for $f'(t_j)$ correct.
  * (c), (4.7): correct. $s\log t=s_j\Lambda_j+\omega-\omega_j-\theta+o(1)$, $b_j\to-e$. The solutions of $-\omega e^{1+\omega-\theta}=1$ are $\theta=1+\omega+\log(-\omega)+2\pi in$; only $n=0$ meets $|\theta|\le1$, and $\partial_\theta=-1$ there; so the zero set is one graph.
  * (4.8): correct. $\mathcal T_\infty''(-1)=-1\ne0$, so $\mathcal T_j-\theta_j^*=-q_j^2$ with $q_j$ uniformly univalent.
  * "The germ does not extend to a disc containing $t_j^*$": correct. The segment from $t_j$ to $t_j^*$ lies in the disc; along it $q_j=\pm\sqrt{\theta_j^*-\theta}\to0$, so $f'=1/\mathcal T_j'-1\to\infty$, and the identity theorem excludes an extension.
* **Step 4:** correct with findings 2–4. The four bullets exhaust all sequences; since $\kappa\ge\frac12$ and $\kappa\ge1-\frac1m$, the bound follows for all germs at all points.
* **Singularities over $D'$, (4.9):** correct, with the precisions of finding 9. The finite-order statement does not use (PIE).
* The final sentence ($C_\eta$ independent of $n$): correct, since $r\ge\min(\eta,\frac1{16})$ on $D_{\rm II}$.
* Remark 4.1: the parity argument is correct (also for non-real $s_j$, because $\Lambda_j\mathrm{Im}\,s_j\to0$ for real $t_j$); see findings 6, 8.

### Section 5
* **Step 1:** correct. $X-t>\frac12$, so $V>0$. The three derivatives are positive: $\psi(X)-\psi(X-t)\ge-\frac12\psi'(X)\ge-\frac5{6X}$; $\frac3{4X^2}-\frac1{4X^2}>0$; $\beta(t)>0$. $M_{\rm II}(-\frac12,t)=\frac1{100}f(t)>0$. Exactly one *real* zero below $-\frac12$, simple; divergence as stated.
* **Step 2:** correct, including the part near the positive real axis. There $\mathrm{Re}\,s\ge1$, $\mathrm{Re}\,\zeta\ge1$ give $|\mathrm{Im}\,s|\ge\sqrt2|s|^{1/2}$, so $\frac{\sin\pi w}{\sin\pi s}=e^{-\sigma i\pi t}(1+O(e^{-2\pi|\mathrm{Im}s|}))$ and $\frac\pi{\sin\pi s}=O(e^{-\sqrt2\pi|s|^{1/2}})$; $s^te^{-\sigma i\pi t}=(-s)^t$ with principal values. $|\beta(t)|\ge0.36$ is right (minimum $0.391$).
* **Step 3:** correct with finding 5. $\mathcal F_\lambda$ maps $\{\mathrm{Re}\,\zeta\ge\ell_0\}$ into itself and contracts; $\zeta(\lambda)$ is holomorphic; $(\zeta,\tau)$ determines $\lambda$. So $\zeta(\lambda+2\pi ij)\ne\zeta(\lambda)$, and $\mathrm{Re}\,\zeta>0$ gives different squares. Continuation along *every* path in $0<|\tau|<\rho$ is covered, because $\log\tau$ stays in $\mathbb H_\rho$; hence isolated and of infinite order.
* **Step 4:** correct.

## 4. Numerical tests (own code, from the definitions)

Evaluators: `lib2.py` (Arb, 100–2000 bits), `fast.py` (double precision, (3.4); agrees with Arb to $3\cdot10^{-13}$), `tminus.py` (own quadrature for $T_\mp$, no $U$-function). At most 4 processes, about one minute each (`t8_quad.py` at $T=200$: 101 s).

| Script | Test | Result |
|---|---|---|
| `t1_basic.py` | integral definitions of $\beta,f$ against closed forms; residues of $\beta$, $f$, $M_{\rm II}$ by contour integrals | agree to $\le7\cdot10^{-16}$ |
| | $R_n^{\rm II}(\frac12+x)$, exact rationals, $n\le300$ | degree $n+1$, all coefficients $>0$; $R_n(\frac12)\ge1.67\times$ the lower bound of 3.3 ($n<140$) |
| | $\max_{2\le n<2000}\lvert\kappa_n\rvert n^{-5/4}$ | $1.051$ |
| `t2_lemma3.py` | (3.4), (3.5) at 300 points; Lemma 3(ii), $\sup_{\mathrm{Re}\zeta\ge1}\lvert\text{rel. error}\rvert\cdot\lvert\zeta\rvert$, $\lvert\zeta\rvert=2,\dots,100$ | exact to double precision; $2.73\to2.18$ |
| `t3_lemma3iii.py` | Lemma 3(iii) against Arb; $\sup_{\lvert\arg s\rvert\le\pi/2}\lvert T_-/(\sqrt{\pi e}se^{2i\sqrt s})-1\rvert\,\lvert s\rvert^{1/2}$, $\lvert s\rvert=10^2,\dots,10^8$ | $7\cdot10^{-14}$; $2.250\to2.167$ (uniform) |
| `t12_bounds.py` | (4.1): $\sup\lvert r_0\rvert$, $\sup\lvert(s+\frac12)p\rvert$, $T=10^2,\dots,10^8$; deviation in (4.7) at $\Lambda=7.6,14.5,19.1,23.7$ | $\le0.5518$, $\le0.0661$; $1.19,0.50,0.35,0.23$ |
| `t4_scan.py` | all zeros with $-1.3\,\mathrm{Re}\,t-4\le\mathrm{Re}\,s\lesssim0.3$, $\lvert\mathrm{Im}\,s\rvert\le0.75\,\mathrm{Re}\,t+4$ for 962 random $t\in D'$ ($\mathrm{Re}\,t\le45$, about $\frac23$ with $\mathrm{Im}\,t\ne0$) | 7395 zeros; boundary winding number agrees for every $t$; $\max\lvert f'\rvert=4.48$; $\max\lvert f'\rvert\min(1,d)^{1/2}=1.12$ over zeros with $\lvert f'\rvert>1.3$, $d$ = distance to the nearest branch point |
| `t9_right.py` | zeros with $0.26<\mathrm{Re}\,s<10.3$ to $10.6$, 524 values of $t$, $\mathrm{Re}\,t\le40$ | 5368 zeros, $\max\lvert f'\rvert=1.63$ (4 count mismatches by 1, each with a zero on the window edge) |
| `t13_step1.py` | Step 1 regime, $\mathrm{Re}\,s=10^2,\dots,10^7$ | $\max\lvert f'+1\rvert=0.167,0.090,0.043,0.019,0.008,0.004$ |
| `t8_quad.py` | *all* zeros with $\mathrm{Re}\,s<0.26$ at one complex $t\in D'$ for each of $T\approx60,120,200$ | $61,120,200$ zeros = boundary count; $\max\lvert f'\rvert\le1.256$; near $\chi=1$: $\lvert f'+1\rvert\le0.034$ |
| `t5_large.py` | zeros with $-0.45\le\mathrm{Re}\,s\le0.3$, $\lvert\mathrm{Im}\,s\rvert\le3.2$ at 1000 random $t\in D'$, $\mathrm{Re}\,t=10^3,\dots,10^{11}$ | 13790 zeros; $\max\lvert f'\rvert=3.6$; $\max\lvert f'\rvert d^{1/2}$ falls from $0.34$ to $0.21$; one count mismatch (zero on the window edge); for one zero ($T\approx1.3\cdot10^{11}$) the Newton iteration for the branch point did not converge because of rounding |
| `t6_bp.py`, `t17_near_bp.py` | branch points for $T=10,\dots,2\cdot10^{12}$: $\omega^*$; $\lvert f'\rvert\,\lvert\Lambda(t-t^*)\rvert^{1/2}$ near them | $\omega^*=-0.56\to-0.98$; $0.57\to0.71$ (theory $1/\sqrt2$); all of order 2 |
| `t11_bp_real.py`, `t14_all_bp.py`, `t15_bp_hp.py` | branch points over $D'$, $\mathrm{Re}\,t<62$; monodromy of 6 of them in Arb | the 20 real points of Section 8 ($k\le40$) reproduced; non-real ones as in finding 6; one turn exchanges two zeros, two turns restore |
| `t10_f0_in_D.py` | $f_0$ followed into $D_{\rm II}$ | real axis: singular at $1.5595$; $\mathrm{Im}\,t=0.24$, $\mathrm{Re}\,t\le45$: $\lvert f_0'\rvert\le1.49$, $f_0$ moves off to the left, $f_0+t=1.19+0.34i,\ 1.12+0.33i,\ 1.07+0.31i$ at $\mathrm{Re}\,t=10,20,40$ |
| `t7_log.py`, `t7b_log_hp.py` | $f_0(-\frac12+\tau)$ | all ten values of the table in Section 8 reproduced; $2\zeta-\log\frac1\tau-c(0)=-0.332,-0.189,-0.120,-0.063$ at $\tau=10^{-12},10^{-24},10^{-40},10^{-80}$ |
| | continuation around $-\frac12$, both directions, 3–6 turns, $\lvert\tau\rvert=10^{-2},10^{-3},10^{-6},10^{-12},10^{-24},10^{-80}$ | $\zeta$ moves by $\approx\mp i\pi$ per turn, never returns; e.g. $\lvert\tau\rvert=10^{-6}$: $5.994,\ 6.009-3.207i,\ 6.052-6.397i,\dots$ |
| | (5.2): $\lvert\text{error}\rvert\cdot\lvert\zeta\rvert^{3/4}$, $\lvert\tau\rvert=\frac18$, $\mathrm{Re}\,\zeta\ge1$, $\lvert\zeta\rvert=5,\dots,80$ | $9.0\to7.5$, bounded |
| `t16_contraction.py` | $\sup\lvert\mathcal F_\lambda'\rvert$ on $\mathrm{Re}\,\zeta=\ell_0$ | $0.25$ at $\ell_0=1.5$ ($\rho=2.5\cdot10^{-3}$), $0.026$ at $\ell_0=5$; self-map holds. So $\rho\approx2.5\cdot10^{-3}$ already works (numerically, not proved) |

Arguments used (run `grid_pre.py` first): `t4_scan.py` {11,12,13,14} 200 44 55; 31 400 2 50; 32 400 4 50; 33 400 8 50. `t5_large.py` 21 3,4 150; 22 5,6 130; 23 7,8 120; 24 9,11 100. `t8_quad.py` 1 60,200; 3 120. `t9_right.py` 1 3; 2 12; 3 40. `t14_all_bp.py` 1 0 10; 2 10 24; 3 24 42; 4 42 62. The others take no arguments. Outputs of the longer runs: `out_*.txt`.

## 5. What is only numerical, and what I did not check

* Only numerical: finding 1 ($f_0$ is one of the two zeros colliding at $1.5595$), the list of branch points in finding 6, the values of $T_1$ and $\rho$. The asymptotic density in finding 6 is derived from (4.6), (4.7).
* Not checked: Theorems 1 and 3 (Sections 2, 6), the NR/NIR and Regge rows of Section 7, the author's scripts, the numbers of Section 8 other than those named above, the literature statements. The constants $C,\kappa,R_1,T_1,R_2,R_3$ are not explicit in the text, and I did not determine rigorous values.
