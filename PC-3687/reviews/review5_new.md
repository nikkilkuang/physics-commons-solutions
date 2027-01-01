> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked new and changed
> passages: Theorem 3(b), (c) (Sec. 6.3, 6.4), 6.5, Sections 0, 1, in the version of 22:06 UTC of the text; line and
> section numbers refer to that version. The report is unchanged below the line, except that the container path of the
> run folder is removed (paths are now relative to the run folder) or replaced by "the run folder" (2 places;
> `../EDITS.md`). The reviewer's own scripts are in `scripts5/` (same path edits). Its session record is
> `../trace/subagents/review5_new-a23f8402dcd20cd86/`. See `README.md` in this folder.

---

# Review 5: new and changed passages of solution.md (review_pack5)

Status: complete. Read: `solution.md`, `problem.txt`, `changes.md`, `gj/S-Matrix_AG.tex`, `code/`, `data/` of the pack; no other file of the run folder. Own scripts and outputs: `reviews/scripts5/`. Line numbers refer to `solution.md`.

**Result.** I tried to break Theorem 3(b) and 3(c) and did not succeed: I found **no gap** in Sec. 6.3 or 6.4, and none of the findings below invalidates a theorem. The most important finding is not an error: an item that Sec. 9 lists as "not decided" can be decided with the write-up's own method, and 6.5(ii) is too weak without it (finding 1).

## 1. Verdicts

| Task | Passage | Verdict |
|---|---|---|
| 1 | Sec. 6.3, Theorem 3(b): (S1), (S2), "Following zeros", Steps 0, 1, 2, 3 | correct as written |
| 1 | Step 4 | correct after small repair (description of $O$, finding 7) |
| 2 | Sec. 6.4, Theorem 3(c), parts (1), (2), (3) | correct as written |
| 2 | bracketed extension of Step 0 (bound for each $n$ separately) | correct as written (the bound for $f_n$ must hold on all sheets of $f_n$) |
| 3 | 6.5(i), bullets 1, 3, 4 (incl. the proof about the weak reading) | correct as written |
| 3 | 6.5(i), first paragraph and bullet 2 | correct after small repair (findings 3, 5) |
| 3 | 6.5(ii), [GJ, Theorem 4] | correct after small repair (findings 1, 6); residue formula correct |
| 4 | Sec. 0 (Theorem 3, bullets, "What is proved") | correct after small repair (findings 2, 3); headline is honest |
| 4 | Sec. 1, "PIE" | correct after small repair (finding 4) |
| 5 | bracket at the end of 2.5; Remark 2.2 with quotations; "Uniformity" in 6.5(v); Sec. 7 row | correct as written |
| 5 | Remark 2.1 | correct after small repair (finding 8) |
| 5 | Sec. 8, rows `segments.py`, `acc_poles.py` | numbers reproduced; wording of one row (finding 9) |
| 5 | Sec. 9 | correct, but one "not decided" is decidable (finding 1) |

All quotations from [GJ] that I compared are verbatim, and the section, equation, theorem and remark numbers I looked up are right.

### Why I believe Theorem 3(b) (points where I expected a gap)

* *Following zeros.* A zero cannot escape on a path of finite length (Lipschitz bound), so it has a limit at every point of the path; near the limit the zeros are the roots of a Weierstrass polynomial, so singularities do not accumulate along the path. At a multiple zero the arriving and departing branches can be matched one to one. Fine.
* *Step 1.* The set over which $t'$ is minimised is closed, bounded and contains $(s_*,t_*)$. $|s'|\ge\rho$, so $t'$ is no end point. For $t<t'$ both zeros are simple because their positions $(z_a(t),t)$ stay in the same cone, $|z_a(t)-s_*|\le C(t'-t)+C(t_*-t')$. They start at different poles because the $m_j^2$ are simple zeros, and $j,j'\ge2$ because $\rho>|m_1^2|$. The value $m_{j-1}^2$ at $m_{i+1}^2$ really is proved (via (S2) at $m_{i+1}^2$), not assumed.
* *Step 2.* The inverse function is a zero germ at the point $u_j(t)\in I_{j-1}\subset D$, so the bound applies to it. This needs the bound for *all* germs over $D$, which is the definition in Sec. 1. Points with $u_j'=0$ are isolated, so $|u_j'|\ge1/C$ extends to them by continuity and they do not exist.
* *Constants.* $\rho+CL$ (no multiple zeros; following back stays $\ge\rho$), $\rho+2CL$ ($u_j$ stays $\ge\rho+CL$), $\rho+3CL$ (all zeros over $I$ are $u_j$'s), $\rho+4CL$ (complex $t$; $Cr_i\le L/(4C)\le CL$ because $C\ge1$) are consistent.
* *Step 4* gives the precise version of (A$_O$), not only the informal one.
* *Counterexamples tried.* (i) Nodes, from multiplying $V$ by a crossing symmetric polynomial: they concern only finitely many zero functions at large $|s|$ near a given segment. (ii) Branch points inside $D$: literal PIE does allow them if they are cusps $s-a=c(t-b)+e(t-b)^{3/2}$, $c\ne0$ (both $f'$ and the derivative of the inverse are bounded); Steps 1 and 3 cover this case. (iii) Shrinking or growing pole spacings: they change only $r_i$, $\rho_i$. (iv) Finitely many poles: the claims about large $j$ are empty and the proof still works, if there are at least two poles.

## 2. Findings, most serious first

### Finding 1 (6.5(ii), line 512; Sec. 9, line 624). An open item can be decided, and the literal reading does not fit the example of [GJ]

Sentences: "*Not decided:* whether such an $M$ can be PIE with finite-order branch points excepted" and "If this means that $M$ is meromorphic, in particular single-valued, on $\mathcal S\times\mathcal S$, then by Theorem 3(b) no such S-matrix is PIE in the literal sense".

(a) **The open item has the answer no.** *Claim: if the poles accumulate and $M$ is single-valued on $\mathcal S\times\mathcal S$, then $M$ is not PIE as in the problem statement either.* Proof, extending the bracket at the end of Step 0:

1. Let $x\in I_1$. Choose $R>|m_\infty^2|$ with $N(\cdot,x)\ne0$ on $|s|=R$, and a compact interval $B\subset I_1$, a neighbourhood of $x$ in $I_1$, with $N\ne0$ on $\{|s|=R\}\times B$. A zero with $|s|>R$ that is followed inside $B$ does not cross the circle.
2. It does not run to infinity. Follow it on the real axis up to a point $t_*\in B$, passing the branch points on small smooth bumps, so that this is an analytic continuation along a path. By hypothesis the germ is holomorphic at $t_*$ or has a singularity of finite order there. In the second case it is isolated, and either $f$ has a finite limit or $f\sim c(t-t_*)^{-\alpha}$, $\alpha>0$. In the latter case $|f'|\sim\alpha|c||t-t_*|^{-\alpha-1}$, while $r=|t-t_*|$ near $t_*$; this contradicts $|f'|\le Cr^{-\kappa}$, $\kappa<1$.
3. So all zeros with $|s|>R$ can be followed through $B$, with multiplicities. If the zeros over one $t_0\in B$ are bounded, $p<\infty$ of them have $|s|>R$; if there were $p+1$ over another $t\in B$, following them back would give $p+1$ over $t_0$. So there are exactly $p$ over every $t\in B$. By Rouché's theorem on a larger circle they are locally bounded, hence bounded over $B$.
4. The set of all $t\in I_1$ over which the zeros are bounded is open and closed in $I_1$ and contains $m_1^2$, by (S1). So it is $I_1$, with a common bound, in contradiction to (S3) for $s_1\to\infty$. $\square$

Only two properties are used, and only at points of $I_1$: singularities have finite order, and zero functions have no infinite limits.

(b) **"Not PIE in the literal sense" says little about [GJ, Theorem 4].** For the zeros $\sigma=q^n/\tau$ of the Coon amplitude $f_n'(t)=-q^n/\tau^2$, which is $-q^{n-2i}$ at $t=m_i^2$. So for *every* $n$ it is unbounded on $\bigcup_iI_i$, and the Coon amplitude is itself not PIE in the literal sense on any $D\supset\bigcup_iI_i$ (nor with the bound (PIE)), although [GJ] say: "The Coon amplitude satisfies the conditions of theorem 4". So for accumulating poles [GJ] presumably mean a bound that is local near each segment. A reader can object that 6.5(ii) excludes a class which nobody meant.

*Repair.* Say in Step 0 that the bound is needed over $I_1$ only (the proof shows this). Put the claim of (a) into 6.5(ii), e.g.: "The proof uses the bound over the compact segment $I_1$ only. So no single-valued $M$ with accumulating poles is PIE in the literal sense, not even locally, nor with finite-order branch points excepted. (The Coon amplitude satisfies the bound locally, but not on all of $\bigcup I_i$: $f_n'=-q^n/\tau^2$.)" Delete the first half of the "Not decided" item in Sec. 9; the second half (multivalued $M$) stays.

*Optional.* The proof of [GJ, Theorem 4] itself shows that the class has to be multivalued: it derives $\prod_nK_n(s,m_i^2)=y(m_i^2)(s-m_\infty^2)^i$ for the zero-free factors. The winding number of a single-valued zero-free $K$ around $m_\infty^2$ cannot depend on $t$, but here it is $i$. This one line would make 6.5(ii) more convincing and fairer.

### Finding 2 (Theorem 3(b), line 46; bullet, line 52). The uniform constant is not visible in the headline

Sentence: "If $M$ is PIE in the literal sense of [GJ, Def. 5], i.e. $|f_n'|\le C$ on $D$ for all zero functions". [GJ, Def. 5] says "$|f_i'(t)|$ is bounded within $D$ for all $i$", which literally allows a bound that depends on $i$. Steps 1, 2 and 3 need one constant for all zero functions and all sheets. Secs. 1 and 9 say so (line 622: "If the bound in the literal definition may depend on $n$, the proof of Theorem 3(b) does not apply"), but the theorem and the bullet "For S-matrices that are PIE in the literal sense … it always holds there" do not. With bounds $C_n$ I can still get the conclusion of Step 1 for large $|s|$ (a large zero that has a branch point over $I$ was joined there by a zero from another pole interval, that one by a third one, and so on; all of them belong to one multivalued function, so with its bound $C_n$ the chain has finite length and ends at one of the finitely many zeros that are small over $m_i^2$; so only a bounded region is affected). But Steps 2 and 3 cannot be adapted: the gaps may shrink for $j\to\infty$, and non-real cusps may then accumulate at a point of $I$. I have no counterexample.

*Repair.* In (b): "with one constant $C$ for all zero functions $f_n$ and all their sheets"; in the bullet: "PIE in the literal sense with a uniform bound". Mention that [GJ, Lemma 3] needs the uniform bound as well.

### Finding 3 (6.5(i), bullet 2, line 508; title of the bullet in Sec. 0, line 52). Incomplete reason, and a title that promises more than is proved

Sentence: "We do not know whether it follows, for some $O$, from the bound (PIE): the inverse functions used in Step 2 above are then not uniformly Lipschitz." The first obstruction comes earlier. Already "On a path of length $\ell$ the zero moves at most by $C\ell$" is not available: for a path that passes $m$ equally spaced branch points of $f_n$, integration of (PIE) gives only $C'\ell^{1-\kappa}m^\kappa$, and nothing bounds $m$. So Step 1 needs a new argument, too. (The local argument of finding 1 shows that no single zero escapes to infinity over $I$. It does not exclude a cascade of recombinations coming in from infinity, in which every single zero moves only a little.)

The title "*Near the pole segments, where [GJ] use it, it survives.*" is proved for the literal version only; for the version of the problem statement it is open, as the same bullet says.

*Repair.* "… from the bound (PIE): neither the estimate $C\ell$ for the displacement of a zero (Step 1) nor the uniform Lipschitz bound for the inverse functions (Step 2) is available." Title: "Near the pole segments, where [GJ] use it, it survives for uniformly bounded $f_n'$."

### Finding 4 (Sec. 1, line 69). Two inaccurate sentences about (PIE)

(a) "This implies a bound $|f_n'|\le C_\eta$, uniform in $n$, at all points of $D$ whose distance from the branch points of $f_n$ is at least $\eta$". With the definition in Sec. 1, a singularity of finite order also can be a pole ($q=1$) or a point where $f\sim(t-t_1)^{-\alpha}$. In $D$ these are excluded by (PIE), but not at points outside $D$ with distance $<\delta$; there $r$ is the distance to a pole, which is not a branch point. *Repair:* "from the singularities of $f_n$", or require (PIE) on the $\delta$-neighbourhood of $D$.

(b) "$M_{\rm I}$ is PIE in both versions, because it has no branch points in $D_{\rm I}$." The second version also requires that all singularities at distance $<\delta$ from $D_{\rm I}$ have finite order. This is true, but the reason is 6.5(v) ($-\frac12$ is the only exception, and it has distance $1$ from $[\frac12,\infty)$). *Repair:* add "and, by 6.5(v), only singularities of finite order at distance $<\frac12$ from it", with $D_{\rm I}$ thin enough.

### Finding 5 (6.5(i), first paragraph, line 505). "Irrelevant" is too strong

Sentence: "For this one needs (6.7) on a neighbourhood $O\subset D$ of the segments $I_i$ only, and what the zero functions do outside $O$ is irrelevant." This is right for the points at which the canonical form is evaluated. But the theorems of [GJ] also assume enhanced crossing symmetry, and their definition demands "The convergence is uniform in the entire $s$ and $t$ plane". So the hypothesis EC has to be restated over $O$. Also 3(c) excludes (C$_O$), the single-valued form, and not (6.7) as printed with $f_n$ on a cut domain ($M_{\rm I}$ in 6.5(v) shows the difference).

*Repair.* "… is irrelevant, if enhanced crossing symmetry is also required for $s,t\in O$ only." In 6.5(ii) one half sentence: "(C$_O$), i.e. the single-valued form of (6.7)".

### Finding 6 (6.5(ii), line 514). "Only" needs a reason

Sentence: "this is a polynomial in $s$ for $i\ge1$ only after multiplication of the amplitude by $\exp\big(\frac{\log\sigma\,\log\tau}{\log q}\big)$, which is multivalued around the accumulation points." The formula is right (test below). That no *single-valued* factor does the same is not shown. *Repair:* "No single-valued factor can do this for all $i$: the residue at $\tau=q^i$ has the winding number $-i$ around $\sigma=0$, and that of a zero-free factor holomorphic in $(\mathbb C\setminus\{0\})^2$ does not depend on $\tau$."

### Finding 7 (Step 4, line 491). Slip in the description of $O$

Sentence: "so $O=\{x+iy:\ x>m_1^2-r_1,\ |y|<h(x)\}$". Wrong if $r_2>L_1+r_1$ (possible for $L_2>4C^2L_1$), and wrong on the right side if there are finitely many poles. *Repair:* "$O=\{x+iy:\ x\in J,\ |y|<h(x)\}$ with an open interval $J$ and $h>0$". The conclusion is unaffected. While at it: say that $M$ has at least two poles (otherwise $\bigcup_iI_i=\emptyset$), and that $d$ is chosen real on $\mathbb R$ ("$N$ is real").

### Finding 8 (Remark 2.1, line 196). A numerical statement without its range

Sentence: "Numerically there are exactly two branch points between $\hat t_{k-1}$ and $\hat t_k$". With (2.14) this is false for $k=7,8,9$ and true for $10\le k\le20$ (own computation; for $k=7$ both, for $k=8,9$ one of the two points lie beyond $\hat t_k$). *Repair:* "for $10\le k\le16$".

### Finding 9 (Sec. 8, `segments.py`, line 589, and `acc_poles.py`). Wording

(a) "$0.9982\le|f_n'|\le1.0018=:C$" is the maximal speed for *real* $s,t\ge1$, not a constant of Theorem 3(b). At the complex $t$ of the same row I find $|f_n'|$ up to $1.0072$, and the displacement $0.24989$ is slightly larger than $C\,r=0.24955$. The statement made ("less than half a gap") is true. *Repair:* "$C$ := the maximum over real $t$; this tests the conclusions of Steps 1–3, not their constants".

(b) The docstring of `code/acc_poles.py` cites "6.3(ii)"; it should be 6.4 and 6.5(ii).

## 3. What I tested numerically

Own code throughout (python-flint/Arb, mpmath), except for the reruns.

| Test | Result |
|---|---|
| **Theorem 3(b) on the Veneziano amplitude** $V$ (`veneziano_thm3b.py`): zeros of $1/\Gamma(1-s-t)$ by a sign scan, $i=1,2,3,5,8$, 19 values of $t$ per segment, $j<29$ | 2755 zeros, exactly one in every $(j-1,j)$; slopes $-1$; smallest gap $1.0$, equal to the bound $L/C=1$ of (S4), so (S4) is sharp; boundary values $u_j(m_i^2)=m_j^2$, $u_j(m_{i+1}^2)=m_{j-1}^2$; six argument-principle counts at real and complex $t$ equal the number of zeros $k-t$ |
| **Theorem 3(b) on $M_{\rm I}$**, real $t$ (`mi_thm3b.py`), same segments, $2\le j\le29$ | sign change in every $(j-1,j)$; speeds $0.99817\ldots1.00184$; smallest gap $0.99944\ge L/C=0.99817$; end values as in the proof |
| Step 3 on $M_{\rm I}$, $t$ at distance $0.2491$ from $I_1,I_2,I_4$ (`mi_step3.py`) | largest displacement $0.24989$; smallest distance of two zeros $0.99911$; argument-principle counts agree; $\max\lvert f'\rvert=1.00719$ |
| (S2) | on $V$ and $M_{\rm I}$ exact, but trivial: there $R_j(i)=R_i(j)$ and the slope is $-1$. On $M_{\rm II}$, where the slopes differ from $-1$ (e.g. $-1.2839$ at $(2,1)$): largest relative deviation $3\cdot10^{-17}$ (`s2_mii.py`) |
| (S3), both examples of `acc_poles.py` (`coon_and_s3.py`) | roots for $i=1,2,3$ agree with `data/acc_poles.txt` in all digits compared |
| Residue in 6.5(ii), $q=0.5,0.7$, $i=0,\dots,4$ (`coon_and_s3.py`) | residue divided by $\sigma^{-i}\prod_{n<i}(\sigma q^i-q^n)$ is constant in $\sigma$ (absolute deviation $\le6\cdot10^{-37}$); winding number around $\sigma=0$ is $-i$ ($i\le3$) |
| Remark 2.1 and table in Sec. 8 (`remark21.py`, `remark21_odd.py`) | all tabulated pairs confirmed; all $k=7,\dots,20$ computed; distance times $k2^k$ $=3.87,4.60,5.07,5.40,\dots,6.27\ (k=16),\dots,6.49\ (k=20)$, compatible with the limit $6.8$ |
| Rerun of `segments.py`, `acc_poles.py`, `gj_example.py` (6 processes) | outputs identical to `data/` |

<!-- OPENQ -->

## 4. What I did not check

* The sections not listed in `changes.md` (used as given; I noticed no contradiction with a changed passage).
* The descriptions of the Physics Commons submissions #5044, #5652, #1761, #12814, the JHEP reference and the DLMF numbers (no network).
* `solution.pdf` and `figure1.png` against `solution.md`.
* The complete `run_all.sh`, in particular `mi_pencil.py` as a main program and the scripts of the unchanged rows.
* The weak-reading statement 6.5(i), bullet 4, numerically (I checked its proof only).
* Theorem 3(c) numerically beyond (S3): the example in `acc_poles.py` shows the branch points at $t^{(1)}$, but I did not recompute them independently.
