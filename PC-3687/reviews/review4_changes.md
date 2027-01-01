> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked the passages changed
> after review 3, in the version of 20:05 UTC of the text; line and section numbers refer to that version. The report is
> unchanged below the line, except that the container path of the run folder is removed (paths are now relative to the
> run folder) or replaced by "the run folder" (2 places; `../EDITS.md`). The reviewer's own scripts are in `scripts4/`
> (same path edits). Its session record is `../trace/subagents/review4_changes-a6790dd6980c2d3b3/`. See `README.md` in
> this folder.

---

# Review 4: the changed passages of solution.md

Material: `review_pack4/` (read only, nothing changed). No other file of the workspace was opened.
Own scripts and outputs: `reviews/scripts4/` (python-flint/mpmath/numpy, no code of the author used).
[GJ] = arXiv:2502.18033; numbers of equations, remarks and theorems counted from the LaTeX source.

## 1. Verdicts

| Item | Verdict |
|:--|:--|
| 1. (E3)(ii),(iii); Step 3; start of Step 4; bracketed paragraph; Remark 2.1; 2.6; Remark 2.3 | **Correct after one small repair.** All proofs are right. The bracketed paragraph states its contradiction in the wrong place (F6). Remark 2.1 is informal (F8). |
| 2. Remark 2.2, "Singularities", "What is proved", quotations | **Correct after small repairs.** Every quotation from [GJ] is verbatim and in context, and all numbers are right. But a sentence of [GJ] that speaks against the argument is left out (F3), and Section 9 contradicts Remark 2.2 on "natural boundaries" (F5). |
| 3. Section 6 Setting, new (A$_O$), finite order, 6.1, 6.2 | **Correct as written**, also for accumulating poles. Finite order is used only in 6.1(3), after its proof; 6.2 gives exactly the new (A$_O$). But see F1: with accumulating poles (A$_O$) never holds on a neighbourhood of all segments. The name of (A$_O$) in Section 0 is misleading (F7). |
| 4. 6.3(i), (ii) | (i): **correct after a small repair** (F4); the statement on single zero functions is right. (ii): **gap** (F1): its hypothesis cannot be satisfied in the only case it is about, and the normalisation $A_n=1$ is wrong there. |
| 5. 6.3(iv), parts (1), (2) after the proof | **Correct as written.** |
| 6. 6.3(v), cut plane and uniformity | **Correct as written.** Two one-line reasons could be added (F8). |
| 7. Remark 4.1 | **Correct as written.** |
| 8. Section 0, 7, 9 | **Correct after repairs.** Section 7 has no error. Two of the "not decided" statements must be changed: accumulating poles (F1), and (A$_D$) for PIE S-matrices (F2). Small: F5, F7. |

No finding touches Theorems 1, 2, 3, the formula (PF) or Remark 4.1.

## 2. Findings, most serious first

### F1 (gap; items 4, 8). Accumulating poles: the hypothesis (A$_O$) of 6.3(i), (ii) can never be satisfied, and for literal PIE there is no such S-matrix at all

Sentences:
* 6.3(ii): "So this proof needs (A$_O$) only, with (6.7) in the form (C$_O$), for the enumeration of the zeros used there, and enhanced crossing symmetry on $O\times O$ for the same enumeration and the same normalisation of the $A_n$ ($A_n=1$ if no zero diverges in $O$)." and "What the zero functions do outside $D$ is irrelevant for this proof."
* Section 9: "Theorem 3 and 6.3(i), (ii) include this case." "*Not decided:* whether the assumptions can fail for a PIE S-matrix with accumulating poles. We neither prove nor disprove [GJ, Theorem 4]; by 6.3(ii) its proof needs (A$_D$) instead of the two assumptions."

In the setting of Section 6, $M$ is meromorphic, hence single-valued, on $\mathcal S\times\mathcal S$, $\mathcal S=\mathbb C\setminus\{m_\infty^2\}$. As in [GJ] let $4m_\phi^2<m_1^2$, so that all $R_i>0$ on $[m_1^2,\infty)$. Then the following holds.

**(a) No such S-matrix is PIE in the literal sense.** Let $s_0>m_\infty^2$ be real. $M(s_0,\cdot)$ is real, and by crossing its residues at $t=m_1^2,m_2^2$ are $R_1(s_0),R_2(s_0)>0$. So it runs from $+\infty$ to $-\infty$ on $(m_1^2,m_2^2)$: *for every $s_0>m_\infty^2$ there is a zero $(s_0,t_0)$ with $m_1^2<t_0<m_2^2$*. But if $|f_n'|\le C$ on $D$, then continuation towards $m_1^2$ shows that every zero over $[m_1^2,m_2^2]$ is within $C(m_2^2-m_1^2+1)$ of a zero of $N(\cdot,m_1^2)=\mathrm{const}\cdot d\,R_1$ or of $m_\infty^2$ (if the continuation stops there), and all these points are bounded. Contradiction.
If the bound may depend on $n$: let $m_\infty^2$ and all zeros of $N(\cdot,m_1^2)$ lie in $|s|<R_0$. Each point of the segment has a disc $B\subset D$ and an $R\in(R_0,R_0+1)$ with $N\ne0$ on $\{|s|=R\}\times B$. Take a finite chain of such discs from $m_1^2$ to $m_2^2$. Over $B$ no zero crosses the circle, so the zeros outside it are continuations of the finitely many (for the first disc: none) that are outside at the point where the chain enters $B$. Finitely many functions are bounded together; after finitely many steps all zeros over the segment are bounded.
(With [GJ]'s own lemmas: if the zeros over $[m_i^2,m_{i+1}^2]$ are bounded, the winding number of $M(\cdot,t)$ on a large circle is constant, so $\deg R_i=\deg R_{i+1}$; Lemma 5 of [GJ] says $\deg R_{i+1}=\deg R_i+1$.)

**(b) (A$_O$) is false for every positive S-matrix with accumulating poles, PIE or not, if $O\supset\bigcup_i[m_i^2,m_{i+1}^2]$.** Suppose it holds.
1. *$\deg R_i$ is bounded.* Take $\nu$ large with $m_i^2\in K_\nu$ and compare winding numbers in $s$ on $|s-m_\infty^2|=\nu$ in $N=AQ_k(s-m_\infty^2)^{p_k}e^{h_k}$ (6.1(4)) at $t=m_i^2$, where $N=d'(m_i^2)\,d\,R_i$: $w_\nu(d)+\deg R_i=(k-j_i)+p_k$, with $j_i$ the number of zero germs that diverge at $m_i^2$. So $\deg R_i+j_i$ does not depend on $i$.
2. *Every segment contains a point $t^{(i)}$ at which a zero germ takes the value $m_\infty^2$.* Otherwise the finitely many germs in $F_\nu$ stay away from $m_\infty^2$ over the segment. Any other germ $g$ that comes near $m_\infty^2$ stays near it over $K_\nu$ and is holomorphic there; $g(m_i^2)$ is a zero of $N(\cdot,m_i^2)$, hence some $m_j^2$ (a simple zero, as $R_i(m_j^2)>0$). So $g$ is real on the segment, and it passes no $m_l^2$, since $N(m_l^2,t)=d'(m_l^2)\,d(t)\,R_l(t)\ne0$ inside the segment, and by assumption not $m_\infty^2$. So $g<m_\infty^2$. Hence there are no zeros $(s_0,t_0)$ over the open segment with $s_0$ slightly above $m_\infty^2$. But the sign change in (a) works for every $i$ and every $s_0>m_\infty^2$: contradiction.
3. This germ has finite order at $t^{(i)}$, so by the open mapping theorem it takes the value $m_j^2$ for all large $j$ at points $t_j\to t^{(i)}$, $t_j\ne t^{(i)}$. There $0=N(m_j^2,t_j)=d'(m_j^2)\,d(t_j)\,R_j(t_j)$ and $d(t_j)\ne0$, so $R_j(t_j)=0$. As $t^{(1)},t^{(3)},t^{(5)},\dots$ are different (disjoint segments), $\deg R_j\to\infty$, against 1. $\square$

**(c) The Coon amplitude is not in this class.** With polynomial residues it contains the factor $\exp(\log\sigma\log\tau/\log q)$, which is multivalued around $m_\infty^2$. Without it, as in [GJ, (6.14)], the residue at $t=m_i^2$ is a polynomial divided by a power of $s-m_\infty^2$. The conflict is visible in [GJ, (6.36)], $\prod_nK_n(s,m_i^2)=y(m_i^2)(s-m_\infty^2)^i$: a zero-free holomorphic function on $\mathcal S\times O$ has a winding number around $m_\infty^2$ that does not depend on $t$.

**(d) The normalisation $A_n=1$ is wrong for accumulating poles in any case.** For every $i$ all but finitely many zeros of $N(\cdot,m_i^2)$ are the $m_n^2$, so $f_n(m_i^2)\to m_\infty^2$. With $A_n=1$ the $n$-th factor $\frac{m_j^2-f_n(m_i^2)}{m_i^2-f_n(m_j^2)}$ tends to $\frac{m_j^2-m_\infty^2}{m_i^2-m_\infty^2}\ne1$, so enhanced crossing symmetry is impossible at $(m_j^2,m_i^2)$, $i\neq j$. [GJ, (6.15)] use $A_n=t-m_\infty^2$ for the Coon amplitude. So the behaviour of the zeros at $m_\infty^2\notin O$ does enter.

*Consequences.* 6.3(i) says nothing for accumulating poles, and 6.3(ii) has an unsatisfiable hypothesis. If [GJ, Def. 5] is taken literally and $M$ is meromorphic except at $m_\infty^2$ (as [GJ] write), no S-matrix satisfies the hypotheses of [GJ, Theorem 4]. If finite-order branch points are excepted, I do not know whether such PIE S-matrices exist, but by (b) every one of them violates (A$_O$) on $O\subset D$. (This is the failure of (A$_O$), for all zeros together. Whether Assumption 1 or 2 must then fail for a *single* zero function is not shown by (b).)

*Repair.* Theorem 3 can stay (it is true, and not empty, for smaller $O$). Restrict 6.3(i) and the first bullet of Section 0 to poles that do not accumulate. Replace 6.3(ii) and the bullet in Section 9 by (a), (b) with their proofs, and say that [GJ, Theorem 4] has content only if $M$ may be multivalued around $m_\infty^2$, as the Coon amplitude is. If one wants to keep a statement about its proof: take $\mathcal S=\mathbb C\setminus[m_\infty^2,\infty)$ (simply connected, so $p_k=0$ in 6.1(4)), require in (A$_O$) that no zero over $O$ meets the cut, and use $A_n=t-m_\infty^2$, which is zero-free on $O$. The Coon amplitude satisfies this with $\Sigma=\emptyset$.

### F2 (moderate; items 8, 4). "Not decided: whether (A$_D$) can fail for a PIE S-matrix" depends on the reading of PIE; for the weaker form that the text itself uses as a paraphrase, $M_{\rm I}$ is an example

Sentences: Section 9 "*Not decided:* whether (A$_D$) can fail for a PIE S-matrix, i.e. whether over a compact subset of $D$ infinitely many zero germs can be singular."; 6.3(i) "We do not know whether this follows from the PIE condition (Section 9)."; Section 0 "whether every PIE S-matrix does, we do not know"; Section 9 "The failure happens at $t=-\frac12$, outside $D$".

Reason. Theorem 2(b) first gives the precise form (PIE), $|f_n'|\le Cr^{-\kappa}$ with $\kappa<1$, and then a weaker paraphrase, "So $|f_n'|$ is bounded on $D_{\rm II}$, uniformly in $n$, away from the finite-order branch points of $f_n$"; the end of Section 4 says what this means: "$|f_n'|\le C_\eta$, with $C_\eta$ independent of $n$, at all points of $D$ whose distance from the finite-order branch points of $f_n$ in $D'$ is at least $\eta$". If this weaker form is taken as the definition, then $M_{\rm I}$ is PIE also on $\tilde D=D_{\rm I}\,\cup$ (a thin neighbourhood of $[-\frac12,1]$), which contains $-\frac12$. The branch points $t_k^*$ of $f_0$ accumulate at $-\frac12$, so points at distance $\ge\eta$ from them have $|t+\frac12|\ge c\,\eta$. There all zero functions have a bounded derivative ($f_0'\approx(t+\frac12)^{-2}$; the large zeros have $f'\approx-1$; compactness for the rest). But Assumption 1, (A$_{\tilde D}$) and (C$_{\tilde D}$) fail at $-\frac12\in\tilde D$. So in this reading (A$_D$) can fail, and the failure is inside $D$.
The question is open only for the literal definition (then $-\frac12\notin D$, since $f_0'$ is unbounded) and for (PIE) with $\kappa<1$ (for small real $\tau=t+\frac12>0$ one has $r=\tau$ and $f_0'\approx\tau^{-2}$, so $\kappa\ge2$ would be needed on $\tilde D$).
The weak reading is probably not intended: in the examples of [GJ, Sec. 7] branch points also accumulate at the point $c$ where $f_1$ diverges (Section 8, confirmed), so it would hide the very divergence that makes them non-PIE.

Repair. In Section 1 ("PIE") fix the formal meaning of "away from finite-order branch points": (PIE) with $\kappa<1$. In 6.3(i) and Section 9: "for the literal definition and for (PIE), $\kappa<1$, we do not know; if only $C_\eta$-bounds are required, $M_{\rm I}$ on $\tilde D$ is an example where (A$_D$) fails".
Also say that the statement on single zero functions is open for (PIE), $\kappa<1$: the proof in 6.3(i) uses the literal bound. $\int r^{-\kappa}|dt|$ along a path need not be finite if branch points lie much closer to the path than its end point.

### F3 (moderate; item 2). Remark 2.2 omits the sentence of [GJ] that supports the narrow reading

Sentences: "*The examples of [GJ] need it.*" and "[GJ] speak of a natural boundary, because on the real axis there is no such zero behind $c$ ("stuck" at $\infty$, for $t\in[\frac12,1]$ in the second example)."

Reason. [GJ, Sec. 7.1] write: "As a result, the zero function is divergent for any real value of $t\geq m_1^2$. This produces an exotic type of non-isolated singularity of the zero function." In *their* description the points of divergence fill an interval. So for [GJ] the examples violate Assumption 1 also in the narrow reading ("points where $f_n$ diverges do not accumulate"). That the examples "need" the usual sense follows only from the author's numerics (which I confirm), against the description of [GJ].

Repair. Quote the sentence and say: "Numerically this is not what the analytic continuation of $f_1$ does: it is finite behind $c$. With this correction the examples violate Assumption 1 only in the usual sense."

### F4 (minor; item 4). 6.3(i), distribution of the zeros of $A$

Sentence: "by (3) of 6.1 the order of the zero of $A$ at $t_i$ is the sum of the orders $\alpha_{n,i}\in\mathbb Q$ of the poles of the $f_n$ at $t_i$, so that $A_n=\prod_i(t-t_i)^{\alpha_{n,i}}$ as in [GJ]."

The sum formula is right (the divergent germs dominate the product $\prod_n(s-f_n)$). But:
(1) a single $\alpha_{n,i}$ depends on the path from $t_0$ to $t_i$. Example: $N=st^2+ts^2+s+t+1$, $t_0=-1$, $t_i=0$, branch point $0.22527$. The germ with $f(-1)=2$ has the pole at $0$ on the direct path, but not after a loop around $0.22527$; for the germ with $f(-1)=0$ it is the other way round.
(2) For infinitely many $t_i$ the products over $i$ and over $n$ need zero-free convergence factors.

Repair: "for fixed paths (or cuts) from $t_0$ to the $t_i$, and up to zero-free factors, which can be moved into $\tilde B_n$ as in (4) of 6.1".
(For literal PIE and no accumulating poles $A\equiv1$, so nothing depends on this.)

### F5 (minor; items 2, 8). Section 9 contradicts Remark 2.2

Sentence: "they construct non-PIE S-matrices with natural boundaries (their Sec. 6.1 and 7)". By Remark 2.2 the continuation of $f_1$ is analytic on the segment behind $c$; then this segment is not a natural boundary.
Repair: "with what they call natural boundaries (Sec. 7, announced in 6.1; see Remark 2.2)".

### F6 (minor, logic; item 1). Bracketed paragraph after the conclusion of (c)

Sentence: "It would be real there, because it is real near $\hat t_k$, and it would pass from $I_k$ to $I_{k+1}$ without meeting $\sigma_{k+1}$, against (2.16)." But (2.16) *says* that $\sigma_{k+1}$ is not met; what is violated is the intermediate value theorem.
Repair: "... and on its way from $I_k$ to $I_{k+1}$ it would have to meet $\sigma_{k+1}$, against (2.16)." The argument is then complete and indeed does not need (E3).

### F7 (minor, wording; items 3, 8). Name of (A$_O$) in Section 0

"*Assumption 1 over $O$, for all zeros together*" and "Assumption 2 need not be assumed separately" suggest that Assumption 1 implies Assumption 2. $M_{\rm II}$ near $-\frac12$ has only one singular point for all zeros together, but (A$_O$) fails, because infinitely many germs are singular there. The finiteness of the number of germs contains Assumption 2. Section 9 says it correctly ("(A$_D$), which contains Assumption 2").
Repair: "*finiteness assumption over $O$ (contains Assumptions 1 and 2)*".

### F8 (trivial)

* Section 1 and Remark 2.2, "a singularity of $f_n$ is a point where $f_n$ diverges": in Remark 17 of [GJ] essential singularities are singularities too.
* Remark 2.1: (2.5) is for $\mathrm{Re}\,s\to+\infty$; for the zero near $-\frac1\tau$, $\tau>0$, one needs (2.3) and (R1). Besides the poles of $G$ there is a smooth error $O(1/s^2)$. "it recombines twice", "the two branch points": proved is *at least* two; exactly two is numerical.
* 6.3(v), uniformity: say why $f_1,\dots,f_{k_1}$ stay bounded for $\tau\downarrow0$ ($f_0$ is the only zero $\le0$ by Step 2 of 2.5, and $f_k<f_{k_1+1}$), and why the index $k$ is the same for all $\tau$ (continuity).
* Sources, "quotes from Sec. 2.3, 3.2, 3.4, 6.1": also 6.2 and 7.2.

## 3. What was tested numerically

| Item | Test (script) | Result |
|:--|:--|:--|
| all | own $N_{\rm I},N_{\rm II}$ (Arb) against the definitions in mpmath (`t0_basic`) | agree at 12 random points up to quadrature error ($\le4.6\cdot10^{-9}$) |
| 1 | Step 3 (`t1_steps34`) | $\hat t_k$ increasing for $3\le k\le60$; all conclusions of Step 3 hold for $13\le k\le60$ (not for $k\le12$; only large $k$ is claimed) |
| 1 | pairs of branch points, 150 digits (`t1_pairs`) | two real points between $\hat t_{k-1}$ and $\hat t_k$ with $s_1^*<\sigma_k<s_2^*$ for 14 values of $k$ from 10 to 120; values for $k\le16$ agree with the table of the text; distance $\cdot k2^k=4.60$ ($k=8$), $6.27$ (16), $6.71$ (30), $6.853$ (120), consistent with $12/\sqrt\pi=6.77$ |
| 1 | (E3), bound 24; 6.3(v), bound 1 (`t1_E3`) | $\max\lvert G\rvert=1.09$ (708 points); $0.28$ (977 points) |
| 1 | Remark 2.3 on 15 circles, $0.02\le r\le0.10133$ (`t1_circles`) | two turns for the 9 circles with $f_+(t_1)$ non-real, one turn for the 5 with $f_+(t_1)$ real, as claimed; $r=0.04494$ stopped at double precision (window $3\cdot10^{-7}$); a run at $r=0.0099$ was not finished |
| 2 | quotations and numbering of [GJ] (`quotes`, `gj_numbers`) | all correct |
| 2 | both examples of [GJ, Sec. 7] around $c$ (`t2_gj`, `t2_gjbp`) | $f_1$ finite, real and analytic behind $c$; branch points accumulate at $c$; limits $0.2821$ and $1.3024$ confirmed |
| 3 | 6.1(4) with accumulating poles and $A\not\equiv1$: $\frac{N}{AQ_k}$ for [GJ, (7.4)] near the pole of $f_1$ at $t=0.36198$ (`t4_acc3`) | same winding number $-k$ on both boundary circles for $k=6,9,14$ and four $t$: zero-free on the annulus, $p_k=-k$ |
| 4, F1 | three S-matrices with accumulating poles: residues of degree $0$ ([GJ, (7.4)]), $1$, and $i-1$ at $m_i^2$ (`t4_acc`, `t4_acc2`, `t4_acc4`) | for $s_0-m_\infty^2$ from $10^{-6}$ to $10^{12}$ and $i=1,2,3$ always a zero $t_0\in(m_i^2,m_{i+1}^2)$; for $s_0\to\infty$ $t_0$ tends to a point of the closed segment (divergence). In the third example $t^{(1)},t^{(2)},t^{(3)}=0.43165,0.74593,0.87493$ and branch points accumulate there: $\lvert t^*-t^{(1)}\rvert=4.1\cdot10^{-3},2.0\cdot10^{-3},\dots,1.5\cdot10^{-5}$ |
| 4, F1 | Coon amplitude, $q=\frac12$ (`t4_coon`) | without the prefactor the winding number of the residue around $m_\infty^2$ is $-i$ ($i=0,\dots,3$), with it the residue is a polynomial of degree $i$; the prefactor is multivalued; $\prod_{n<K}\tilde B_n(s,t)/\tilde B_n(t,s)=2^{-K}$ for $A_n=1$ and $1$ for $A_n=t-m_\infty^2$ |
| 4 | F4, path dependence (`t4_pathdep`) | confirmed |
| 5 | all zeros of $N_{\rm II}$ in a box for 8 values of $\tau$, $10^{-15}\le\lvert\tau\rvert\le10^{-3}$ (`t5_iv`) | exactly the lattice zeros and $-\zeta(\log\tau+2\pi ij)^2$; counts equal to the argument principle (59 to 80 zeros) |
| 5 | Hadamard product (`t5_hadamard`) | deviation $0.050\to0.026$ when the truncation is doubled, the same for $\tau=10^{-3},10^{-5},10^{-8}$: uniform. (The run at $\tau=10^{-2}$ counted $f_0$ twice and is not used.) |
| 6 | continuation along arcs, $0.05\le r\le6.1$ (`t6_pf`) | index $k$ preserved; (PF) holds to $10^{-48}$ |
| 6 | labels across the arcs behind two points of $Z$ (`t6_Z`, `t6_jump`) | two labels are exchanged exactly behind $z$, none before $z$ |
| 7 | Remark 4.1 for $k=10^2,\dots,10^6$ (`t7_r41`, `t7_big`) | sign change present for even $k$, absent for odd $k$; double zero real, $t^*\in(k-1,k)$; $f'\sqrt{t^*-t}\to\pm0.284$ ($k=10^2$), $\pm0.245$ ($10^3$) |
| 8 | both resultants, $R_{1,2}^{\rm I}$ (`t8_res`) | confirmed |
| 8, F2 | $M_{\rm I}$ near $-\frac12$ at distance $\ge\eta$ from the $t_k^*$ (`t8_Dtilde2`) | $\lvert f_0'\rvert\approx\lvert\tau\rvert^{-2}\le2406$ ($\eta=0.02$), $\le387$ ($\eta=0.05$); all other zeros $\le32$ |

## 4. What I did not check

* The proofs of Lemmas 1 to 4, Theorem 1(b), Steps 1 and 2 of Section 2.5, Section 3, Steps 1 to 4 of Section 4 (including the constants in (4.1) to (4.3)) and Section 5. I used their statements and checked only that they are proved in the form needed.
* That there are exactly two branch points per $k$ (numerical only).
* In F1: whether a PIE S-matrix in the sense of the problem statement (not literal) with accumulating poles exists. By (b) it would violate (A$_D$). In the proposed variant with a cut I only checked that the steps of 6.1 and 6.2 go through.
* In F2: the bounds on $\tilde D$ are derived by the short argument given there and tested at 16 points, not written out in full.
* The author's code, data and figure; the numbers of Section 8 that are not listed above; the DLMF references and the Physics Commons issues (no network); the equation numbers in the PDF of [GJ].
