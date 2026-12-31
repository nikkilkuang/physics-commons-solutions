> **Header note (added for the submission).** This is the report of the run's referee "analysis": a subagent of the run,
> of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it is not an
> independent review. The report is unchanged below the line, except that the container path of the run folder is
> removed (`../EDITS.md`). It read a copy of `solution/` frozen at 21:15 UTC; the run's repairs after the two reports are
> recorded in `../log.md` (21:46 UTC). Its working folder (`scratch/review_v1/A/`) and the folder `prior/` that it
> mentions are not included. See `README.md` in this folder.

---

# Referee report 1: analysis (everything outside the computer part)

## (a) Date, material

- Work from 2026-12-31 21:15:51 UTC to 21:46 UTC (`date -u`); the report was written at 21:44 and corrected in two entries (Lemma 2.3, Lemma 2.4) afterwards. The reviewer is an AI agent with a fresh context (Claude Opus 5.6, the same model that is named as the author of the text; this is a limit on independence).
- `solution.md`: sha256 `b1cc27b94ed0130aefd9e26a616107de8cee4a3fd46fcb7c24bc03324437d6b4` (checked at the start and at the end).
- Read completely: `solution.md`, `code/check_tail.py`, `notes/novelty_check.md`, `data/curve_output.txt`, `data/tail_output.txt`. Read without checking: `code/certify_curve.py`, `code/fourier.py`, `code/propose_centers.py`. Used as input only: `data/centers.json`. Not opened: `data/curve_certificate.json`, everything else under the run folder.
- Sources opened: arXiv 1801.09806v1 [J], 1704.00029v1 [BJ], 1705.02432v1 [JLM], 0909.4107v2 [Le], 2506.07660v1 [LN], 1801.04325v1 (arXiv predecessor of [BR]); GitHub issues #148 and #11278 with comments; `period-curvature.md` (commit 79c28f40) and `RETURN.md` (commit e10fa7e2); metadata of the published papers through doi.org.
- My own programs are in `scratch/review_v1/A/work/`. "Numerically" below means floating point with my own time-domain solver `dde.py` (method of steps, piecewise Chebyshev polynomials), which shares no code with the authors' programs, unless ball arithmetic is mentioned.

## (b) Verdict

**Does the text, together with the statements of Section 4, prove Theorem 1? YES.**

I found no FATAL item and no GAP. The problems in (d) are 2 MINOR and 5 WORDING; none of them touches the proof. The verdict is conditional on Lemma 4.1 (which I did check) and on Propositions 4.5 and 4.6 (which I did not check, see (e)).

## (c) Entries for every statement and step

"By hand" = re-derived line by line.

### Section 1

| Item | Verdict | What I checked |
|---|---|---|
| Definitions | correct | By hand. The least period is well defined on $\Pi$: two periodic solutions with the same $\mu$ and history agree for $t\ge0$, hence have the same least period and agree everywhere. For $\mu>0$ the points $\mu_k^*$, $k\ge0$, are all Hopf points. |
| Theorem 1 | exactly what is proved | Compared clause by clause with Section 8: components, neighbourhood of $(\mu_k^*,0)$, one orbit for $\mu>\mu_k^*$ and none for $\mu\le\mu_k^*$, $C^1$ dependence in $\mathbb R\times C^1(\mathbb R/\mathbb Z)$, limits, (c) with "$>$" only for $k\ge1$. All notions in the statement are defined. The two "special cases" do follow from it (for $k\ge1$ the least period is $<1/k\le1$, so a SOPS lies in $\mathcal C_0$). |
| "What the proof uses" | one input missing | Problem 2. |

### Section 2

| Item | Verdict | What I checked |
|---|---|---|
| Lemma 2.1 | correct | By hand; the recursion for the majorant also with sympy (explicit solution of $u'=\mu(u+u^2)$). |
| Lemma 2.2, parity and drop | correct | By hand for zeros of every order $m\ge0$ at $t_1-1$, both cases. Test with exact solutions of $w'=-g_0w(t-1)$, $g_0=1,5,9$, with imposed zeros of order $m=1,\dots,5$ at $t_1-1$ and $m+1$ at $t_1$; sign changes counted with certified ball arithmetic: 45 of 45 cases behave exactly as in the proof (drop 2 at $t_1$ for odd $m$, at $t_1-1$ for even $m$, never an increase). A first floating-point version of this test showed mismatches; the cause was my sampling too close to neighbouring zeros, not the lemma. |
| Lemma 2.2, recurrence, (a), (b) | correct | By hand. Only finitely many points $r_i$, among them $t-1$ and $t$, are used, so pointwise convergence is enough. (b) also covers $w$ without zeros. |
| Lemma 2.3 | correct | By hand: orientation at the half-axis, winding number = number of upward zeros, (2.2) with strict inequalities (so $1/T=k$ and $1/T=k+\frac12$ are excluded), uniqueness of $k$, (c), converse. Algebra with sympy. Numerically for 12 rescaled orbits ($k=1,\dots,9$): one upward and one downward zero per period, winding number 1 about 0, no self-intersection, $1/T$ in the right window, (2.2). |
| Lemma 2.4 | correct | By hand. The pigeonhole choice of $n_j\ge j$ works for commensurable and incommensurable periods alike; $w\equiv0$ is exactly the conclusion. Numerically: six pairs of orbits brought to a common $\mu$ (e.g. $\alpha_1=2$, $m=3$ and $\alpha_2=2.46400142$, $n=2$, $\mu=28.41646$): the curves are disjoint (distance 0.07 to 0.48) and nested, and the windows $(t-1,t)$ that end at a zero $t$ of $w$ all contain the same even number of zeros (three values of the shift $\eta$ per pair). |

### Section 3

| Item | Verdict | What I checked |
|---|---|---|
| Lemma 3.1 | correct | By hand. $C^1$ convergence on compact intervals follows from (1.1); three simple zeros persist. |
| $\Pi^k$ open and closed | correct | $T>0$ is continuous and the windows are open and disjoint, so each $\Pi^k$ is open, and closed as the complement of the union of the others. |

### Section 4 (use only)

| Item | Verdict | What I checked |
|---|---|---|
| Lemma 4.1 | correct | Statement and proof by hand; (4.2) against the differential equation and (4.6) with sympy. |
| Use of Propositions 4.5, 4.6 | exactly as stated | Section 6 uses: $x(\cdot)$ is $C^1$ on the closed interval with values in $\mathcal X$ (norm (4.3) controls $\sum\lvert k\rvert\lvert z_k\rvert$); $s>0$ only for $\omega<\pi/2$; $\tau>0$; $x(\pi/2)=x^*$; $\alpha'<0$ on the closed interval; $a_*>3$; $X(-1)<-a_*+0.0495<-a_*+\kappa$. Nothing more is used. |
| Consistency (no proof) | agrees | My solver gives $a_*=3.007631340$ and $X(-1)+a_*=0.0494065$. At six nodes the centres and my orbits agree in the period to all 9 printed decimals and in the profile up to $4\cdot10^{-12}$ to $9\cdot10^{-7}$. The unmodified programs reproduce the recorded outputs. |

### Section 5

All statements hold for every good orbit and every $a\ge3$, not only at $a=3$ or for one orbit: they are derived for all histories with $0\le h\le\kappa$.

| Step | Verdict | What I checked |
|---|---|---|
| Prop. 5.1(a) Pulse, (5.5), (5.6) | correct | By hand, sympy. |
| Signs on $[0,2a]$, Mass, Signs on $[2a,3a]$, Return, (5.7) | correct | By hand. All claims of (a) numerically for 6 values of $a\in[3,5]$ and 68 histories each (extreme, step-shaped and random $h$); no violation. |
| Prop. 5.1(b), (5.3), (5.4) | correct | By hand, including the ranges in which (5.7) is applied. Numerically for the periodic orbits at $a=3$, $3.0076$, $3.25$, $3.5$, $4$, $5$, $6$; no violation. |
| Table, monotonicity in $a$ | correct | All eight rows recomputed with interval arithmetic; every "worst case" argument checked by the sign of the derivative. |
| Lemma 5.2: (5.9) to (5.14) | correct | By hand, including signs for $s<0$ and the use of periodicity on $[-3a,-2a]$. Pointwise and integrated bounds numerically for the same seven orbits. |
| Numbers, (5.15), (5.16), first integral, bracket | correct | Recomputed with interval arithmetic; closed formulas and $\frac{d}{d\varepsilon}(\gamma^{-2}+\varepsilon/\gamma)$ with sympy. All bounds are increasing in $\varepsilon$, the lower bound 0.849 is decreasing, as claimed. |
| Case $\vartheta=0$ | correct | By hand. The time shift $x'$ is not a solution of (5.8), because (5.8) forces $\xi(0)=0$; the free period is covered by $\Pi_1$. |
| Case $\vartheta=1$ | correct | By hand. True values $\varepsilon\Pi_1=0.993$ to $1.000$ (claimed: $\ge0.33$); $\Pi_1$ agrees with a difference quotient of $P$. |
| Prop. 5.3, $\mathcal G$ is $C^1$ | correct | By hand: the shift is $C^1$ from $C^1\times\mathbb R$ to $C$. Derivative formula confirmed by finite differences. |
| Prop. 5.3, index and injectivity | correct | By hand; reduction to (5.8) also numerically (error $6\cdot10^{-10}$). The second Floquet multiplier is numerically 0 for $a\ge3$. See Problem 2 for the inverse. |
| Prop. 5.3 (a), (b), (c) | correct | By hand, including the derivation of (5.8) with $\vartheta=1$. |
| Prop. 5.4, compactness | correct | By hand. The limit satisfies the hypotheses of 5.1(a), and $P=p$ follows because $P\in[\mathcal M,\mathcal M+\delta_1]$. |
| Prop. 5.4, continuation | correct | By hand: local uniqueness, sections, supremum. |
| Lemma 5.5 | correct | By hand, all five intervals. Numerically the minimum is $1.067$, $1.366$, $1.599$, $1.787$, $1.944$, $2.078$, $2.197$ for $a=3,\dots,9$, that is, close to $\log a$. |

### Section 6

| Step | Verdict | What I checked |
|---|---|---|
| Prop. 6.1, Step 1 | correct | By hand: inverse function, $P'=L+\alpha L'>4$, the two difference quotients of the shifted profile ($y(\cdot;\omega)\in C^2$ is needed and proved), limits. Numerically $P'$ rises from $5.22$ ($\alpha=1.62$) to $24.4$ ($\alpha=3.2$). |
| Step 2 | correct | By hand: change of time $s=\alpha t$, $\psi_\alpha=X_a$, $0.33\,e^3>6.6$, (iii) from Lemma 5.5. |
| Step 3 (gluing at $a_*$) | correct | By hand. $a_*>3$ is strict, so Prop. 5.3 applies on both sides of $a_*$. |

### Section 7

| Step | Verdict | What I checked |
|---|---|---|
| Theorem 7.1, Step 1 | correct | By hand. Needs only that $P$ is not constant on any interval. No assumption on $\hat\alpha$ is used. |
| Step 2 | correct | By hand: exhaustive and exclusive cases, both one-sided sequences at $\alpha_0$, both inclusions, equality of the exteriors. |
| Step 3 | correct | By hand: $\sigma'=1$ outside a discrete set, equality of the periods, $\hat\alpha-\alpha\in P\mathbb Z$ and both in $(0,P/2)$. |
| Are all other slow orbits excluded? | yes | For every $\hat\alpha>0$, also $\hat\alpha\le\pi/2$, and for every size of the orbit, because $\hat\Gamma$ is bounded and does not pass through 0. |

### Section 8

| Step | Verdict | What I checked |
|---|---|---|
| The function $\mu_k$, (8.1), (8.2) | correct | By hand. |
| Components are the sets $\mathcal C_k$ | correct | Connected as a continuous image, open and closed by Section 3. |
| (b), (c) | correct | By hand, algebra with sympy. |
| (a), Hopf points | correct | By hand: $(\alpha_n)$, $(j_n)$ bounded; a zero limit history is impossible for $\alpha_\infty>\pi/2$. |
| Remark (annulus) | correct | By hand. |

### Sections 0 and 9: earlier work

- Quotations and numbers from [J], [BJ], [JLM], [Le], [LN], #148 and #11278: all found in the sources, word for word where quotation marks are used. The bibliographic data of the four journal papers agree with the publisher's metadata.
- Fairness: good. The text says that the inequality for *the* slow orbit is not new, that the annulus and the nesting idea are in [LN], and that the coordinates and bounds of Section 5.1 are in #11278. The statement that #148 and #11278 identify their orbits only through the uniqueness theorem is true. Three attributions need correction (Problems 1, 3, 4).
- Three arXiv queries of my own (sorted by date) showed no newer proof of these statements.

## (d) Problems

**1. MINOR (attribution). Section 9, line 585, and Section 1.3, line 58.**
"That the branches $k\ge1$ have no folds is stated as a conjecture in [J, Figure 1]"; "So everything reduces to the slow orbits and to the function $P(\alpha)=\alpha L(\alpha)$".
*Reason.* The reduction of the fold question to the period of the slow orbit is in [J, Section 7], which the text never mentions: "If Conjecture 7.1 holds, then such a fold can be ruled out using rescaling equation in Theorem 1.2" (Conjecture 7.1: the period of the SOPS increases with $\alpha$). (8.1) and (8.2) are the quantitative form of that remark. As written, the reader takes the reduction for the authors' own.
*Repair.* Cite [J, Section 7, Conjecture 7.1] in both places.

**2. MINOR (list incomplete). Section 1.2, line 54, and Section 5.3, line 471.**
"The external inputs are standard: Banach's fixed point theorem, the implicit function theorem, ..."; "So the derivative is an isomorphism, and the implicit function theorem gives ..."
*Reason.* The preceding argument shows that the derivative is a bijective bounded operator. That its inverse is bounded, which the implicit function theorem needs, is the bounded inverse theorem. It is not in the list. I found no other named theorem that is used silently.
*Repair.* Add it to the list.

**3. WORDING. Section 9, line 592.**
"[LN] says nothing on the monotonicity of the parameter along a component, that is, on folds".
*Reason.* [LN, Section 2, "Conclusion and discussion", items 1 and 4] does discuss folds: they are the saddle-node bifurcations at nondegenerate critical values of the delay map $r(a)$. What [LN] does not do is decide whether they occur for Wright's equation.
*Repair.* Say that.

**4. WORDING. Section 2, line 66.**
"Lemma 2.3 is contained in the proof of [J, Theorem 1.2]".
*Reason.* This is true for (b) and (c). Part (a) (Jordan curve, injectivity, two zeros per period) is not there; it belongs to the Poincaré-Bendixson theory of Mallet-Paret and Sell, quoted in [LN, (1.5), (1.6) and Section 3].
*Repair.* Split the attribution.

**5. WORDING. Section 0, line 14.**
"The second item contains the uniqueness theorem. So its proof here is a new proof of Jones' conjecture."
*Reason.* The absence of isolas alone does not give uniqueness; a fold of $\mathcal C_0$ would also violate it. Uniqueness is both items for $k=0$. In addition the text should say what was available without [J, Theorem 1.1]: [BJ, Corollary 4.8] (no folds for $k=0$; its proof does not use [J]) and [LN, Theorem 2.5] (a preprint) give uniqueness as soon as one knows that the curves of the Hopf branch leave every bounded set, which is what Lemma 5.5 provides. The claim "new proof" stays true, because the present proof is complete and uses neither.
*Repair.* Two sentences.

**6. WORDING. Section 9, line 594.**
"hence $\mu_k'>4k+1$".
*Reason.* False for $k=0$, where $\mu_0'=1$. (8.2) has it right.
*Repair.* Add "for $k\ge1$".

**7. WORDING. `notes/novelty_check.md`, line 35, to which Section 9 refers.**
"No published or posted statement was found that contains Theorem H".
*Reason.* There is no Theorem H in the text. The conclusion covers only the absence of folds; for the second claim of Section 0 (no isolas and uniqueness without [J, Theorem 1.1]) no conclusion is recorded.
*Repair.* Adapt the note to Theorem 1.

## (e) What I did not check

- Sections 4.2 to 4.4 (Lemmas 4.2 to 4.4, the estimates (i) to (vii)) and the program: task of the second referee. I only reran the unmodified programs and compared the curve with my own orbits in floating point.
- [BR, Theorem 14]: the manuscript lies on a university page outside my permitted network range and the publisher's page refused access (HTTP 403). Existence, title and journal of the paper are confirmed. The stated interval is what [BJ, Theorem 4.7] and Cooke's rescaling give.
- Xie's thesis, the papers of Mallet-Paret and Sell, and the correctness of the proofs in #148, #11278 and [LN].
- The folder `prior/`, the `README.md` and the completeness of the authors' literature search.
- My numerical tests are not proofs; the verdicts rest on the derivations by hand.
