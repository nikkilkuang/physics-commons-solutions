> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked Theorem 1(c), (d):
> Section 1, 2.5, 2.6, in the version of 18:28 UTC of the text; line and section numbers refer to that version. The
> report is unchanged below the line, except that the container path of the run folder is removed (paths are now
> relative to the run folder) or replaced by "the run folder" (0 places; `../EDITS.md`). The reviewer's own scripts are
> in `scripts3_thm1/` (same path edits). Its session record is `../trace/subagents/review3_thm1-a79e5fe4d47f12568/`. See
> `README.md` in this folder.

---

# Referee report on Theorem 1(c), (d) of solution.md

Scope: Section 1 (paragraph "Singularities" and the italic statement), 2.5 (E1–E3, Steps 1–4, conclusion, Remarks 2.1, 2.2), 2.6 with Remark 2.3, and the ingredients (2.3)–(2.5), (2.10), Lemma 1, Lemma 2, (2.13). Notation as in the text: $\tau=t+\frac12$, $G=N_B/N_A$, $F=N_{\rm I}/N_A$. "T1", "T2", … are my own tests, `scripts3_thm1/` (no code of the author imported).

## 1. Verdict

* **(c): proved as written.** I re-derived every step and found no gap and no wrong formula. A few one-sentence precisions are listed below (C1–C6); none of them changes the argument.
* **(d): proved as written** (one half-sentence could be added, C4).
* Remark 2.3: correct, but two short justifications are missing (C1, C2).
* Remark 2.1: correct, except that the rate "about $2^{-k}$" is not the right asymptotics (C6).
* Remark 2.2: all quotations are exact, but **two sentences should be changed and one fact about [GJ] should be added** (B1–B3). This concerns the relation of (c) to Assumption 1, not the proof of (c). It is my only substantial criticism.

Is $-\frac12$ really non-isolated in the sense of Section 1? Yes. The branch points $t_k^*$ exist, they lie on the boundary of a half disc in which $f_0$ is holomorphic and single valued, and by Step 1 (only one zero with $\mathrm{Im}\,s>0$) they cannot belong to another sheet: at a real double zero with $\partial_tN\neq0$ one of the two local branches enters $\mathrm{Im}\,s>0$, and this branch is $f_+$. They are therefore also on the principal sheet in the cut-plane convention of [GJ, Sec. 2.3] (cut along $t<-\frac12$). For real $t$ on a cut [GJ] take the value from above ("we assume that the $t$ has a small positive imaginary part", footnote in Sec. 3.1), and this is $f_+$; the author could mention it.

## 2. Findings, by severity

### A. Errors or gaps in the proofs of (c), (d)

None found.

### B. Statements in Remark 2.2 (and related sentences) that should be changed

**B1. "… the conclusion drawn there, that '$f_n(t)$ only has singularities of the type $(t-t_i)^{-\alpha_i}$', is false for $f_0$ at $-\frac12$."** This is not correct in the sense in which the remark uses it. The remark is about the narrow meaning "singularity = point where $f_n$ diverges". In this meaning the conclusion of [GJ] is *true* for $f_0$ at $-\frac12$, with $\alpha=1$:

* $\tau f_+(t)\to-1$ uniformly on the closed half disc (T9: $\max_{|\tau|=r}|\tau f_++1|=0.087,\,0.040,\,0.0193,\,0.0095$ for $r=0.05,\,0.025,\,0.0125,\,0.00625$, i.e. $\approx\frac32r$), and by reflection the same holds in the lower half disc. Proof: for fixed $\varepsilon>0$ and small $|\tau|$ every zero with $|\tau s+1|\ge\varepsilon$ is close to a zero of $N_{\rm I}(\cdot,-\frac12)$ or to $k-t$ with $k$ large; these zeros are real for real $t$, with $ds/dt<0$ ($=-1+o(1)$ for large $k$), so they have $\mathrm{Im}\,s<0$ for $t\in U_+$ (T20), and $f_+$ is not one of them;
* what [GJ] deduce from it, "we can find a function $A_n(t)$ … such that $A_n(t)f_n(t)$ does not have a singularity", holds in the same meaning with $A_0=t+\frac12$. The author uses exactly this $A_0$ in (PF), 6.3(v). So the sentence is in tension with the author's own Theorem 3.

What is false is the statement in the usual meaning: $(t+\frac12)f_0$ is bounded, but it is not holomorphic at $-\frac12$ in any chart $x^m=t+\frac12$.
*Repair:* "… is true for $f_0$ at $-\frac12$ only as a statement on the leading behaviour ($f_0\sim-1/\tau$, $A_0=t+\frac12$, see (PF)); $(t+\frac12)f_0$ is bounded but still has branch points accumulating at $-\frac12$, so it is not holomorphic in any chart $(t+\frac12)=x^m$."

**B2. The narrow meaning is presented too weakly, and three places of the text do not say the same thing.**

* "[GJ] … *sometimes* use the word only for points where $f_n$ diverges" (also in Section 1). In [GJ, Sec. 6.1], where Assumption 1 is stated, this is the meaning in every sentence where it can be tested: Remark 16 ("If $f_n(t)$ has a branch point with infinitely many sheets then there must be a singularity at this branch point"); the text after it ("doesn't have a singularity at this branch point $t_0$ but rather takes the value $f_0$"); "$A_n(t)f_n(t)$ does not have a singularity"; and the theorems for IE S-matrices "assume that the zero functions $f'_n(t)$ do not have any singularity", although Def. 5 allows IE S-matrices to have finite-order branch points. (In Sec. 7.1 the word also covers zero functions that stay at the finite value $m_\infty^2$, so "diverges" should read "tends to $\infty$ or to an accumulation point of the poles".)
* Section 1 says "Remark 2.2 explains why Theorem 1(c) contradicts Assumption 1 also then", and Remark 2.2 says "This does not change the conclusion". Section 9 says that if only divergences count, "then $M_{\rm I}$ does not contradict Assumption 1". The last statement is the clear one. Under the narrow meaning (c) contradicts Assumption 1 only if "isolated" keeps its usual meaning (holomorphic on a punctured neighbourhood or a finite cover of it).

*Repair:* say this in Section 1, at the beginning of Remark 2.2 and in "What is proved" (Section 0), in the words of Section 9.

**B3. The description of [GJ, Sec. 7.2] is incomplete, and the best argument for the author's reading is missing.** The remark says that the example of [GJ, 7.2] "shows the same behaviour at $t=\frac12$". It does not say that [GJ] describe the violation differently: for them "[t]he set $[\frac12,1]\cup[\frac32,2]\cup\ldots$ forms the natural boundary of $f_1(t)$", because $f_1$ remains "stuck" at $\infty$ there. A reader who compares will be confused. I tested what happens:

* Branch points do accumulate at $t=\frac12$ and are singularities of $f_1$ (T7; my $s^*,t^*$ agree with `gj_example.txt`).
* $[\frac12,1]$ is not a natural boundary of the analytic continuation: continued around $t=\frac12$ (above or below), $f_1$ is finite, real and analytic along $[0.52,0.97]$, e.g. $f_1(0.62)=4.7499$ (T10).
* The example of [GJ, Sec. 7.1] behaves in the same way at the zero $t_1=2.045749$ of its $t$-dependent part: square-root branch points of $f_1$ accumulate at $t_1$, and beyond $t_1$ the continued $f_1$ is finite (T18).

So in both examples the points of divergence are isolated and only branch points accumulate. In the narrow reading [GJ]'s own examples would not violate Assumption 1; in the usual reading they do, by exactly the mechanism of Theorem 1(c). *Repair:* add two sentences with this information (numerical evidence is enough here); this also supports B2.

### C. Precisions in the proofs (one sentence each)

**C1. Remark 2.3, first bullet: $N_A(a,t_1)\ne0$ is used but not stated.** "So $F=\partial_sF=0$ there" and (2.15) need it. This is the only place in 2.5–2.6 where $F=N_{\rm I}/N_A$ is used without a reason for $N_A\neq0$. *Repair:* $N_A=N_{\rm I}=0$ at $(a,t_1)$ would give $N_B=0$, and by (R1) $N_A(a,t_1-1)=0$, against Lemma 1 (the argument of (2.16), valid for every $s$ and every $t\notin\mathbb N$).

**C2. Remark 2.3, second bullet: it is not shown that one turn does *not* restore $f_0$,** which is needed for "both cases occur". *Repair:* the lower half circle leads from $a$ to $e$ and from $\bar a$ to $f_0(t_0)$; since $a\neq\bar a$, $e\ne f_0(t_0)$.

**C3. (E3)(ii).** "… is holomorphic at $t_1$ if it takes a value of modulus $\ge R$ at distance $<\delta$ from $t_1$" is not literally right: the rest of the path could leave the disc and go around a branch point. *Repair:* consider only the last part of the path, which stays in $|t'-t_1|<\delta/2$; if $|f(t)|\ge R$ at one of its points, the disc $|t'-t|<\delta$ contains $t_1$ and the rest of the path (this is how the text argues in Section 4). Otherwise $|f|<R$ on this last part.

**C4. 2.6, "it has only finitely many singularities".** Reason to be added: the $g_i$ are different germs, so the discriminant of the monic polynomial is $\not\equiv0$; outside its zeros all roots are holomorphic.

**C5. Smaller points in (E3) and Steps 3, 4.** (i) In (E3)(iii) take the *reduced* curve. (ii) $\hat t_k<\hat t_{k+1}$ is used ("$\uparrow$", "between") but not shown: by (2.14) $|\hat\tau|=\frac{S-1}{S(S+1/2)}$, which decreases for $S\ge3$, and $S_k<k+2<S_{k+1}$. (iii) "$f_+$ extends continuously to the real segment" follows from (ii) because near a branch point $f_+$ is a Puiseux series. (iv) Between $\hat t_k$ and $\hat t_{k+1}$ it is $\sigma_{k+1}$ that is passed, while the table in Section 8 and Remark 2.1 number the pair by the index of $\sigma_k$; one sentence would help.

**C6. Remark 2.1, "at distance about $2^{-k}$".** The $n\ge k$ terms of the series in the proof of (2.4) give for the residue of $-G$ at $\sigma_k$ (at $t=-\frac12$) $r_k=\frac9\pi k4^{-k}(1+O(\frac1k))$, hence the distance $4\sqrt{r_k|\tau|^3}\sim\frac{12}{\sqrt\pi}\,\frac{2^{-k}}k$. The ratio to $2^{-k}$ is $0.57,\ 0.39,\ 0.17,\ 0.086$ for $k=8,16,40,80$ (T3, T11) and tends to $0$. *Repair:* "about $7\cdot2^{-k}/k$ for large $k$".

### D. Optional improvements

**D1. The main claim of (c) does not need (E3).** Suppose that $-\frac12$ is isolated. Then $f_+$ extends holomorphically to all points of a real interval $J=(-\frac12-\rho,-\frac12)$. It is real near $\hat t_k\in J$ (Step 3), hence real and continuous on $J$, and it passes from $I_k$ to $I_{k+1}$ without meeting $\sigma_{k+1}$, by (2.16): contradiction. (E3) is needed only for the *type* of the singularities and for (d). It would make the paper more robust to say so. "At least two" branch points per interval is also more than (c) needs; one is enough.

**D2. "Finite order $\ge2$" can be sharpened to order $2$ or $3$ for every branch point of $f_+$ on $(-1,-\frac12)$, and to order $2$ for large $k$.** At such a point $t_0$ the value $s_0=f_+(t_0)$ is real (otherwise $\ge2$ zeros in the upper half plane for nearby $t\in U_+$), $s_0>-\frac12$, $\partial_tF>0$, so $s-s_0\sim(c(t-t_0))^{1/m}$ with real $c\ne0$; for $m\ge4$ at least two of these roots have $\mathrm{Im}\,s>0$ for $t=t_0+i\varepsilon$, against Step 1. For large $k$, $F$ has at most two zeros near $\sigma_{k+1}$.

**D3.** Numerically one loop around $t_k^*$ sends $f_0$ to $f_k$, for all $7\le k\le15$ (T5). This makes (d) concrete and could be mentioned.

**D4.** $S$ (shift operator / number in (2.14)), $C$ (operator / constant), $R$ and $G$ (again in 3.4) are used twice.

## 3. Step-by-step table

| Step | Result | Comment (how checked) |
|:--|:--|:--|
| Section 1, definitions | correct | the standard notion; per path, as needed for multivalued functions |
| Section 1, italic statement | correct | limit set is a connected subset of a discrete set; Weierstrass polynomial, zeros of the discriminant of its square-free part are discrete, Puiseux |
| (2.1), (2.2), (R1)–(R3) | correct | re-derived; T1 |
| (2.3) | correct | Watson's lemma with $-\log u=\frac34v+O(v^2)$; the recurrence for $\hat A$ is right and carries the error $O(1/\lvert t\rvert)$ from $\mathrm{Re}\,s<a$ to $\mathrm{Re}\,s<a+1$; T8 |
| (2.4) | correct | $\rho_n$ formula, the bound for $n\le\sigma/2$, "at most one $i$", $\sum c_n=(\frac34)^t$ all right. Uniform for *complex* $t$ in every compact set, **including $t=-\frac12$**; T8: $\lvert s\rvert\cdot$error bounded by 170 for $\lvert t+\frac12\rvert\le0.3$, $15\le\mathrm{Re}\,s\le480$ |
| (2.5) | correct | T8: $\lvert s\rvert^2\cdot$error $\le3.1$ |
| (2.10) | correct | loses uniformity at $t=-\frac12$ (factor $1/\lvert\tau\rvert$). It is used only on compact subsets of $\mathbb C\setminus\{-\frac12\}$ in (E3); Steps 3, 4 use only (2.4), (2.5). So no uniformity problem |
| Lemma 1, (2.6) | correct | including the last two statements and $t\in\mathbb N$; T1 |
| (2.8), Lemma 2, (2.9) | correct | pencil identity, simplicity, converse by the Casoratian, $t\in\mathbb N$, speed bound; T13 |
| (2.13) | correct | signs and derivatives; T1 (relative error $4\cdot10^{-48}$) |
| (E1), (E2) | correct | T2 |
| (E3)(i) | correct | in fact $\lvert G\rvert\le8$, as $\langle g,C^{-1}g\rangle=\frac43$ |
| (E3)(ii) | correct, needs a precision | C3 |
| (E3)(iii) | correct | "reduced" curve, C5(i) |
| Step 1 | correct | $\mathrm{Re}\,t<0$ on $U_+$, so (E2) applies; $\arg F$ stays in $(-\pi,\pi)$ on the real line; total $2\pi$. T2: 120 random $t$, always one zero |
| Step 2 | correct | uniqueness on $(-\infty,0]$, sign of $f_0'$, identification with $f_+$; T17 |
| Step 3, (2.14), (2.15) | correct, needs a precision | order of the $\hat t_k$, C5(ii). $N_A\ne0$ on the rectangle by (2.4). In fact $\hat s_k-S\approx-2/S$; the statement holds from $k=13$ on (at $\hat t_8,\hat t_9$ $f_+$ is not real), so "$k$ large" is needed; T3, T16 |
| (2.16) | correct | needs $1-t\ne0$ and $t\notin\mathbb N$ only |
| Step 4 | correct | at most one branch point $\Rightarrow$ $f_+(t_0)\in\overline{I_k}\cap\overline{I_{k+1}}=\{\sigma_{k+1}(t_0)\}$, contradiction. The points are singular for the germ $f_0$ continued inside $U_+$ |
| Conclusion of (c) | correct | |
| Remark 2.1 | correct except the rate | C6 |
| Remark 2.2 | quotations exact; wording to be changed | B1–B3 |
| 2.6 (proof of (d)) | correct | C4; $\Sigma'$ closed and discrete by (E3)(ii), (iii); decreasing $\rho$ does not increase $q$ |
| Remark 2.3 | correct, two half-sentences missing | C1, C2. Reflection argument, "both cases for arbitrarily small $r$" and "countably many circles" are right |

Where $F=N_{\rm I}/N_A$ is used: Step 1 ((E1)), Step 2 ((E2)), (E3) (distance to $\mathrm{spec}\,K_x$), Step 3 ((2.4)) are justified; Remark 2.3 is not (C1).

**Remark 2.2 against the source** (arXiv LaTeX). Exact: the quotation from Sec. 2.3 in Section 1; "$f_n(t)$ only has singularities of the type $(t-t_i)^{-\alpha_i}$" (Sec. 6.1, after Remark 17); the chart $(t-t_0)^m=t'$; the formula of the example ($\mathcal M_{0,0}+\mathcal M_{\frac12,1}$). Counting environments confirms Remarks 16, 17, Def. 5, Fig. 4, (6.4), (6.7), Secs. 2.3, 6.1, 7.2. It is true that [GJ] define neither "singularity" nor "isolated". [GJ] connect their Section 7 with Assumption 1 in Sec. 6.1, not in 7.2.

## 4. Numerical tests

Own evaluation of $N_A,N_B,N_{\rm I}$ (series with $1/\Gamma(c+n)$ from a downward recurrence, flint balls, with derivatives), and a double precision version with a path follower. `run_all.sh` runs all tests (at most 5 processes at a time, each about a minute or less; a complete run took 2.5 minutes, before T19 and T20 were added; T2 was also run with the seeds 2–5 and T15 at four more points, outputs `out_t02_seed*.txt`, `out_t15_*.txt`).

| Test | Result |
|:--|:--|
| T1 | my series = flint = mpmath to $10^{-48}$; Euler integrals to $6\cdot10^{-14}$ (quadrature); (R1)–(R3), (2.6), (2.13) to $5\cdot10^{-48}$ |
| T2, Step 1, (E1), (E2) | 120 random $t\in U_+$ (also with $\mathrm{Im}\,t\sim10^{-4}$ and near $\lvert\tau\rvert=\frac12$): exactly 1 zero of $N_{\rm I}$ and 0 zeros of $N_A$ with $\mathrm{Im}\,s>0$; $\max\lvert G\rvert\,\mathrm{Im}\,t=0.91\le1$; $\mathrm{Re}\,G>0$ and $\lvert G\rvert(1+\lvert s\rvert/3)\le0.83$ in 1500 cases of (E2) |
| T3, T19, Steps 3, 4 | $\hat t_k$, $\hat s_k$, $\sigma_k$ for $k\le50$; all branch points of the table in Section 8 confirmed (differences $<5\cdot10^{-11}$ in $t^*$, $<6\cdot10^{-7}$ in $s^*$; $k=6$ in T19) |
| T14 | ball arithmetic (Krawczyk test with a tail bound): for $k=7,8,9,10,12,14,16,18,20,24,28$ each of the two boxes contains exactly one real solution of $N_{\rm I}=\partial_sN_{\rm I}=0$, with $\partial_s^2N_{\rm I}\ne0\ne\partial_tN_{\rm I}$. With Step 1 this proves that these are square-root branch points of $f_+$ |
| T16 | $k=110,150,200$ ($\lvert\tau\rvert<\rho_0$): $\hat t_{k-1}<t^*_1<t^*_2<\hat t_k$, complex pair between them, distances $4.8\cdot10^{-35}$, $3.2\cdot10^{-47}$, $2.1\cdot10^{-62}$; signs in (2.15) as claimed |
| T4 | $f_0$ followed from $(-\frac12,0)$ inside $U_+$ to both branch points, $k=7,\dots,10,12,13,14,16,18$: arrives at $s^*$ with $\mathrm{Im}\,s>0$ all the way; one turn around $t^*$ exchanges two zeros, two turns restore them; $f_+(\hat t_k)$ real for $k=7$ and all $k\ge10$ tested |
| T12 | boundary values of $f_+$ at 38 points of $[-0.99,-0.582]$: real exactly on the intervals predicted by the list of branch points; agrees with "one for $k=6$, none for $k\le5$" |
| T5, (d) | base point $t=-0.45$: one loop around $t^*_{k,1}$ or $t^*_{k,2}$ sends $f_0$ to $f_k$, $7\le k\le15$: nine different new branches |
| T5, Remark 2.3 | 12 circles, $0.062<r<0.093$: two turns if $-\frac12-r$ lies inside a pair, one turn otherwise. (A predictor–corrector code easily jumps over the narrow gap between a pair; my first run did. Steps must be limited by the distance to the branch points.) |
| T8, T9, T11, T13, T15, T17, T20 | asymptotic formulas; $\tau f_+\to-1$ (T9, T20); $r_k$ and the distance of the pairs; Lemma 2 at $t=-0.46,-0.4,-0.3,-0.1$ and the resultant $\frac{185895}{131072}$; (E3)(i) at five $t$ with $\lvert\tau\rvert\le0.01$ (one zero within $10^{-10}$ of each $k-t$, $20<\lvert s\rvert<120$, and besides these only $f_+$ or its mirror image); $f_0$ continued from $t=0.75$ to $-0.45$ |
| T7, T10, T18 | the examples of [GJ, 7.2, 7.1], see B3 |

I found no numerical contradiction to any statement in the scope.

## 5. Not checked

* Theorem 1(a), (b) beyond what (c), (d) use (I checked $R_1^{\rm I},R_2^{\rm I}$, the resultant, hence "no constant zeros"); $D_{\rm I}$ and the bound 10.
* Theorem 2, Theorem 3, Sections 3–7, except the comparison of (PF) with Remark 2.2 (B1).
* The PDF and the JHEP version of [GJ]; I used only the LaTeX source.
* The statements on [GJ, 7.1, 7.2] in B3 are numerical, not proved.
* T14 uses my own tail bound, which nobody else has checked. It is not needed for the proof of (c).
