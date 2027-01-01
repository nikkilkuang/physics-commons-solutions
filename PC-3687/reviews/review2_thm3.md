> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked Theorem 3
> (factorization): Sections 0, 1, 6, 7, 9 and the numbers of Section 8, in the present design (17:15 UTC) of the text;
> line and section numbers refer to that version. The report is unchanged below the line, except that the container path
> of the run folder is removed (paths are now relative to the run folder) or replaced by "the run folder" (3 places;
> `../EDITS.md`). The reviewer's copy of the review pack in which it re-ran the pipeline (`scripts2_thm3/pack/`, with
> the LaTeX source of [GJ]) and its copy of the stored data of that version (`scripts2_thm3/pack_orig_data/`) are not
> included. The reviewer's own scripts are in `scripts2_thm3/` (same path edits). Its session record is
> `../trace/subagents/review2_thm3-a6b0ce5d3a649522c/`. See `README.md` in this folder.

---

# Referee report: Theorem 3, Sections 0, 1, 6, 7, 9, and the numbers of Section 8

Text under review: `review_pack2/solution.md` (501 lines; "l. 37" means line 37 of that file).
Theorems 1 and 2 and the formulas of Sections 2-5 are taken as given (other referees check them).
[GJ] = arXiv:2502.18033, read in the LaTeX source `gj/S-Matrix_AG.tex`.
My scripts and their outputs are in `reviews/scripts2_thm3/checks/`; the copy of the pack in which I ran the pipeline is `reviews/scripts2_thm3/pack/`.

---

## 1. Verdicts

**Theorem 3: proved as written**, if $(A_O)$ and $(C_O)$ are read in the formal version at the start of Section 6 (l. 375-377). I re-derived every step of 6.1 and 6.2 and found no gap. 6.2 is terse; two sentences are missing (Section 3 below). In the short wording of Section 0 the condition $(A_O)$ is ambiguous, and in one reading the theorem is false (Finding 3).

**What the text says Theorem 3 means for (6.7) of [GJ] is an overclaim** (Finding 1). $(C_O)$ is strictly stronger than (6.7). The sentence "the factorization is not a global statement for PIE S-matrices" (l. 37) does not follow, and for $M_{\rm I}$ it is false if (6.7) is read as printed: I give the global product below. Theorems 1-3 are not affected.

**Both assumptions as asked in `task.md`: decided, given Theorems 1 and 2.** Both universal statements are refuted.
* Assumption 1 is refuted by $M_{\rm I}$, for every reading of PIE, with the standard meaning of "isolated singularity". [GJ] use the word "singularity" in a narrower sense, and the text does not say so (Finding 2).
* Assumption 2 is refuted by $M_{\rm II}$, for PIE as defined in the problem statement (finite-order branch points excepted). The text says openly that PIE in the literal sense together with an isolated infinite-order point remains undecided.

**Numbers: all confirmed.** `run_all.sh` regenerates every stored text file, array and the figure byte for byte. All numbers of Section 8 agree with the data, up to the cosmetic points of Section 5. From reading Sections 2-5 (which I did not referee) no numerical result enters a proof, except the two resultants, as the text states.

---

## 2. Findings, by severity

### Finding 1 (serious for the headline, harmless for the theorems): $(C_O)$ is not (6.7), and for $M_{\rm I}$ the printed (6.7) holds globally

*Place:* last italic sentence of l. 37; title of Theorem 3 (l. 30); title and last sentence of 6.3(iii) (l. 414); Remark l. 418; last bullet on the canonical form in Section 9 (l. 491).

The text proves correctly that $(C_O)$ fails for $M_{\rm I}$ and $M_{\rm II}$ if $-\frac12\in O$. But $(C_O)$ is stronger than (6.7) in three respects. Only the third is mentioned (l. 418, 491), as something "we do not claim"; the headline claims it.

**(a) One common $A(t)$ instead of one $A_n(t)$ per factor.** (6.7) has a separate $A_n$ for every $n$, and in [GJ]'s own Coon example $A_n\ne1$ for all $n$. Example:
$$M_a=\Big[\frac1{s-a}+\frac1{t-a}\Big]\frac{\sinh\pi\sqrt x}{\pi\sqrt x},\qquad x=(s-a)(t-a).$$
This is a positive S-matrix with one pole and residue 1. Its zeros are $f_0=2a-t$ and $f_j=a-j^2/(t-a)$. (6.7) holds on $\mathbb C\times\mathbb C$ with $A_j=t-a$, $\tilde B_j=1/j^2$, since $(t-a)(s-f_j)/j^2=1+x/j^2$. But infinitely many $f_j$ have a pole at $t=a$, so $(A_O)$ and $(C_O)$ fail for every $O\ni a$.

**(b) Single-valued partial products for all $k\ge k(K)$ instead of a subsequence.** Grouping conjugate branches, as [GJ] do in their Prop. 9, needs only a subsequence of $k$. Example: $M_b=V(s,t)\,(\frac12+\sin\pi s\sin\pi t)$, a positive S-matrix with residues $\frac{(t)_n}{2(n-1)!}$. At $t_1=-\frac16$ infinitely many pairs $s=\frac12+2m\pm\theta(t)$ collide, each with order 2. The products over complete pairs are single-valued and converge, and every branch satisfies Assumptions 1 and 2 near $t_1$. But $(A_O)$ and $(C_O)$ fail for every $O\ni t_1$.

**(c) Branches with cuts.** [GJ, Sec. 2.3] fix the $f_n$ as values on one sheet, with cuts. With this convention **(6.7) as printed holds for $M_{\rm I}$ on all of $\mathbb C\times\mathbb C$**:
$$N_{\rm I}(s,t)=\underbrace{(t+\tfrac12)}_{A_0}\,(s-f_0(t))\,\Phi(s,t)\,\prod_{k\ge1}(s-f_k(t))\cdot\Big(-\frac1k\Big)e^{(s+t)/k},\qquad \Phi=e^{a(t)+b(t)s}\ \text{entire, zero-free},$$
$A_k=1$ for $k\ge1$, locally uniformly, including $t=-\frac12$, where $(t+\frac12)(s-f_0)\to1$. Near $-\frac12$ the only cuts are the short real intervals $J_k$ between the two points $t_k^*$ with the same $k$; there $f_0$ and $f_k$ are complex conjugate. Elsewhere there are finitely many further cuts over every compact set. The factors $\tilde B_n$ have no cuts, so this is more than the "weaker statement ... with factors $\tilde B_n$ with cuts" of l. 418.

*Proof.*
1. Let $t$ be in a compact subset of $\mathbb C\setminus\{-\frac12\}$. For $|s|$ large and $|\mathrm{Im}(s+t)|\ge1$ or $\mathrm{Re}\,s\le0$, the estimate of l. 440 (it is stated for real $t$; for complex $t$ the condition is on $\mathrm{Im}(s+t)$) and (R1) give $N_A\ne0$ and $G=N_B/N_A=-\frac1s+O(|s|^{-2})$, so $F=(s+\frac12)(t+\frac12)+1+G\ne0$. In the remaining strip (2.10) applies; its proof works for $|\mathrm{Im}\,s|\le\mathrm{const}$. So all large zeros are $f_k=k-t+O(\frac1k)$, and the factors are $1+O(k^{-2})$. (That the index is exactly $k$, with one extra zero $f_0$, follows by counting the zeros at $t=m\in\mathbb N$: they are $\mathbb N$ and the $m+1$ zeros of $R_m^{\rm I}$.) The product is symmetric in the zeros, so it is single-valued and holomorphic, with the same zeros as $N_{\rm I}$. Both sides have order 1 in $s$. By Hadamard the quotient is $\Phi=e^{a(t)+b(t)s}$, with $e^a$ and $b$ holomorphic in $t\neq-\frac12$.
2. Let $\tau=t+\frac12\to0$ and $s_c=-\frac1\tau-\frac12$. By (2.4) the equation for zeros with large $\mathrm{Re}\,s$ and $|\mathrm{Im}\,s|\le2$ is $\sin\pi w=O(\frac1{|s|})$ for $|s-s_c|\ge5$, and $\sin(\pi w)\,(s-s_c+1+O(\tau))=O(\tau)$ for $|s-s_c|\le5$. So $f_k=k-t+\delta_k$ with $\delta_k=O(\frac1k)$, except for at most ten $k\approx\frac1{|\tau|}$, where $\delta_k=O(k^{-1/2})$. Away from the positive axis $F=\tau(s-s_c)+G$ with $G$ as in step 1 has only the large zero $s_c-1+O(\tau)$. In both cases $f_0=-\frac1\tau-\frac32+o(1)$, so $(t+\frac12)f_0\to-1$.
3. Hence $\sum_k|\delta_k|/k$ converges uniformly in $\tau$. The product converges uniformly near $\tau=0$, and its limit is $\ne0$ wherever $N_{\rm I}(s,-\frac12)\ne0$. So $\Phi(s,\cdot)$ is bounded and bounded away from 0 near $-\frac12$ for $s$ in a small disc. By Riemann's theorem $\Phi$, hence $e^a$ and $b$, extend to $t=-\frac12$. $\square$

*Numerical test* (`mi_cut_form.txt`, `mi_cut_form2.txt`), on the circles $|t+\frac12|=0.0995$ (which crosses $J_7$), $0.9$, $2.3$, $4.4$:
* the Laurent coefficients $m=-6,\dots,-1$ of $\Phi(s,\cdot)$ are at most about $10^{-11}$ and the winding number is 0;
* the value at the centre does not depend on the radius ($2.308$ and $9.224$ for the two values of $s$);
* $\Phi(s)\Phi(s+2)/\Phi(s+1)^2=1$ to $10^{-9}$;
* the partial products converge like $1/K$, also with one-sided values on the cut and at $|\tau|=0.001$.

Step 1 was also tested at four complex values of $t$ (`mi_region_check.txt`): $|s|^2\,|G+\frac1s|$ stays below 8 for $|s|=40,160,640$ in the stated region, and $f_k-(k-t)$ is in fact exponentially small there, much smaller than the $O(\frac1k)$ used in the proof.

**What is true instead.**
* For $M_{\rm I}$ and $M_{\rm II}$ no finite product $A(t)\prod_i(s-g_i(t))$ over zero germs that include $f_0$ is single-valued and holomorphic near $-\frac12$, for any holomorphic $A\not\equiv0$. Otherwise $f_0$ would be algebraic over the meromorphic functions near $-\frac12$ and would have finitely many branches, against Theorem 1(d), resp. 2(c). This one line also covers separate $A_n$ and subsequences of $k$, so it strengthens 6.3(iii).
* For $M_{\rm II}$, (6.7) with [GJ]'s $A_n=\prod_i(t-t_i)^{\alpha_i}$ cannot converge uniformly near $t=-\frac12$. Take $s_1$ with $N_{\rm II}(s_1,-\frac12)\ne0$. For $\tau\downarrow0$ the product of the first $K$ factors at $s_1$ is $c_K\,\tau^{a_K}(\log^2\tau)^{q_K}(1+o(1))$, $c_K\neq0$, with $q_K\ge1$ as soon as $f_0$ is included; it tends to $0$ or $\infty$, while $N_{\rm II}(s_1,t)$ tends to a finite value $\ne0$. (Every diverging zero is $-\zeta(\log\tau+2\pi ij)^2\sim-\frac14\log^2\tau$; the zeros with $\mathrm{Re}\,\zeta\le1$ stay in fixed discs by Lemma 3(iii).)
* On a small disc around $-\frac12$ with a slit, (6.7) holds even for $M_{\rm II}$, by the text's own proof: all zero germs are holomorphic there ((5.4) and Lemma 3(iii)), and the $\tilde B_n$ of 6.1(4) are zero-free and holomorphic on $\mathcal S\times\mathbb C$.

So for the literal-PIE example the failure of Assumption 1 does not destroy (6.7). For $M_{\rm II}$ the real obstruction is 6.3(iv), not the failure of $(C_O)$.

*Repair.* Replace the last italic sentence of l. 37 by something like: "For $M_{\rm II}$ this cannot be extended to $t=-\frac12$: no choice $A_n=\prod(t-t_i)^{\alpha_i}$ makes (6.7) converge uniformly there. For $M_{\rm I}$ the form $(C_O)$ with single-valued partial products fails near $-\frac12$, but (6.7) with $f_0$ defined with cuts holds on $\mathbb C\times\mathbb C$, with $A_0=t+\frac12$; so Assumption 1 is not necessary for (6.7) as printed." Change the title of 6.3(iii), the Remark l. 418 and l. 491 accordingly. State in Theorem 3 that $(C_O)$ implies (6.7) over $O$ but not conversely.

### Finding 2 (moderate): the text's notion of "singularity" is not the one of [GJ]

*Place:* l. 45 ("These are the usual notions, and the ones of [GJ, Sec. 2.3, 6.1]"); headline of Theorem 1; Remark 2.2 (l. 180); l. 432; Section 9.

The first half of the quoted sentence is right, the second is not supported by the source. [GJ] do not call a branch point with a finite value a singularity:
* after Remark 16: "Lets assume that $f_n(t)$ doesn't have a singularity at this branch point $t_0$ but rather takes the value $f_0$";
* Sec. 6.1: for IE S-matrices "the zero functions $f'_n(t)$ do not have any singularity", although Def. 5 allows branch points;
* after Remark 17: "$f_n(t)$ only has singularities of the type $(t-t_i)^{-\alpha_i}$ where $\alpha_i$ are positive rational numbers".

In this language $f_0$ of $M_{\rm I}$ has near $-\frac12$ exactly one singularity, of type $(t+\frac12)^{-1}$, and the $t_k^*$ are only branch points. On a circle about $-\frac12$ that avoids the intervals $J_k$, one turn returns $f_0$ to itself. A reader who follows [GJ]'s wording can therefore say that $M_{\rm I}$ does not violate Assumption 1, and by Finding 1(c) the conclusion for which [GJ] need the assumption holds for $M_{\rm I}$.

I think the reading of the text is the right one. "Isolated" means holomorphic, or finitely branched, in a punctured neighbourhood, and [GJ] need this in the proof of Remark 17 ("a single valued chart $(t-t_0)^m=t'$ in the vicinity of $t_0$"). But the text must argue this, not assert agreement.

*Repair.* One paragraph in Section 1 with the three quotes and the argument above. One bullet in Section 9: "If only points where $f_n$ diverges are called singular, and accumulating branch points are ignored, $M_{\rm I}$ does not refute Assumption 1." In Remark 2.2 and l. 432 say that the infinitely many sheets come from the points $t_k^*$, not from turns around $-\frac12$. Theorem 2 is not affected.

### Finding 3 (moderate, wording): "zero functions" in the short $(A_O)$ and in $(A1_D)$

*Place:* l. 32, l. 37, l. 43, l. 410.

By l. 43 zero functions are germs "and their analytic continuations". With this meaning Theorem 3 as worded in Section 0 is false. For $M_b$ of Finding 1(b) over a small disc $O\ni-\frac16$, all colliding zeros are branches of *one* analytic function, $\frac1\pi\arcsin\big(-\frac1{2\sin\pi t}\big)$. It is singular at one point of $O$, with order 2, so the short $(A_O)$ holds, but $(C_O)$ fails. The formal version (l. 375) counts germs and is correct; $(A1_D)$ has no formal version.

*Repair.* Write "only finitely many zero germs (branches)" in l. 32 and in $(A1_D)$, and refer to l. 375. In l. 37 write "Yes, ... if the assumptions are imposed, in the uniform form $(A_O)$, only on $D$". The single-function Assumptions 1 and 2 of [GJ] on $D$ are not shown to suffice; the text itself says that for literal PIE they hold automatically.

### Finding 4 (moderate): limitations missing in Section 9

*Place:* l. 37, l. 484-491.

1. *Accumulating poles.* The only theorem of [GJ] for which the answer about (6.7) matters is Theorem 4, and it is about accumulating poles. The simplification "only Assumption 1 has to be imposed on $D$" (l. 37) is stated for S-matrices without accumulating poles, so it does not apply there. The condition needed for Theorem 4, $(A1_D)$ plus finite order for zeros that tend to $m_\infty^2$, appears only in a parenthesis of l. 410. Also, neither $M_{\rm I}$ nor $M_{\rm II}$ has accumulating poles (l. 424), so the text has no example in the class to which Theorem 4 applies. Both facts belong in Section 0 or 9.
2. *Can $(A1_D)$ fail for a PIE S-matrix?* Not decided, and not said.
3. *Assumption 1 in the narrow sense of the word* (Finding 2).
4. *No literal-PIE S-matrix violating the printed (6.7) is given*; $M_{\rm I}$ satisfies it (Finding 1).

### Finding 5 (minor to moderate): 6.3(ii) needs $(C_O)$ for the natural enumeration

*Place:* l. 412; also l. 377, 389.

The proof of [GJ, Theorem 4] uses the pairing $f_n(m_i^2)=m_{n-i+1}^2$ ((6.35): the $n$-th zero against the $n$-th pole). If $\sum_n|m_n^2-m_\infty^2|=\infty$, the value of that product depends on the order of the factors. The construction in 6.1(3) produces a special enumeration, adapted to $K_\nu$ and $\mathcal S_\nu$, and Theorem 3 does not say for which enumerations $(C_O)$ holds.

*Repair (short, proof unchanged).* $(C_O)$ holds for every enumeration. In l. 389 let $f_1,f_2,\dots$ be arbitrary and put $n_\nu=\min\{k:F_\nu\subset\{f_1,\dots,f_k\}\}$; everything after that is the same. Add "for some, equivalently for every, enumeration" to Theorem 3. In l. 412 say that enhanced crossing symmetry refers to this enumeration and to $A\equiv1$.

### Finding 6 (minor): references to [GJ]

* l. 493: natural boundaries are in "Sec. 6.1 and 8". The paper has seven sections; the examples are in Sec. 7.
* l. 373: constant zeros are in Sec. 2.2 (Remark 7), not 2.3.
* l. 497: the quotes are from Sec. 2.3, 3.2 and 6.1.
* l. 418: "(6.7) as printed in [GJ] does not say how the branches $f_n$ are to be combined" is not quite fair. Sec. 2.3 fixes sheets, cuts and the exchange of labels across a cut; Prop. 8 and 9 combine branches into single-valued products.

All other quotations are verbatim, and all other numbers are right: (6.4), (6.7), (6.34)-(6.40), Def. 3-6, Theorem 4, Remark 16, Fig. 4, Sec. 3.1 and 3.2. I counted them from the LaTeX source, not from the PDF.

### Cosmetic points

1. l. 33: $A(t)\lim\prod$ should be $\lim A(t)\prod$; the first is undefined at the zeros of $A$.
2. l. 15: $\beta$ and $f$ are not "elementary"; they are digamma and Tricomi functions.
3. l. 37: `task.md` contains no "question about (6.7)"; call it a complement.
4. l. 1: "fail outside $D$" should be "can fail outside $D$".
5. l. 47: "zeros run to infinity" is for $\mathcal S=\mathbb C$; otherwise add "or to $m_\infty^2$". That a zero function has a limit at all along the path is shown only at (4.9); one sentence is missing here.
6. l. 428, 335: "numerically" can be improved. Between $t=1$ and $t=2$ the number of real zeros in $(-\infty,1)$ drops from 3 to 1: $R_1^{\rm II}$ has two real zeros, $R_2^{\rm II}=\frac5{16}(2t+1)^3-\frac1{40}$ has one, no zero crosses $s=1$ because $R_1^{\rm II}>0$, and none comes from $-\infty$ (Section 4, Step 2). So a real collision in $(1,2)$ can be proved by hand. With Arb it is at $t^*=1.559505905$ with $N_s=0$, $N_{ss}\ne0$, $N_t\ne0$, so $f'$ diverges there.
7. Section 8: see the remarks in Section 5 below.

---

## 3. Section 6, step by step

All verdicts in this section are by derivation.

| Step | Verdict |
|---|---|
| Setting (l. 373) | Correct. $d$ exists by Weierstrass; $N$ is holomorphic at the points $(m_n^2,m_k^2)$ by Hartogs. Simple poles are used and are implicit in [GJ, (6.4)]. Wrong section number (Finding 6). |
| Formal $(A_O)$ (l. 375) | Correct and sufficient. It implies that over $O\setminus\Sigma$ all zeros are given by holomorphic germs. |
| Formal $(C_O)$ (l. 377) | Correct. A base point where all germs are holomorphic exists, because the critical values are countable. The enumeration is not specified (Finding 5). |
| Finite $\mathcal G$ (l. 381) | Correct: $N/(AQ)=(s-m_\infty^2)^pe^h$. Only the empty case (zero-free $N$) does not fit the wording. |
| 6.1 (1) exceptional germs (l. 383) | Correct. $E_\nu$ is finite; $\mathcal G\setminus E_\nu$ is fixed pointwise by the monodromy of $W_\nu\setminus\Sigma$; $E_\nu\subset E_{\nu+1}$. The loops do not depend on $g$, by homotopy in the punctured disc. |
| 6.1 (2) escape (l. 385) | Correct (Hurwitz count in $\Delta$, continuity on the closed disc inside $W_\nu$). |
| 6.1 (3) numbering, $Q_k$, $A$ (l. 387-390) | Correct. $P(\sigma)$ is independent of $\nu$ because the germs in $E_{\nu'}\setminus E_\nu$ are holomorphic at $\sigma$ and contribute a polynomial $\ne0$ there. |
| 6.1 (4) zero-free factors (l. 392-397) | Correct. The neighbourhood $U$ exists by (2) for slightly larger compact sets. Neither $N$ nor $AQ_k$ vanishes identically on $\{t=\sigma\}$, so the quotient is a unit there too. Winding number, Laurent expansion, Runge approximation, telescoping and convergence are correct, also for accumulating poles. |
| 6.2 first and second bullet (l. 403-404) | Correct. $f_n=e_1^{(n)}-e_1^{(n-1)}$ is meromorphic, and at most $\mathrm{ord}_\sigma A$ of these $f_n$ have a pole at $\sigma$. |
| 6.2 last paragraph (l. 406) | Correct but terse. Missing: (i) the list $\{f_n\}$ contains all germs at $t_0$ and is therefore closed under monodromy, so paths that leave $K$ and return give no new singular points over $K$; this is needed for $\Sigma$ to be closed and discrete in $O$. (ii) Hurwitz at fixed $t$ gives equality of the zeros with multiplicity for all nearby $t$, hence equality of germs. |
| 6.3 (i) (l. 410) | Correct in the uniform form $(A_O)$ / $(A1_D)$. $(A1_D)$ plus PIE gives finite order, except for zeros tending to $m_\infty^2$, as the text says. Wording: Finding 3. |
| 6.3 (ii) (l. 412) | Correct. (6.34)-(6.40) use (6.7) only at $t=m_i^2$ and enhanced crossing only at $(m_j^2,m_i^2)$. Unclear: the enumeration (Finding 5). |
| 6.3 (iii) (l. 414) | Correct for $(C_O)$, for both examples and every simply connected $O\ni-\frac12$. The title and the conclusion drawn in Section 0 are too strong (Finding 1). |
| 6.3 (iv) (l. 416) | Correct. For $\alpha>0$, $(t+\frac12)^\alpha f_0$ still has infinitely many branches, because $f_0^{(jq)}\ne f_0$ for $j\ne0$, $\alpha=p/q$. |
| Remark (l. 418) | Correct as a disclaimer, but it contradicts l. 37, and the statement it leaves open is true for $M_{\rm I}$ (Finding 1(c)). |

"One can take $A\equiv1$ if no zero function tends to infinity" (l. 35) is correct.

---

## 4. Sections 0, 1, 7, 9

* **Section 0.** Theorems 1 and 2 as stated answer `task.md`. "What is proved" (l. 39) is accurate, except for the last italic sentence of l. 37. "Numerics ... is not used in the proofs" is true for the parts I read: positivity of $R_n^{\rm II}$ uses the bound $|\kappa_n|\le3.2\,n^{5/4}$, which is proved for all $n\ge2$ (l. 234-237), not the numerical value $1.0512$.
* **Section 1.** Numerator, "isolated", "order" and the Weierstrass-Puiseux remark are correct. The quotes of Def. 5 and of the sentence below it are verbatim. Problem: the claim about [GJ]'s notions (Finding 2).
* **Section 7, table.** All rows follow from Theorems 1 and 2, Lemma 2 and (4.9), or are marked as numerical. NR and NIR for $M_{\rm I}$, NIR for $M_{\rm II}$, "not IE" and the derivative $(-1)^j(j-1)!$ are correct. NR for $M_{\rm II}$ is honestly described as unproved for finitely many pairs $(i,j)$. The Regge growth is correct by derivation; I also checked it with Arb for $t=0.35,\,1.6,\,3.3$, since the text's script covers only $t<0$.
* **Section 9.** The first two bullets are correct and follow from Theorems 1 and 2 and 6.3(i). Missing limitations: Finding 4. The last bullet on (6.7) must be changed (Finding 1).

*Side observation, not needed by the text.* The entry "not examined outside $D'$ and a neighbourhood of $-\frac12$" for $M_{\rm II}$ (l. 431) is honest, but more seems to be true. To leading order the zeros $s_m\approx-\exp\frac{c(t)+2\pi im}{t}$, $c=\log\frac{-\beta(t)}{4\Gamma(1-t)}$, reach the positive $s$-axis for $\mathrm{Re}\,t\approx\mathrm{const}/m$ and collide there with lattice zeros. I found square-root branch points at $t^*\approx0.1858+1.0201i$ ($m=2$, confirmed with the exact $M_{\rm II}$), $0.1172+1.0024i$ ($m=3$) and $0.0829+0.9979i$ ($m=4$; the last two with the leading term of $f$). So $(A_O)$ seems to fail for $M_{\rm II}$ also over neighbourhoods of points $iy$ with $|y|>0.54$. This is numerical and heuristic, not proved, and does not contradict anything in the text.

---

## 5. Section 8: numbers and scripts

`run_all.sh` was run once on a copy, with unmodified scripts and all worker pools capped at 4 processes. All 15 steps ended with exit code 0, after about 5 minutes in total. All `.txt`, `.npy`, `.npz` files and `figure1.png` are byte-identical to the stored ones.

| Row of Section 8 | Number in the text | Recomputed | Does the script test what the row says? |
|---|---|---|---|
| `exact_checks` | resultants $\frac{185895}{131072}$, $-\frac{461057}{5120000}$; degree and positivity for $n\le40$; $1.0512$ | same; $R_1,R_2$ and both resultants also recomputed independently from the definitions | yes |
| `check_formulas` | $1.1\cdot10^{-32}$; $1.1\cdot10^{-23}$; $91,94,95,95$ | $1.07\cdot10^{-32}$; $1.06\cdot10^{-23}$; $91.3,94.4,95.2,95.4$ | yes; but the ranges are 1.2 to 3 decades, not "2-3" ((5.2) covers $5\le\lvert\zeta\rvert\le80$) |
| `cross_check` | 200 points, $\le3\cdot10^{-15}$ | $2.6\cdot10^{-15}$, $2.8\cdot10^{-15}$ | partly: this is mpmath against Arb. The double-precision formulas are compared with mpmath, not Arb, at 300 points, max $9.1\cdot10^{-15}$. Regge growth only for $t<0$ |
| `mi_pencil`, zeros | 113 zeros, 6 values of $t$, $2.3\cdot10^{-14}$ | $13+15+18+20+22+25=113$; $2.29\cdot10^{-14}$ | yes |
| `mi_pencil`, speed and gap | $2.906$; $0.968$; gaps; $3.6\cdot2^{-k}$ | $2.9058$; $0.9676$; gap$\,\cdot2^k=3.60$ to $3.67$ for $11\le k\le24$ | yes for $k\le24$. For $k=25,\dots,30$ the stored values are irregular ($5.0$ to $36.5$ times $2^{-k}$, minimiser not resolved); the text does not say so. Gaps are examined for $t\le31$ |
| `mi_branch`, table | 13 pairs $(t^*,s^*)$ | all digits; confirmed by an independent Arb Newton iteration ($\lvert\Delta t\rvert\le4\cdot10^{-11}$, $\lvert\Delta s\rvert\le5\cdot10^{-7}$, $N_{ss}\ne0$, $N_t\ne0$) | yes |
| `mi_branch`, rest | distance $<2\cdot10^{-5}$; one turn, two turns; 400 points | $1.88\cdot10^{-5}$; ratio $2.0$; $5\cdot10^{-51}$; always 1 zero | yes. But "two for each $k\ge7$" is tested for $k\le16$ only. (The code would print `None` also for a failed Newton iteration; I checked that this does not happen for $k\le6$.) An independent eigenvalue scan (step $5\cdot10^{-4}$ for $t<-0.61$, $5\cdot10^{-6}$ up to $t=-0.545$) gives the same list for $k\le17$ and no other real collision with $-1<t<-0.545$. Another real branch point, $t\approx-1.547$, $s\approx1.27$, lies outside $U_+$ |
| `pie_scan` | 103 values, 1433 zeros, $1.345$ | same; the boundary count agrees for every $t$ | indirectly: $\lvert f'\rvert\cdot$(distance to the next zero) is a substitute for (PIE) with $\kappa=\frac12$ |
| `mii_large_t` | 11547; $0.557,\dots,0.441$ | same, 0 disagreements | yes |
| `mii_real_bp` | 20 values, one for each even $k\le40$ | same; 4 of them confirmed with Arb | yes. The docstring says $s<0.9$, the code scans $s<0.6$ |
| `mii_log_branch` | table of $f_0$; $0.032$; 5 and 4 turns | same; $f_0$ and (5.5') confirmed with Arb to all printed digits | yes |
| `mii_nr` | 2052 boxes, one zero each | same | yes, at 9 values of $t$ per interval |

Last digits in Remark 4.1 (l. 335): Arb gives $s^*=-0.36427$, $0.01272$, $0.05614$; the text has $-0.365$, $0.012$, $0.056$.

---

## 6. How I checked

* **By derivation:** all of Section 6; Findings 1-5, including the product formula for $M_{\rm I}$ (it uses (2.4), (2.10) and 2.6 of the text as given) and the statements about $M_{\rm II}$ (they use Lemma 3 and (5.2)-(5.4) as given); the examples $M_a$, $M_b$; the rows of Section 7.
* **Only numerically:** the branch points of $M_{\rm I}$ for small $k$; the side observation on $M_{\rm II}$ near the imaginary axis (with a leading-order argument); $N_{ss}\ne0$, $N_t\ne0$ at the collisions of $M_{\rm II}$.
* **By derivation and numerically:** the product formula for $M_{\rm I}$, the two examples, the Regge growth.
* **Not checked:** the proofs in Sections 2-5; the statements about Physics Commons submissions #1761, #5044, #5652, #12814; the DLMF references; the numbering in the arXiv PDF and in the JHEP version (no network access).
