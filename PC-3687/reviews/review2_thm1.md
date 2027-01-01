> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked Theorem 1 (M_I):
> Sections 0, 1, 2, in the present design (17:15 UTC) of the text; line and section numbers refer to that version. The
> report is unchanged below the line, except that the container path of the run folder is removed (paths are now
> relative to the run folder) or replaced by "the run folder" (1 places; `../EDITS.md`). The reviewer's own scripts are
> in `scripts2_thm1/` (same path edits). Its session record is `../trace/subagents/review2_thm1-abd4bda3ae096f652/`. See
> `README.md` in this folder.

---

# Referee report 2 on Theorem 1 ($M_{\rm I}$): Section 0 (statement), Section 1, Section 2 of `solution.md`

Files used: `task.md`, `gj/S-Matrix_AG.tex` (= [GJ]; "l." = line of the tex file), `solution.md`, `figure1.png`; for finding F6 also `code/mi_pencil.py`, `data/mi_pencil.txt`, `data/mi_branch.txt`. No older review was opened. Own scripts: `reviews/scripts2_thm1/` (logs in `logs/`); no code of the author was imported.

---

## 1. Verdict

| Part | Verdict |
|---|---|
| **(a)** $M_{\rm I}$ is a positive S-matrix, no constant zeros | **proved as written** |
| **(b)** $M_{\rm I}$ is PIE, literal [GJ, Def. 5], $\lvert f_n'\rvert\le10$ on $D_{\rm I}$, no branch points there | **proved as written** (the proof even gives $9.6$) |
| **(c)** $f_0$ singular at $-\frac12$, branch points $t_k^*\to-\frac12$ of its continuation to $U_+$, singularity not isolated | **proved as written**; one uniformity claim, (2.14), is true but stated without a reason (F3) |
| **(d)** infinitely many branches over $0<\lvert t+\frac12\rvert<\rho$ | **proved as written**; one step is only a forward reference to Section 4 (F4) |
| "Assumption 1 is refuted" | **yes, with the standard definition of an isolated singularity**, which is the one stated in Section 1. The sentence that this is also *[GJ]'s* notion is not justified by the text of [GJ] and should be argued (F1). It can be argued; I give the evidence. |

I tried to break every step and found **no gap and no error in the proof**. For (c) I also found a second, independent proof (Section 4 below), and for Step 1 of 2.5 an independent structural reason (Pontryagin space). All numbers of the text about $M_{\rm I}$ that I recomputed agree.

---

## 2. Findings, ordered by severity

### F1 (medium; interpretation, not a gap in the proof). "Isolated singularity" is claimed to be [GJ]'s notion

*Place:* Section 1, paragraph "Singularities": "These are the usual notions, and the ones of [GJ, Sec. 2.3, 6.1]"; used in Theorem 1(c) and in Section 9.

*Problem.* [GJ] define neither "singularity" nor "isolated", and in several places "singularity" means only *a point where $f_n$ has no finite value*:
* l. 918: for IE S-matrices "the zero functions $f'_n(t)$ do not have any singularity", although Def. 5 allows them branch points $(t-t_0)^\alpha$;
* Remark 16 and its proof (l. 924–928): "doesn't have a singularity at this branch point $t_0$ but rather takes the value $f_0$";
* l. 939: "$f_n(t)$ only has singularities of the type $(t-t_i)^{-\alpha_i}$"; l. 960: "If the $f_n(t)$ is non-singular, as for the case of IE S-matrices".

What accumulates at $-\frac12$ in $M_{\rm I}$ are square-root points with *finite* values $s_k^*$. By (2.10) and the argument of 2.6, $-\frac12$ is the *only* finite point where zero functions of $M_{\rm I}$ diverge. There $f_0$ looks like $-1/(t+\frac12)$: at the points $\hat t_k$ one has $(f_++\frac12)(\hat t_k+\frac12)=-1+O(\frac1k)$, and at the branch points $(s^*+\frac12)(t^*+\frac12)=-0.919$ ($k=14$), $-0.931$ ($k=16$). $f_0$ is even single-valued on the circles $|\tau|=|\hat\tau_k|$ (Section 4). A reader with the narrow vocabulary can therefore object that "the singularity $-\frac12$ is isolated and of type $(t-t_i)^{-1}$", so that $M_{\rm I}$ violates neither assumption. The text does not answer this.

*Why the standard reading is nevertheless the right one for [GJ]* (this is what should be added, 3–6 sentences in Section 1 or after 2.5):
1. *Use of the assumption.* The proof of Remark 17 (l. 937) applies Picard's theorem to $f_n$, or to $f_n$ in the chart $(t-t_0)^m=t'$. This needs $f_n$ holomorphic in a punctured neighbourhood of $t_0$, up to a finite cover. Exactly this fails for $f_0$ at $-\frac12$, by (c) and (d).
2. *[GJ]'s own example of a violation is of the same type.* For $\mathcal M_{0,0}+\mathcal M_{\frac12,1}$ ([GJ], "Sum of Veneziano-type amplitudes") $f_1\approx-\frac1{4\pi(1/2-t)^2}$ as $t\uparrow\frac12$. For large $|s|$ the other zeros solve $\tan\pi s=\kappa\sqrt s$, $\kappa\approx2\sqrt\pi(\frac12-t)$, whose double roots $4\pi s=\sin2\pi s$ give $\kappa_k\to0$. I solved $\mathcal M=\partial_s\mathcal M=0$ for the full amplitude (not the asymptotic form) by Newton's method: $t_k^*=0.45904-0.17301i,\ 0.48924-0.09588i,\ 0.49489-0.06918i,\ 0.49932-0.02813i$ for $k=2,8,16,100$ (and conjugates), with $|t_k^*-\frac12||s_k^*|^{1/2}=0.2717,0.2777,0.2798,0.2817\to\frac1{2\sqrt\pi}=0.2821$; and $f_1$, continued from real $t<\frac12$, arrives at them (checked for $k=4,8,16$). So the point $t=\frac12$ is a divergence point at which *finite-order branch points of the same zero function accumulate*, as in $M_{\rm I}$. $M_{\rm I}$ does outside $D$ what [GJ] call a violation of Assumption 1. (Numerical plus asymptotic, not a proof; I did not examine [GJ]'s further claim that the whole interval $[\frac12,1]$ is a natural boundary.)
3. *Independence of cuts.* By Section 4, on the sheet that contains $D_{\rm I}$, $f_0$ is holomorphic in a punctured disc about $-\frac12$ minus infinitely many disjoint real slits, one in each interval $(\hat t_k,\hat t_{k+1})$, and each contains at least two branch points of $f_0$. No choice of branch cuts makes $-\frac12$ isolated.

It should also be said explicitly that finite-order branch points are counted as singularities.

### F2 (minor; wording relevant for Assumption 2). Remark 2.2 and the row "Assumption 2 in the whole $t$-plane" of Section 7

"$-\frac12$ is thus 'a branch point with infinitely many sheets'" suggests logarithmic behaviour. In fact the infinitely many sheets come from loops around the *single* points $t_k^*$, not from turning around $-\frac12$: on $|\tau|=|\hat\tau_k|$, $k$ large, **one** turn restores $f_0$ (proof in Section 4). Numerically one turn at $r=0.0885,\,0.0825$, and two turns at $r=0.1005,\,0.0925,\,0.0855$ (circle between the two points of a pair; $f_0$ is then exchanged with the zero $7.400$, $8.408$, $9.415$, i.e. the lattice zero with $k=7,8,9$). The text rightly does not count this as a counterexample to Assumption 2. *Repair:* add this sentence.

### F3 (minor; reason missing). 2.5 Step 3, (2.14): "uniformly for $t\in[-1,-\frac12]$"

This is what prevents zeros from leaving $I_k(t)$ through its ends in (γ), and no reason is given. It is true: $\sigma_k$, $N_B(\sigma_k(t),t)$ and $\partial_sN_A(\sigma_k(t),t)$ are continuous on the compact interval, the last two have no zero there (Lemma 1; simplicity). So $|G(s,t)|\ge c_k/|s-\sigma_k(t)|$ for $0<|s-\sigma_k(t)|<\delta_k$ with $c_k,\delta_k>0$ independent of $t$; the signs follow from $\partial_sG>0$. *Repair:* add this sentence.

### F4 (minor; self-containedness). 2.6, "Consequence": "(same argument as for (4.9))"

(4.9) is about $M_{\rm II}$ and $D'$. The argument transfers, but it should be written out: *Let $K\subset\{0<|\tau|<\rho_0\}$ be compact. There are $R$ and $\delta>0$ such that each zero $(s,t)$ with $t\in K$, $|s|\ge R$ lies on a zero function which is holomorphic on $|t'-t|<\delta$ (namely $s=k-t'+o(1)$). So a zero function continued along a path to $t_1\in K$ is holomorphic at $t_1$ or stays bounded near $t_1$; in the second case it has a finite limit and a singularity of finite order (Section 1). The singular points over $K$ are critical values of the projection to $t$ of the part $|s|\le R$ of the curve $\{N_{\rm I}=0\}$, which contains no line $t=$ const; they are finitely many.*

### F5 (very minor; true statements used without mention)
* 2.2: the residues are read off from (2.1), (2.2), i.e. for $\mathrm{Re}\,t<1$; all other $t$ follow by analytic continuation in $t$.
* Lemma 1: the telescoping sum needs $4^{-K}B(s,t-K)\to0$; this follows from (R1) and (2.3) for $s\ne0$.
* Lemma 2: "they are given by $f_0<f_1<\dots$": by (2.9) every zero at one $t$ continues to every other $t$, and zeros never meet. So this is an order-preserving bijection between increasing sequences, and $f_0(t)$ is the smallest zero for *every* $t>-\frac12$. Step 2 of 2.5 uses exactly this.
* 2.4: since the $f_n$ give *all* zeros over $D_{\rm I}$, the bound holds for every germ over $D_{\rm I}$ on every sheet. This is worth saying, because PIE speaks of "every zero function".

### F6 (minor; description of numerics only). Section 8, row "speed bound (2.9), gap (2.11)"

`mi_pencil.py` truncates at size $100+t$ and uses the first $60+t/2$ eigenvalues, called "zeros" in `mi_pencil.txt`. An eigenvector with eigenvalue $s$ extends to $k\approx3s+t$, so only the lowest ones are converged: 27 of 60 at $t=0.5$ (the 60th is wrong by 19), 31 of 62 at $t=5$, 46 of 70 at $t=20$, 66 of 80 at $t=40$, 86 of 90 at $t=60$ (tolerance $10^{-6}$). The quoted extreme values are not affected, because they come from converged modes; I reproduced them ($2.9058$, attained by $f_0$ at $t=60$; gaps $0.582,0.615,0.333,0.180,0.0969$ for $k=1,\dots,5$ and $3.470\cdot10^{-6}$ for $k=20$). *Repair:* restrict to $s<(n-t)/3$ or say so.

### F7 (cosmetic)
* "Idea" (start of Section 2): "collides with all the other zeros"; Remark 2.1: "passes all $\sigma_k$". Correct is: with all sufficiently large ones (numerically $k\ge6$).
* Sign convention: the literal Def. 3 asks for $\mathrm{Res}_{s=m^2}M>0$, which $M_{\rm I}$ satisfies. [GJ]'s own normalisation of the Veneziano amplitude has residue $-1$ at $s=-1$. Nothing depends on this, since $\pm M$ have the same zeros.

---

## 3. Step-by-step verdicts (everything below was re-derived by hand)

**Section 1.** Numerator, definition of zero functions, quotations from [GJ] and `task.md`: correct (the quotations are literal). "Finite limit $\Rightarrow$ isolated and of finite order": correct (Weierstrass, Puiseux). Notion of singularity: see F1.

**2.1**
| Step | Verdict |
|---|---|
| involution $u(v)$; (2.1), (2.2) from Euler's integral | correct ($a=-t,b=-s,c=1-w$, resp. $1-t,1-s,2-w$) |
| $N_A,N_B,N_{\rm I}$ entire, symmetric, real | correct (${}_2F_1/\Gamma(c)$ is entire in $a,b,c$ for the fixed argument $\frac14$) |
| (R1), (R2), (R3) | correct; (R3) $=$ (R2)$\cdot s$ with (R1) inserted twice |
| (2.3), $\mathrm{Re}\,s<0$ | correct (Watson, $-\log u=\frac34v+O(v^2)$; $\Gamma(1-s)$ divides out) |
| (2.3), other $s$ | correct: (R3) with $s\leftrightarrow t$ gives exactly the stated recurrence; the second term is $O(\lvert t\rvert^{\mathrm{Re}s-1})$ against $\lvert t\rvert^{\mathrm{Re}s+1}$, so each step moves the range by 1 and keeps local uniformity |
| (2.4) | correct: $\lvert w-i\rvert\ge\sigma/3$ for $i\le\sigma/2$; at most one factor with $\lvert w-i\rvert<\frac12$, compensated by $\sin\pi w$; tail $O(\sigma^C2^{-\sigma})$; $\sum c_n=(\frac34)^t$; the formula for $N_B$ from (R1) |
| (2.5) | correct |
| ranges of later use | consistent: (2.5) at $\lvert\mathrm{Im}\,s\rvert\le2$, $t\in[-1,-\frac12]$, $\mathrm{dist}(w,\mathbb Z)=\frac14$; (2.10) for $t$ in compact sets without $-\frac12$; (2.3) at $t-k$ with $t$ in a compact set |

**2.2** Residues, degrees, $h_t'=\frac{3t}4h_t/((1-v)(1-v/4))$, $na_n\ge t\,b_n$ for $t\ge0$ (one non-negative term of the Cauchy product with $\frac1{1-v}$ is kept), $R_n\ge\frac14b_n>0$ for $t\ge\frac12$: correct. $R_1,R_2$ and the resultant $\frac{185895}{131072}$: correct (exact). Both cases of "no constant zeros": correct; the consequence $N_{\rm I}(\cdot,t_*)\not\equiv0$ is what Step 4 needs.

**2.3**
| Step | Verdict |
|---|---|
| bounds for $L,C$; $Lg=e_1$; $\lVert g\rVert^2=\frac43$ | correct. (Closed form: $C_{jk}=2^{-\lvert j-k\rvert}-2^{-(j+k)}$; useful for readers) |
| Lemma 1: domain, (2.7), (2.6) | correct (F5) |
| Lemma 1: exceptional points | correct; they are needed: at $(3,2)$ indeed $\psi=0$, $N_A=N_B=0$ |
| (2.8) | correct |
| self-adjointness, compact resolvent of $H(t)$ | correct ($\mathcal C^{\pm1/2}$ bounded, invertible) |
| Lemma 2 (1): zero $\Rightarrow$ eigenvalue, real, simple | correct ($\partial_sy\in\mathrm{Dom}$ because $\psi$ is holomorphic into $\mathrm{Dom}\Lambda$) |
| converse with the Casoratian | correct: $\alpha_0=-\sqrt{3/\tau}\,x$ is the value that turns the first row into (2.7) at $k=1$; both solutions are in $\ell^2$; $(\tilde\alpha_0,\tilde\alpha_1)\ne0$ by Lemma 1 |
| (2) integer $t$ | correct: $N_{\rm I}(s,m)=(-1)^m(m-1)!R_m(s)/\Gamma(1-s)$, simple at $s\in\mathbb N$ since $R_m(n)>0$; continuity of both zero sets gives equality with multiplicity |
| (3) speed (2.9) | correct: $\lVert b'g\rVert=\frac12\tau^{-3/2}$, $\mathcal C\ge\frac13$ |
| no divergence, labelling | correct but terse (F5) |

**2.4** (2.10), $0<\gamma\le1$, Lipschitz constant 9, $D_{\rm I}$ open, simply connected, $\supset(\frac12,\infty)$: correct. Disc argument: $|\tau|\ge\frac{31}{32}$ gives $\lVert\mathcal L'\rVert\le1.590$; $4.8R=0.15\gamma$; the points of $\mathbb N^2$ by continuity; the boundary circles have distance $\frac12\gamma$ from *all* $f_m(x)$; one zero per disc by counting along the disc in $t$; Cauchy: $4.8R/(R/2)=9.6$. Gluing: discs with real centres that intersect have convex, conjugation-symmetric intersection, hence real common points, and there $F_n=f_n$; the identity theorem finishes. All correct. So all germs over $D_{\rm I}$ are covered and the bound is uniform in $n$.

**2.5**
| Step | Verdict |
|---|---|
| (2.13), both parts | correct |
| (E1), (E2) | correct ((E2) even gives $\lvert G\rvert\le3/(3+\lvert s\rvert)$) |
| Step 1 | correct. $F$ is holomorphic near $\{\mathrm{Im}\,s\ge0\}$ by (E1); where $\mathrm{Im}F=0$ on the real axis, $\lvert s+\frac12\rvert\le1$ and $\mathrm{Re}F\ge\frac12$; increments $\pi+\pi$. Independent reason: (2.8) is an algebraic identity in $\sqrt\tau$, valid for all $\tau\ne0$; for real $t<-\frac12$ the pencil is self-adjoint for a metric with *one* negative square, so there is at most one non-real pair |
| Step 2 | correct; $f_0'>0$ on $(-\frac12,0)$, so $f_0$ has $\mathrm{Im}>0$ above it and equals $f_+$ by uniqueness |
| Step 3: $\sigma_k$, $N_B(\sigma_k,t)\ne0$ | correct |
| (2.14) | correct but the uniformity needs a reason (F3) |
| (α), (β) | correct; $F(S\pm\frac14)=\mp\frac1{4S}+O(S^{-2})$ re-derived, constants uniform in $k$ |
| (γ) | correct (the zero set over the compact $t$-interval is compact; if all zeros were simple it would be a covering with constant number of points) |
| Step 4 | correct: $\partial_tF>0$; $h\not\equiv$ const by 2.2; the $q$ directions solve $e^{iq\theta}=\pm i$, so none is real, gaps $\le\pi$, at least one points upwards; $t^*+i\eta\in U_+$. By Step 1 even $q\le3$ |
| Conclusion | correct: for every $\rho$ the germ is singular at some $t_k^*$ with $0<\lvert t_k^*+\frac12\rvert<\rho$, reached inside $U_+\cap\{\lvert\tau\rvert<\rho\}$. Non-isolated in the usual sense: **yes**. In the sense of [GJ]: yes in substance, see F1 |

**2.6** $K(x)\ge\frac13$, perturbation $\le3\rho_0<\frac18$, inverse $\le8$, $|G|\le24$ (sharper: $\lVert C^{-1/2}g\rVert^2=\frac43$, hence $|G|\le8$), zero-free region, Rouché: correct. "Consequence": correct, see F4. End of proof: correct (shrinking $\rho$ keeps the number of germs finite; the symmetric functions are invariant because loops permute the set of all continuations; Riemann first at the points of $\Sigma'$, then at $\tau=0$; the germs are distinct, so the discriminant is $\not\equiv0$ and has finitely many zeros in $|\tau|\le\rho/2$; since $s_k^*\ne s_1$, $t_k^*$ stays a branch point of $1/(f_0-s_1)$).

---

## 4. A second, independent proof of (c); behaviour on the sheet of $D_{\rm I}$

Let $k$ be large, $\hat t_k$, $S$ as in (β).

*(i) $f_+$ extends holomorphically to $\hat t_k$, and $f_+(\hat t_k)$ is real, in $(S-\frac14,S+\frac14)\subset I_k(\hat t_k)$.* By (2.5) and Cauchy's estimate on discs of radius $\frac18$, $\partial_sG=O(S^{-2})$ on $[S-\frac14,S+\frac14]$, so $\partial_sF=\hat\tau+O(S^{-2})<0$ there. $F$ changes sign from $+$ to $-$, so there is exactly one zero, and it is simple. Since $\partial_tF>0$, its derivative in $t$ is $-\partial_tF/\partial_sF>0$; so for $t$ slightly above $\hat t_k$ it has $\mathrm{Im}\,s>0$ and is $f_+$ by Step 1.

*(ii) $f_+$ has at least two branch points in $(\hat t_k,\hat t_{k+1})$.* Suppose there is at most one, $t_0$. On $[\hat t_k,t_0)$ $f_+$ is analytic, real near $\hat t_k$, hence real; it cannot meet $\sigma_k,\sigma_{k+1}$ because $N_{\rm I}(\sigma_j,t)=N_B(\sigma_j,t)\ne0$; so it stays in $I_k$. In the same way it stays in $I_{k+1}$ on $(t_0,\hat t_{k+1}]$. Its limit at $t_0$ (finite, by 2.6) would be $\sigma_{k+1}(t_0)$, where $N_{\rm I}\ne0$: contradiction. Singularities with finite limit are branch points of finite order.

*(iii)* By (i) and reflection, the continuations of $f_0$ through the upper and the lower half disc agree at $\hat t_k$: $f_0$ is single-valued on $|\tau|=|\hat\tau_k|$. So on this sheet $f_0$ is holomorphic in a punctured disc minus compact real slits in the intervals $(\hat t_k,\hat t_{k+1})$, which accumulate at $-\frac12$.

This avoids (γ) and Step 4. It confirms (c) and supplies the facts needed in F1 and F2. Numerically: $f_+(\hat t_k)=11.767770,\,13.830571,\,14.851107,\,16.880676,\,20.915489$ for $k=11,13,14,16,20$, imaginary part $\le2.3\cdot10^{-8}$ at angular distance $10^{-9}$ from the axis, $\partial_sF<0$; $s+t\in(k+\frac14,k+\frac34)$ from $k=13$ on.

---

## 5. Does $M_{\rm I}$ satisfy every condition? Is Assumption 1 refuted?

| Condition (`task.md`; [GJ], Def. 1–3, 5) | $M_{\rm I}$ |
|---|---|
| reality, crossing | yes, 2.1 |
| meromorphic in $s$; poles real, independent of $t$, bounded below; no accumulation | yes: exactly $s\in\mathbb N$, simple, all present |
| residue polynomial, strictly positive for $t>4m_\phi^2$; $4m_\phi^2<m_1^2$ | yes with $4m_\phi^2=\frac12<1$; proved for $t\ge\frac12$, same threshold for all poles |
| no constant zeros (assumed throughout [GJ]) | yes |
| $D$ open, connected, contains all $[m_i^2,m_{i+1}^2]$ | yes, $D_{\rm I}\supset(\frac12,\infty)$; its width is $\sim2^{-x}$, which neither definition forbids |
| $\lvert f_n'\rvert$ bounded on $D$ for all $n$ | yes, $\le9.6$ uniformly in $n$, for every germ over $D_{\rm I}$; the exception clause for branch points is not needed |
| consistency: [GJ, Lemma 4] $d_{i+1}=d_i+1$ | satisfied, $d_n=n+1$ |

Regge growth, unitarity and enhanced crossing are not part of these definitions. So $M_{\rm I}$ is a positive PIE S-matrix in both versions, and Theorem 1(c) refutes "all singularities of each $f_n(t)$ in the complex $t$-plane are isolated" in the standard meaning of the words; add the discussion of F1.

---

## 6. Numerical tests (own code; each script $\le80$ s, one thread)

| Script | Test | Result |
|---|---|---|
| `t1_formulas.py` | (2.1), (2.2) by quadrature; (R1)–(R3), crossing at 40 random complex points | $\le2\cdot10^{-31}$; $\le5\cdot10^{-57}$, $8\cdot10^{-56}$ |
| | (2.3): $\lvert t\rvert\times$ rel. error, $s=3.3-2i$, $\mathrm{Re}\,t=-20,-80,-320,-1280$ | $9.91,\,9.84,\,9.81,\,9.80$ |
| | (2.5): $\lvert s\rvert^2\lvert N_B/N_A+\frac1s\rvert$, max over $t\in[-1,2]+i[-1,1]$, $\mathrm{Re}\,s=20,\dots,320$ | $3.62,3.26,3.11,3.05,3.01$ ((2.4), (2.10) normalised errors also bounded) |
| | residues at $n=1,2,3,6,9$, three $t$ each, contour integral against $R_n$ | $\le3\cdot10^{-16}$ |
| `t11_realroots.py` | $R_n$, $n\le40$, exact: degree $n+1$; coefficients of $R_n(\frac12+y)$ positive; $n+1$ simple real roots, all $<\frac12$ (consequence of Lemma 2(2)) | all true (certified) |
| | spectrum of the pencil at $t=n\le20$ against $\{\text{roots of }R_n\}\cup\mathbb N$ | $7.5\cdot10^{-14}$ |
| `t2_operator.py` | (2.6), (2.8) at 6 points, 300 bit, incl. $(3,2)$ and $(2.2,3)$ | $\le8\cdot10^{-86}$ |
| | zeros of $N_{\rm I}(\cdot,t)$, $s<9.4$, against eigenvalues, $t=-0.42,-0.2,0.5,1,2,3.37,5$ | 80 zeros, 80 eigenvalues, difference $\le9\cdot10^{-15}$ |
| `t5_DI.py` | $\max\lvert f_n'\rvert$ on $[\frac12,21]$; ratio to (2.9); Lipschitz constant of $\gamma$ | $2.807$; $0.931$; $1.03$ (claimed $\le9$) |
| | 250 random complex $t\in D_{\rm I}$, 9158 converged zeros | displacement $\le0.545\cdot4.8\lvert\mathrm{Im}\,t\rvert$; $\lvert f_n'\rvert\le2.62$ |
| `t6_misc.py` | nearest complex branch points for $\mathrm{Re}\,t>\frac12$ | $\lvert\mathrm{Im}\,t^*\rvert\ge61.9\cdot\frac{\gamma}{64}$: far outside $D_{\rm I}$ |
| | (2.13), (E1), (E2) at 45 random points | relative errors $\le5\cdot10^{-16}$, no violation |
| | $4S\,F(S\mp\frac14,\hat t_k)$, $k=16,60,200$ | $0.257,-1.417$; $0.820,-1.096$; $0.947,-1.028$ ($\to\pm1$) |
| `t3_steps.py` | Step 1: argument principle, 30 random $t\in U_+$; Step 2: $f_0(-\frac12+\tau)$, $\tau=0.1,0.01,0.001$ | always 1 zero; $-11.26496,\,-101.46671,\,-1001.49652$ |
| | Step 3: zeros in $I_k$ at $\hat t_k$ and at $-\frac12$ | 3 and 1 for $k=10,12,16,24$ |
| `t15_pontryagin.py` | Step 1 by the pencil (2.8), used for all $\tau\ne0$ | exactly one eigenvalue with $\mathrm{Im}\,s>0$ for 1500 of 1500 random $t\in U_+$ (500 of them close to the segment $(-1,-\frac12)$); at most one non-real pair for 1500 real $t\in(-1,-0.54)$ |
| `t9_certify.py`, `t18_sigma.py` | ball arithmetic: two points $s_1<s_2$ of $I_k$ with $F(s_1)>0>F(s_2)$ for some $t_a<-\frac12$ | certified for **every** $k=6,\dots,40$. The $\sigma_k$ are the eigenvalues of $C^{-1/2}(\Lambda-t)C^{-1/2}$; numerically $\lvert\sigma_k(t)+t-k\rvert<\frac18$ on $[-1,-\frac12]$ for all $k\ge3$, one per $k$ (so $k_0=3$). With (α), (2.14) this gives a multiple zero for each of these $k$ |
| `t4_branch.py`, `t9`, `t10` | branch points by own Newton | $(s^*,t^*)=(9.6279099641,-0.5849267399)$, $(7.7553453097,-0.5973722662)$; all entries of the table in Section 8 for $k=6,7,8,10,12,14,16$ reproduced; $\partial_s^2N_{\rm I}\ne0$, so $q=2$ |
| | $f_0$ from $t=0.6\in D_{\rm I}$ along the real axis and through $U_+$ to $t^*+10^{-8}i$, 11 branch points | $\lvert s-s^*\rvert$ agrees with $\sqrt{2\eta/\lvert h''\rvert}$ to $\le0.8\%$, e.g. $2.606\cdot10^{-4}$ against $2.601\cdot10^{-4}$ at $t^*=-0.5849267$ |
| | monodromy at $-0.5973723$ and $-0.5849267$ | one turn exchanges two zeros, two turns restore |
| `t7_sheets.py`, `t14_alt.py`, `t8_scan.py` | circles about $-\frac12$; $f_+(\hat t_k)$; number of zeros in $I_k(t)$, $t\in(-1,-\frac12)$ | see F2 and Section 4; the number of zeros in $I_k$ is constantly 1 for $k=2,\dots,5$ and changes $1\to3\to1$ for $k=7,\dots,10$ (grid step $0.005$) |
| `t10_extra.py`, `t12`, `t13` | Section 8: speed, gaps, truncation | see F6 |
| `t16_gj_example.py` | [GJ]'s own example at $t=\frac12$ | see F1 |
| `t17_largezeros.py` | bound $\lvert G\rvert\le24$ of 2.6 | max $0.65$ over 1795 points |

Two of my own tests were first wrong and were repaired: NaNs hid the check of (2.13), and too large steps produced false monodromy. The numbers above are from the corrected scripts.

---

## 7. What was verified how

* **By derivation:** every formula and every inference of Sections 1 and 2.1–2.6 as listed in Section 3; the second proof of (c) in Section 4; the table in Section 5; that $-\frac12$ is the only divergence point.
* **Only numerically:** the individual values in Section 8 of the text; "two branch points for each $k\ge7$, one for $k=6$, none for $k\le5$"; the distance "about $2^{-k}$" in Remark 2.1; gap $\approx3.6\cdot2^{-k}$; the statements on [GJ]'s example in F1.2 (numerics and asymptotics).
* **Not checked:** Theorems 2 and 3 and Sections 3–7 (read in part, around (4.9), in 6.3 and in the table of Section 7, but not refereed); the author's code (not run); the numbering of the published JHEP version; claims about novelty.
