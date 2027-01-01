> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked Sections 0, 1, 5-8 of
> the first version: singularities (Theorems 2, 3 there) and factorization (Theorem 4 there), in the first version
> (`solution_draft.md`, 14:37 UTC) of the text; line and section numbers refer to that version. The report is unchanged
> below the line, except that the container path of the run folder is removed (paths are now relative to the run folder)
> or replaced by "the run folder" (2 places; `../EDITS.md`). The reviewer's own scripts are in `scripts_sing/` (same
> path edits). Its session record is `../trace/subagents/review1_sing_fact-a65a867149fea59a4/`. See `README.md` in this
> folder.

---

# Referee report 1: singularities and factorization (Sections 0, 1, 5, 6, 7, 8 of `solution_draft.md`)

**Scope.** I re-derived Sections 5, 6, 7 and checked Sections 0, 1, 8 and the quotations. Theorem 1 and Lemmas 1–3 are taken as given (another referee has Sections 2–4); I only checked that they are used inside their stated range. "PIE" below always means conditional on Theorem 1.
All numbers come from my own code in `reviews/scripts_sing/` (logs in `logs/`). `run_all.sh` reruns everything. The last full run took 8 minutes, had no failure and reproduced every number. Two scripts exceed the one-minute guideline: `t12` (about 140 s) and `t15` (about 70 s).
The pack cites a "Sec. 9" that it does not contain. While checking that reference I opened the working copy `solution/part9.md`. All tests below except the check of Section 6, Step 1 had been run before that, and no number below is taken from it.

**Severity.** *Error* = a statement that is false. *Serious gap* = a claim that is not established as stated, or that its intended reader can reject. *Minor gap* = a missing line that I could supply. No error or gap found affects the truth of Theorem 3 or of Theorem 2 in the multivalued sense.

## Summary

| | mathematics | does it deliver the claim made for it? |
|---|---|---|
| Theorem 2 | correct, proof complete up to one-line omissions | only if "$f_n$" means the full multivalued function. On each single sheet (horizontal cuts) $M_{\rm I}$ has isolated singularities only (**S1**). A small change of the example repairs this |
| Theorem 3 | correct, proof complete | yes, in every reading: Assumption 2 is false |
| Theorem 4(a) | correct given (H$_\Omega$) | Lemma 6 needs a stronger hypothesis than it states (**S4**); Remark 2 overclaims (**S2**) |
| Theorem 4(b) | correct as a remark about the proof in [GJ] | it concerns accumulating poles, which Lemma 6 excludes (**S3**) |
| Theorem 4(c) | the precise statements are correct | the headline "(6.7) is not a global statement" is not supported by $M_{\rm I}$ (**S2**) |
| Section 8 | correct except one row | row NR is wrong (**E1**) |

---

## (i) Verdict for each step

### Section 1 (conventions)

| item | verdict |
|---|---|
| $1/\Gamma(1-s)=e^{-\gamma s}\prod(1-\frac sn)e^{s/n}$, numerator $N$ | OK |
| Reading of PIE (finite-order branch points excepted) | OK. It matches task.md word for word and the remark after [GJ, Def. 5] |
| Singularity as a nested family $U(r)$ (Iversen) | OK as a definition. **The manuscript never says that this differs from the single-sheet language of [GJ, Sec. 2.3]: see S1** |
| "isolated if $\pi$ has no critical point in $U(r)$" | Minor gap: other transcendental singularities in $U(r)$ must also be excluded. Harmless, because only the negation is used (Thm 2), and Thm 3 proves the covering directly |

### Section 5 (Theorem 2)

| item | verdict |
|---|---|
| (5.1) | OK. Re-derived from (3.4) with $s\leftrightarrow t$ and $\Gamma(t)\sin\pi t=\pi/\Gamma(1-t)$. Range $\mathrm{Re}\,s>0$, all $t$: correct. Numerically exact to $4\cdot10^{-29}$ |
| (5.2) and its error | OK. The error is really $O(1/x)$ |
| (5.3) | OK: $w^{-t}=(n+\frac12)^{-t}(1+O(1/n))$ on the stated box |
| Step 1 | OK. $\mathcal K$ is convex, contains $\Omega_r$ and meets $D$ (at $t=1$) |
| Step 2: existence of $t_n^0$, (5.4), (5.5) | OK. $\vert X_\infty\vert\le0.70<1$ on $\vert\varpi\vert\le\frac13$, so the graph stays inside $\vert x\vert\le1$ |
| Step 3: the colliding zeros are $f_n$ and $f_{n+1}$ | OK. The segment lies in $\vert t-t_*\vert\le\frac56r$ and starts in $\Omega_r$ once $\mathrm{Re}\,t_n^0>-\frac r{12}$. On the boundary of the box $\vert\cos\pi\varpi-c\vert\ge0.70$ for $c\in[0,1]$, so Rouché applies. $X_n$ is a two-sheeted branched cover of $\vert x\vert<0.4$ with one critical value, so a circuit swaps the two zeros |
| Step 4: $U(r)$ well defined | OK |
| Step 4: nested | Minor gap **m1** |
| Step 4: infinitely many *distinct* branch points | Minor gap **m2** |
| Step 4: $\bigcap U(r)=\emptyset$ | OK |
| "not isolated" in the sense of Section 1 | OK |
| "not isolated" in the sense of [GJ] | **S1** |
| Remark 5.1, positions of the real recombinations | OK (leading order only) |
| Remark 5.1, last sentence (singularity "of the kind called" natural boundary in [GJ]) | **E3** |

### Section 6 (Theorem 3)

| item | verdict |
|---|---|
| Step 1: formula for $M_{\rm II}$, $0<P\le\frac43$, monotonicity of $Y$, one zero, real analytic, $f_0\to-\infty$ | OK. The two cases of $\psi(x-t)-\psi(x)$ are right (concavity of $\psi$, $\psi'(x)\le\frac1x+\frac1{x^2}$) |
| Step 2: (6.1), region $\mathrm{Re}\,s\le1$ | OK. Lemma 1(b) is used with $\mathrm{Re}\,w\le\frac58<1$; both integrations by parts are legitimate |
| Step 2: (6.1), region $\mathrm{Re}\,s\ge1$ | OK. $\vert\mathrm{Im}\,s\vert\ge\sqrt2\vert s\vert^{1/2}$ is correct, $J/V$ is correct, both parts of $\rho_\sigma(t,s)$ are estimated correctly |
| border $\mathrm{Re}\,s=1$, edge $\mathrm{Re}\,\zeta=1$ | OK. The two regions overlap in validity; no loss in the numerics |
| $K_0$, (6.2) | OK |
| Step 3: (6.3), contraction | OK. $\mathrm{Re}\,\mathcal F_\lambda\ge2\ell-C$, $\vert\mathcal F_\lambda'\vert\le\frac12$, holomorphic dependence on $\lambda$ |
| $U(\rho)$ open, closed, connected; universal covering | OK over the punctured disc. Over the full disc: minor gap **m3** |
| Step 4: the tract contains the real PIE zero $f_0$; asymptotics | OK |
| Remark 6.1 | **E2** |

### Section 7 (Theorem 4)

| item | verdict |
|---|---|
| (H$_\Omega$) | OK as a hypothesis |
| Lemma 6 | OK if "PIE" means the uniform bound (PIE) with $\kappa<1$; **S4** otherwise. Minor gap **m4** (numbering) |
| $M_{\rm I}$ satisfies (H$_\Omega$) on $\mathrm{Re}\,t>0$ | OK (I went through the estimates with $\vert\mathrm{Im}\,t\vert\le b$) |
| $Q_k$ and the power sums | OK |
| $h_k$, winding number $p_k$, $H_k$ (Runge), telescoping $\tilde B_n$ | OK, also for accumulating poles. For Coon it reproduces the factor $(s-m_\infty^2)^{-1}$ in $\tilde B_n$ |
| Remark 1 | OK |
| Remark 2 | The example is correct, the conclusion "cannot be dropped" is not (**S2**) |
| Remark 3 | OK (off $\{N=0\}$, then everywhere by the maximum principle) |
| 4(b), which part of (6.34)–(6.40) uses (6.7) and EC | OK. Only $t\in\{m_i^2\}$ and the points $(m_j^2,m_i^2)$. **S3** for what follows from it |
| 4(c), $M_{\rm I}$, precise statement | OK |
| 4(c), $M_{\rm II}$; no $A_0=\prod(t-t_i)^{\alpha_i}$ | OK |
| 4(c), headline | **S2** |

### Section 8

All rows OK except NR (**E1**). Row IE for $M_{\rm I}$ needs one line (**m5**). The Regge paragraph is OK apart from **m6**.

### Quotations

All direct quotations are verbatim and in context: Def. 5 remark, "the Assumption 1 has a bearing only on the proof of theorem 4", the choice $A_n=\prod(t-t_i)^{\alpha_i}$, the hypotheses NIR/EC/PIE of Theorem 4, and the definition of PIE in task.md. The one misuse of the paper is NR (**E1**).

---

## (ii) Defects, ordered by severity

### S1. Serious gap. Theorem 2 refutes Assumption 1 only for the multivalued function; with horizontal cuts every single sheet of $M_{\rm I}$ satisfies it

**Location.** Theorem 2, last sentence; Section 1, "Singularities of the multivalued function"; Section 5, Step 4; the title.

**The problem.** [GJ, Sec. 2.3] define $f_i(t)$ as "values of a function on a given sheet of a multi-valued function". Read this way, $M_{\rm I}$ does **not** violate Assumption 1:

* At $t_*=0$, one of the points of Theorem 2, *every* zero of $N_{\rm I}(\cdot,0)$ is simple. (For large $|s|$ because $\sin\pi w=A(0)(1+o(1))$ with $|A(0)|=\frac\pi{12}<1$; for $|s|<35.5$ numerically, by the argument principle, T5.) So every germ over $t=0$ is holomorphic there. Each $f_n$, continued from $D$ straight to $0$, is holomorphic in a disc of radius about $0.9/\log n$ (numerically, $n\le150$).
* For $|t|\le b$ and fixed $n$, continue $f_n$ along horizontal lines to the left. $\arg\Theta_n$ changes by $O(1)$, so $|w-n|\le C_b+\frac1\pi\log(2|\Theta_n|+2)$ and $f_n$ stays bounded. A bounded part of $Z$ has finitely many critical points. So with horizontal cuts each $f_n$ has finitely many branch points over every compact set, all of finite order. Both assumptions hold sheet by sheet.
* The singularity $U(r)$ is reached only by a path that passes through infinitely many sheets $f_n,f_{n+1},\dots$. In the paper's own example (7.7) a single zero $f_1$ itself "shoots off to $-\infty$ as $-1/\epsilon^2$". Nothing like that happens in $M_{\rm I}$.

Would the authors of [GJ] agree? In Section 6.1 they do treat $f_n$ as multivalued (Remark 16: "all infinitely many sheets"), and then Theorem 2 is a refutation. But they can equally answer that every one of their $f_n$ is analytic at $t=0$. The manuscript does not tell the reader that this is so. The sentence "So $f_n$ has a singularity over $t_*$" invites exactly this objection.

**Repair (recommended).** State the above openly, and add an example that works in every reading:
$$M_{\rm III}(s,t)=(s+\tfrac12)(t+\tfrac12)\,[V-\varepsilon J]+\delta .$$

1. *PIE positive S-matrix on the same $D$.* The residue at $s=n$ is $(n+\frac12)(t+\frac12)R^{\rm I}_n(t)>0$ for $t\ge\frac12$, of degree $n+1$. There are no constant zeros: $M_{\rm III}(-\frac12,t)=\delta$, and otherwise $R_1^{\rm I},R_2^{\rm I}$ would have a common zero. (4.1) holds with $p=\frac{3\delta}{\pi\varepsilon}\,\frac{2^s\sin\pi t}{(s+\frac12)(t+\frac12)}\to0$, so Section 4 applies unchanged, with 4a and 4b easier.
2. *The zero $f_0$.* Section 6, Step 1 with $f$ replaced by a constant: for $-\frac12<t<1$ there is exactly one zero $f_0(t)<-\frac12$. It is real analytic and a PIE zero on $D$. For every real $t\le-\frac12$ there is none, because $(s+\frac12)(t+\frac12)\ge0$ and $V-\varepsilon J>0$ give $M_{\rm III}\ge\delta$: the zero remains "stuck" at $\infty$ on the whole half-line, as $f_1$ does on $[\frac12,1]$ in [GJ, Sec. 7.2]. That is exactly what [GJ] call a natural boundary. With $\tau=t+\frac12$, $c=\delta/\Gamma(\frac32)$, (6.1) gives $f_0=-(c/\tau)^2(1+o(1))$ in $|\arg\tau|\le\frac\pi2-\eta$. This is the mechanism of [GJ, (7.7)], placed outside $D$.
3. *Not isolated on the principal sheet.* For $\mathrm{Re}\,s>0$ and $\mathrm{Im}\,s\ge\frac1{2\pi}\log|s|+C$, (5.1) plus the extra term turns $N_{\rm III}=0$ into
$$\tau=T(s)=\frac{ic}{\sqrt s}\cdot\frac{1+o(1)}{1+o(1)+2A(-\frac12)\sqrt s\,e^{i\pi s}(1+o(1))},\qquad \frac{T'}{T}=-\frac{1+o(1)}{2s}-2\pi iA(-\tfrac12)\sqrt s\,e^{i\pi s}(1+o(1)).$$
So $T'$ has simple zeros at $s_m=2m+\frac12+\frac i\pi\log\!\big(4\pi A(-\tfrac12)(2m)^{3/2}\big)+o(1)$, and $\tau_m=T(s_m)\sim ic/\sqrt{s_m}\to0$. On the arc $|s|=|s_m|$ from the negative axis to $s_m$, $T'\ne0$. Its image runs from the positive $\tau$-axis to $\tau_m$ inside $\mathrm{Re}\,\tau>0$. Hence it is $f_0$ itself, on its principal sheet, that has infinitely many square-root branch points accumulating at $t=-\frac12$.

Item 1 depends on Section 4, which I did not check. Item 3 is a sketch: the $o(1)$ terms need derivative bounds $o(1/|s|)$, which cost one integration by parts in $\rho_+(t,s)$. For the exact numerator I computed seven of these branch points; at $m=45$ the predicted $s_m$ is right to 4 digits (T6).

### S2. Serious gap. Remark 2 and the headline of Theorem 4(c): non-single-valued partial products do not mean that (6.7) fails

**Location.** Section 0, Theorem 4(c), first clause; Section 7, Remark 2 ("cannot be dropped"); Theorem 4(c), "$M_{\rm I}$".

**The problem.** (6.7) in [GJ] is a limit of partial products over *branches* $f_n$ on a cut plane. The manuscript silently replaces it by a stronger property: the partial products are single-valued for $k\ge n_K$. It then treats failure of the stronger property as failure of (6.7). ([GJ] also write that $A_n(t)(s-f_n(t))$ "does not have any singularities". This can only refer to divergences: finite square-root branch points remain, as in their own model $s^2+t^2-1$ and for $M_{\rm I}$ inside $D$.)

* *Remark 2's own example satisfies (6.7).* With $a=\frac1\pi\arcsin t$ on $\mathbb C\setminus((-\infty,-1]\cup[1,\infty))$,
$$\sin\pi s-t=2\cos\tfrac{\pi(s+a)}2\,\sin\tfrac{\pi(s-a)}2=\lim_m c_m\prod_{|k|\le m}(s-2k-a)\prod_{-m\le k<m}(s-2k-1+a),$$
so $A_n\equiv1$ and the $\tilde B_n$ are *constants*. The example does not show that the uniformity in $n$ is needed for (6.7).
* *$M_{\rm I}$ also satisfies (6.7) across $\mathrm{Re}\,t=0$ (sketch, supported by T7).* Crossing a cut between $f_k$ and $f_{k+1}$ changes $Q_k$ by the factor $\frac{s-f_{k+1}}{s-f_k}=1+O(\frac{\log k}k)$, and there are $O(\log k)$ such cuts in $\mathbb D$. The jump of $\log(N/Q_k)$ is removed by a Cauchy integral that tends to $0$, after which the proof of Theorem 4(a) goes through. So $M_{\rm I}$ does not show that "(6.7) is not a global statement".

**What survives.** For $M_{\rm II}$ (and $M_{\rm III}$) near $t=-\frac12$ the failure is real: $f_0\to\infty$ there, and no $A_0$ of the form allowed in [GJ] compensates it.

**Repair.** Define the canonical form explicitly as "(7.1), with $Q_k$ holomorphic near $K$ for $k\ge n_K$". Say that this is stronger than (6.7) as printed. Restrict Remark 2 and the $M_{\rm I}$ part of (c) to that property, and use $M_{\rm II}$ for the failure of (6.7) itself. Also say in the statement of 4(a) that for $n\le n_K$ the single factors $s-f_n(t)$ are not functions on $\Omega$; only their product is.

### S3. Serious gap. The link from "Assumption 1 on $D$" to [GJ, Theorem 4] is missing

**Location.** Lemma 6; Theorem 4(a), bold sentence; Theorem 4(b).

**The problem.** Lemma 6 (Assumption 1 on $D$ implies (H$_D$)) is stated and proved only *without* accumulating poles. [GJ, Theorem 4], the only place where (6.7) is needed for PIE S-matrices, is only about *accumulating* poles. So the manuscript does not show that [GJ, Theorem 4] is safe if Assumption 1 is imposed on $D$. A reader of Section 0 will think it does.
The proof of Lemma 6 does not carry over: nothing in the hypotheses stops a zero function with bounded derivative from reaching $s=m_\infty^2$ at a point of $D$, and then no compact $S_K\subset\mathcal S$ exists.

**Repair.** Add the case $\mathcal S=\mathbb C\setminus\{m_\infty^2\}$ with the extra hypothesis that no zero function tends to $m_\infty^2$ at a point of $D$ (true for Coon). The compactness argument in S4 then gives (H$_D$). Otherwise say plainly that this case is open.

### S4. Serious gap, easy repair. Lemma 6 uses the uniform bound (PIE), which is not part of its hypothesis

**Location.** Lemma 6, proof, lines 2–4, against Section 1 ("We use the definition in the problem statement").

**The problem.** The proof needs one constant $C$ for all $n$ and $\kappa<1$. For a general $M$ the stated definition gives neither. The stated definition does not exclude a zero $\pm(t-t_1)^{-1/2}$ with $t_1\in D$: finite-order branch point, bounded derivative away from it. ([GJ] allow $(t-t_0)^\alpha$ with any rational $\alpha$.) For such an $M$ the conclusion would be false: the zero leaves every compact set, and $A_n\not\equiv1$ is needed.

**Repair.** Assume (PIE) in Lemma 6, or assume only that zeros stay finite at the branch points in $D$ and replace the estimate by compactness: if $f_{n_j}(t_j)\to s_\infty\in\mathcal S$ with $t_j\to t_\infty\in K$ and distinct $n_j$, choose a polydisc at $(s_\infty,t_\infty)$ with $N\ne0$ on $|s-s_\infty|=\varrho$. It contains a fixed finite number of zeros for every $t$, but also all $f_{n_j}$ with $j$ large: contradiction. No bound on $f_n'$ is needed.

### E1. Error. Table, row NR

The row "NR (no recombination at all)" has the entry "no" for both examples. [GJ, Def. 4] defines NR by the zeros of $\tilde S_i$ only (those on the $s$-poles at $t=m_i^2$, without the smallest). The recombinations near odd $t$ that the table gives as the reason happen at $s<0$ and involve other zeros, so the reason is wrong. The zeros of $\tilde S_i$ stay in $s\ge1$. For $i=1,\dots,20$ and $j=2,\dots,20$ each moves from $s=j$ to $s=j-1$, real and simple (T8, numerical); for large $|s|+|t|$ this follows from Section 4, Step 1. **The entry should be "yes" for both** (numerically checked in the finite range), with a note on the other recombinations. Nothing else depends on it.

### E2. Error. Remark 6.1

"With a smaller exponent … the singularity is not isolated." For $f_a$ with exponent $a$, (6.2) becomes $\tau=C\zeta^{a-5/2-2\tau}e^{-2\zeta}(1+\omega)$. For $\frac52<a<\frac72$ the contraction of Step 3 works unchanged, since $\mathrm{Re}[(a-\frac52-2\tau)\log\zeta]\ge-1$ for small $\tau$. So $f_0$ still has an **isolated logarithmic** branch point. Only branch points of *other* zeros accumulate at $t=-\frac12$. So the threshold in this argument is $\frac52$, not $\frac72$ (T9 tests $a=3$ and $a=2.75$). "With a larger one (PIE) fails" is plausible (the zero near $s=-\frac12$ gets speed of order $t^{(a-7/2)/2}$) but is not proved. **Repair:** correct or delete the remark; the proof does not use it.

### E3. Error of description. Remark 5.1, last sentence

In [GJ, 7.1, 7.2] a real zero function is infinite on a whole real interval. Here each $f_n$ continues across $\mathrm{Re}\,t=0$ through the gaps between its finitely many branch points, so the line is not a natural boundary for any $f_n$. Say instead that branch points of the multivalued function accumulate at every point of the line. The description would fit $M_{\rm III}$ (S1, item 2).

### Minor gaps

* **m1** (Sec. 5, Step 4). $U(r')\subset U(r)$: for $r'<r/4$ the sets $\Omega_{r'}$ and $\Omega_r$ are disjoint. Add: for $n\ge\max(n_0(r),n_0(r'))$, $w_n$ is holomorphic on the convex set $\{\mathrm{Re}\,t\ge\frac{r'}4\}\cap\mathbb D_r$, which contains both.
* **m2** (Sec. 5, Step 4). "Distinct since their $s$-values tend to $\infty$" gives distinct points of the surface, not of the $t$-plane. Add: for one $n$ there are about $\frac r{2\pi}L_n$ distinct $t_n$, a number that is unbounded in $n$.
* **m3** (Sec. 6, Step 3). $U(\rho)$ is shown to be closed over the punctured disc, but Section 1 defines $U(r)$ over the full disc. Add: by Lemma 3(ii), $f(-\zeta^2)\ne0$ for $\mathrm{Re}\,\zeta\ge\ell+1$, so there are no limit points with $\tau=0$.
* **m4** (Lemma 6). The numbering independent of $K$ is not constructed. Enumerate along an exhaustion $K_1\subset K_2\subset\cdots$, at each stage first the zeros that are singular on $K_\nu$.
* **m5** (Table, row IE). Theorem 2 does not literally say that the speed is unbounded. Add: by (5.4), $\frac{dw}{dt}\approx\frac{L_n}{\pi\tan\pi\varpi}$, so $|f_n'|\to\infty$ as $n\to\infty$ away from the branch points.
* **m6** (Regge paragraph). Lemma 1(b) needs $\mathrm{Re}\,w<1$, which is not true "outside a sector". For $\mathrm{Re}\,s\ge1$ use (5.1) or the second half of the proof of (6.1).
* **m7.** Give the reader the scales. For $t_*=0$, $r=\frac14$ the proof needs $\log n_0\ge64$, i.e. $n_0\sim10^{28}$. In Theorem 3, $\rho$ cannot exceed about $0.0275$ (T4).
* **m8.** Section 0 cites a "Sec. 9" that is not in the file.

---

## (iii) Numerical tests

Evaluation: $N_{\rm I}$ from the series (2.1) and from an independent closed ${}_2F_1$ form (they agree to $3\cdot10^{-178}$), $f$ from Kummer's $U$; both checked against quadrature of the defining integrals. Zeros are continued by a predictor–corrector on the exact entire numerator.

| | test | result |
|---|---|---|
| T1 | (5.1) against (2.1), 5 points, $\sigma=\pm$ | relative error $\le4\cdot10^{-29}$; $\vert\eta\vert\sqrt x$, maximum over 4 sample directions: $0.18,\,0.089,\,0.045,\,0.022$ at $x=20,80,320,1280$ |
| T2 | Branch points of $M_{\rm I}$, exact $N_{\rm I}$ | $n=21,60,200,201$, three points each. E.g. $t_{60}=-0.2593$, $t_{200}=-0.2091$ and $-0.1148\pm1.0185i$, $t_{201}=-0.0090-1.5503i$; $\vert w-n-\frac12\vert\le0.013$. In all 12 cases a loop based at $\mathrm{Re}\,t=1$ swaps $f_n$ and $f_{n+1}$ |
| T3 | Theorem 2 with $r=\frac14$ exactly, $n=10^{40},10^{60}$, $t_*=0,\,0.7i,\,2i,\,-5i$ | 3–6 branch points with $\vert t-t_*\vert<\frac r2$ (formula: 3.7 and 5.5). In all 8 cases a loop that starts in $\Omega_r$ and stays in $\vert t-t_*\vert\le0.14$ swaps $n$ and $n+1$ |
| T4 | (6.1), (6.2), Lemma 3(ii): $\vert\zeta\vert=6,12,24,40$, 7 directions incl. $\mathrm{Re}\,s=1$ and $\mathrm{Re}\,\zeta=1$, 4 values of $\tau$ | (6.1): relative error times $\vert s\vert$ is $0.61$–$0.65$ everywhere. (6.2): $\vert\omega\vert\vert\zeta\vert^{1/2}$ falls from $1.08$ to $0.36$ |
| | $f_0$ for $t\downarrow-\frac12$ | $\tau=10^{-3},10^{-8},10^{-20},10^{-40}$: $f_0=-7.013,-75.88,-525.9,-2142.5$; ratio to $-\frac14\log^2\tau$: $0.588,0.894,0.992,1.010$ |
| | Monodromy of $f_0$ around $-\frac12$ | never returns at radius $0.005$, $0.02$ (6 turns), $0.025$ (4 turns, both directions), $0.027$ (4 turns). E.g. at $0.02$: $-1.64,\ 11.2+6.6i,\ 44.8+16.4i,\ 98.2+27.5i,\dots$, as (6.3) predicts. It **does** return after one turn at radius $\ge0.028$; the nearest branch points I found are at $\vert\tau\vert=0.0275$. Consistent with Theorem 3 |
| | Step 1 of Section 6 | $M_{\rm II}(\cdot,t)$ strictly monotone with exactly one zero in $s<-\frac12$ for 9 values of $t$; $\max P=0.90\le\frac43$ |
| T5 | S1: zeros of $N_{\rm I}(\cdot,0)$ | exactly $5,10,20,35$ zeros in $\vert s\vert<5.5,10.5,20.5,35.5$, one near each integer, all simple |
| | S1: single sheets $f_{12},f_{13},f_{30}$ on $[-1,1]\times[0,3]$ | bounded ($\vert f_n-n\vert\le4.8$), with 2–3 branch points each off the real axis |
| T6 | S1: $M_{\rm III}$ | $f_0\tau^2/(-c^2)=1.006$ at $\tau=10^{-3}$. Branch points $\tau_m$ for $m=3,5,8,12,20,30,45$: $\vert\tau_m\vert=0.00372\to0.00117$, $\arg\tau_m/\frac\pi2=0.940\to0.986$. $s_{45}=90.490+2.683i$ (predicted $90.486+2.679i$). In all 7 cases $f_0$, continued from the positive $\tau$-axis along $\vert\tau\vert=\vert\tau_m\vert$, is one of the two colliding zeros |
| T7 | S2: Remark 2's example, constant $\tilde B_n$ | relative error between $0.7\cdot10^{-5}$ and $4.9\cdot10^{-5}$ at $m=10^4$, falling like $1/m$, on both sides of both cuts |
| | S2: $M_{\rm I}$ at $s=0.3+0.45i$, $t=-0.4\pm0.004i$, $\tilde B_n=-\frac1ne^{(s+t)/n}$ | $N_{\rm I}/\prod_{n\le k}$ converges to about $1.024-0.272i$ on both sides of the cut. Relative difference of the two sides: $1.5\%,0.9\%,0.35\%,0.12\%,0.01\%$ at $k=32,64,128,200,260$ (the last value is partly luck; averages over two consecutive $k$ differ by $0.2\%$) |
| T8 | Table: residues, $n\le15$ | degrees $n$ and $n+1$; positive on $[0.5,8.9]$ (minimum $0.625$ and $0.928$) |
| | Table: NR | $\tilde S_i$, $i,j\le20$: no recombination. Real recombinations of $M_{\rm I}$: $(s,t)=(-0.76,3.37),(-0.49,5.17),(-0.39,7.11),(-0.33,9.07),(-0.29,11.05)$, all at $s<0$ |
| | Table: IE | $\vert f_n'\vert$ at $t=-\frac12+0.3i$ grows: $1.47,1.70,2.08,2.29$ for $n=10,40,160,320$ |
| | Table: Regge, $t=0,-0.3,-1.2,-3.4$, $\vert s\vert=50,200$ | $M_{\rm I}$ bounded, $M_{\rm II}/\vert s\vert$ bounded |
| | PIE sample on $D$ (372 zeros in all) | $\max\vert f'\vert\min(1,\text{gap})=1.51$ for each of $M_{\rm I},M_{\rm II},M_{\rm III}$. This is a sanity check, not a scan |
| T9 | E2: exponents $a=3$ and $2.75$ | $f_0$ does not return in 5 turns and follows the logarithmic tract. For $a=3$ the branch points of other zeros drift slowly towards $\tau=0$: $\vert\tau\vert=0.026\to0.018$ for $s=12\to168$. $\vert\tau\vert s^{1/4}=0.049,\,0.054,\,0.058,\,0.070,\,0.067$ (not monotone); the predicted limit is $0.079$, so this only weakly tests the rate |

**Not tested:** the claim that (PIE) fails for exponents above $\frac72$, enhanced crossing symmetry, Gegenbauer positivity, and anything specific to Sections 2–4.

**Reading the logs.** `t07`: 2 of the 28 rows (T4) are "nan" at the first precision; `t07b` recomputes them at 6000 bits and they agree with the others. `t08a`: the "nan" entries are predictions outside their range, not values of $f_0$. `t11`: at $|s|=400$ five of the eight Regge entries were lost to cancellation, so I use only $|s|=50,200$. `t10b` extends `t10` to $i,j\le20$ and skips the scan for recombinations, hence its empty lists. `t17` reports 8 of 9 values of $t$ because for $t=0.97$ the zero lies between $-\frac12$ and its first grid point; `t17b` resolves it. For $M_{\rm III}$ I also tried $\tau=3\cdot10^{-4}$; the evaluation underflowed and I dropped the point.

---

## (iv) Overall judgement

**Theorem 3 is correct and its proof is complete.** It refutes Assumption 2 in every reading: a real PIE zero function runs to $-\infty$ at $t=-\frac12$ on its principal sheet and has an isolated logarithmic branch point there. This is the case [GJ] single out after Remark 16.

**Theorem 2 is correct as mathematics.** I tried to break (5.1)–(5.4), the identification of the two colliding zeros, and the family $U(r)$, and found only one-line omissions. As a refutation of Assumption 1 it is valid for the multivalued function and invalid for the single-sheet $f_n$ of [GJ, Sec. 2.3]. The manuscript must say so. I recommend making $M_{\rm III}$ the main example: beyond Sections 4–6 it needs only a routine derivative estimate, it reproduces the paper's own mechanism (7.7) outside $D$, and it settles Assumption 1 in every reading.

**Theorem 4(a) is correct under (H$_\Omega$), but the theorem as a whole claims too much.** To the question whether the factorization holds if the assumptions are imposed only on $D$ it gives this answer: yes on $\mathbb C\times D$, without accumulating poles, if Assumption 1 is imposed on $D$ uniformly in $n$ and the bound (PIE) is uniform. It does not show that the uniformity is necessary (S2), and it does not cover the accumulating-pole case, the only one in which [GJ] use the factorization for PIE S-matrices (S3).

**Claimed but not proved in my sections:** "cannot be dropped" (Remark 2), the headline of 4(c) for $M_{\rm I}$, both halves of Remark 6.1 (the first is false), the NR row (false), Lemma 6 under the definition of PIE that Section 1 adopts (S4), and any link from Assumption 1 on $D$ to [GJ, Theorem 4] (S3). Everything else is proved, given Theorem 1 and up to the minor gaps m1–m7.

**Logic of the whole.** The task is to prove or refute the assumptions "for every partially intrinsically extremal positive S-matrix" (task.md), so one counterexample is enough. Given Theorem 1, Assumption 2 is refuted. Assumption 1 is refuted for the multivalued function by $M_{\rm I}$, and in every reading once $M_{\rm III}$ is added with a written-out proof of item 3 in S1.

**Recommendation:** major revision of the presentation. The core results stand. S1–S4 and E1–E3 must be fixed before submission; all have short repairs.
