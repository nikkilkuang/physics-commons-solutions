# Theorem A, self-contained: a Kerr horizon collar with a lighter Kerr end of the same angular momentum

Problem PC-1668 (PC-001668). Claim type: negative result. Units $G=c=1$.

**@@STATUS@@**

How to read this document. Sections 1–9 and Appendices A and B contain the whole proof; no file of the earlier package is
needed. Section 4 quotes the gluing theorem of Chruściel and Delay literally and checks its hypotheses one by one
(table H1–H17 in Section 4.2). What that theorem does not state is proved in Section 4.4 and Appendix A; Appendix A is also
a direct proof of everything that is used from it. Section 10 (a strictly future cut) is an optional short corollary; Theorem A
does not use it. "Check $n$" refers to the scripts in `verify/` (Section 11); the proof does not rest on floating-point
computation. Remarks on how the document was produced and checked (the status line above, the evidence paragraphs of Section 11,
Sections 12 and 13) are not part of the proof.

| Step | Where | How it is established |
|---|---|---|
| Constraint map, Kerr slice, Green identity, charges | 2.1–2.3 | derived here; checks 1–3, 11 |
| Killing initial data (KIDs) of the annulus: exactly two | 2.4, App. B | proved here; the Weyl invariant is a computer-algebra identity (check 11) |
| Annulus, cut-off, supports | 3 | definitions |
| Projected solver for the constraints, with parameters | 4 | quoted theorem, hypothesis table, supplement; second, direct proof in App. A |
| The two charges detect the whole residual | 4.5 | proved here |
| Exact compact waves and formula (1), steps R1–R6 | 5 | proved here; checks 4, 5 |
| Two waves with negative total energy | 5.7 | exact rational arithmetic; check 6 |
| The lighter end: its charges are $(-1,0)$ per unit of $\varepsilon$ | 6.1 | proved here; check 7 |
| Final solve: expansion, Brouwer/degree; second proof by the implicit function theorem | 6.2–6.4 | proved here |
| Horizon: outermost, strictly area-minimizing | 7 | proved here; check 3 |
| No continuous symmetry | 8 | proved here |
| Corollary and exterior conditions | 9 | arithmetic; check 6 |

## 1. Statement

**Kerr reference.** $M=1$, $a=3/5$, $r_\pm=1\pm4/5$, so $r_+=9/5$, $r_-=1/5$. $(M_K,g_K,K_K)$ is the complete two-ended slice
$t_{\mathrm{BL}}=0$ of the maximal Kerr extension, $M_K\cong\mathbb R\times S^2$, and $S$ is its bifurcation sphere. $S$ cuts $M_K$ into the
*designated side* $M_+$, on which the Boyer–Lindquist radius $r$ runs over $(r_+,\infty)$, and the other side $M_-$. Sets that are
described by $r$ alone, such as $\{r\le r_a\}$ or $\{r>R\}$, are subsets of $M_+$, unless another space is named. The area of
$S$ is $A=4\pi(r_+^2+a^2)=72\pi/5$. The angular momentum is $|J|=Ma=3/5$.

**Theorem A.** Put $r_a=1801/1000>r_+$. There is $\varepsilon_0>0$ such that for every $\varepsilon\in(0,\varepsilon_0)$ there are smooth, complete,
asymptotically flat *vacuum* initial data $(M_K,g,K)$ with the following properties.

1. $(g,K)=(g_K,K_K)$ on $M_-\cup S\cup\{r_+<r\le r_a\}$. So all fields induced on $S$, and all jets of the data at $S$, are those of
   the Kerr bifurcation sphere.
2. On $\{r\ge22\}\subset M_+$, $(g,K)$ is the slice $t_{\mathrm{BL}}=0$ of the Kerr solution of mass $1-\varepsilon$ with the same signed angular
   momentum (Section 2.3), that is, with the same product $ma=3/5$ of mass and rotation parameter. So the designated end has $E=1-\varepsilon$, $P=0$ and ADM mass $m=1-\varepsilon$.
3. $S$ is a connected marginally outer trapped surface with $\theta_+=\theta_-=0$. It is outermost with respect to the designated
   end, and it has strictly less area than every other enclosure towards that end, including enclosures of finite perimeter.
4. The data can be chosen with no continuous symmetry: no non-trivial Killing field of $g$ preserves $K$. (Then item 2 holds on
   $\{r\ge24\}$.)
5. On the shell $\{r_a\le r\le22\}$ the data converge to the Kerr data in every $C^k$ as $\varepsilon\to0$, at the rate $O_k(\sqrt\varepsilon)$. On the end
   $\{r\ge22\}$ they converge in the weighted norms of Section 9.

*Terms in item 3.* The expansions $\theta_\pm$ are defined in Section 2.1. *Outermost* means: let $E\subset M_K$ be any open set with
smooth compact boundary ($\overline E$ is a smooth manifold with boundary $\partial E$) that is bounded towards the designated end, that is, $E\cap\{r>R\}=\emptyset$ for some $R$ ($E$ may contain
all, part or nothing of $M_-$ and $S$). If $\theta_+(\partial E)\le0$ with respect to the normal pointing out of $E$, then
$E\subset M_-\cup S$. So no weakly outer trapped surface encloses $S$ except $S$ itself, and none crosses $S$ into $M_+$ or lies in $M_+$
as the boundary of a bounded region. An *enclosure* of $S$ towards the designated end is a set $E\supset M_-$ of locally finite perimeter such that
$E\setminus M_-$ has finite volume; its area is $\mathrm{Per}(E)$. The enclosure $M_-$ has area $\mathrm{Area}(S)$. "Every other enclosure"
means that $E\setminus M_-$ has positive volume. A marginally outer trapped surface is *future* if $\theta_+=0\ge\theta_-$; $S$ satisfies this with $\theta_-=0$, and Section 10
gives a version with $\theta_-<0$.

**The proposed inequality.** Let $A$ be the area and $q$ the charge of $S$, let $m$ be the ADM mass of the designated end, and let $J\ge0$ be the angular momentum of $S$ that is to be defined. The inequality of the problem is
$$m^2\ \ge\ \frac A{16\pi}+\frac{q^2}2+\frac{\pi(q^4+4J^2)}A\qquad\text{whenever}\qquad A\ge4\pi\sqrt{q^4+4J^2} .\tag{1.1}$$
The second relation is the *branch condition*. (1.1) is to hold for all asymptotically flat data that satisfy the dominant energy condition and in which $S$ is a connected outermost future marginally outer trapped surface that minimizes area among
its enclosures towards the designated end. The data of Theorem A are of this kind, with $q=0$.

**Corollary.** Let $J(S)$ be any quantity determined by the fields induced on $S$ (the metric of $S$, the values of $g$ and $K$ along $S$, the electromagnetic field on $S$), or by any jet of the data at $S$, that equals
$|J_{\mathrm{KN}}|=m_0|a_0|$ on cross-sections of the horizon of the Kerr–Newman solution with mass $m_0$ and rotation parameter $a_0$, the bifurcation sphere included. For the data of Theorem A, $q=0$, $J(S)=3/5$,
$A\ge4\pi\sqrt{q^4+4J^2}$ holds strictly, and
$$\frac{A}{16\pi}+\frac{q^2}{2}+\frac{\pi(q^4+4J^2)}{A}=\frac9{10}+\frac1{10}=1>(1-\varepsilon)^2=m^2 .$$
So (1.1) fails for every such $J$, already for vacuum data, with or without continuity of $J$. (If $J$ is only required to take the Kerr–Newman value on cross-sections that do not meet the bifurcation sphere, use Corollary 10.1.)

*Idea of the proof.* On a fixed shell outside the horizon, interpolate between the Kerr slices of mass $1$ and $1-\varepsilon$ with the same $ma$.
The vacuum constraints can then be restored on the shell, except for two numbers: the charges that belong to the two Killing fields
$\partial_t,\partial_\phi$ of Kerr. The interpolation contributes $\varepsilon\,(-1,0)+O(\varepsilon^2)$ to them. Two compactly supported gravitational waves of
amplitude $O(\sqrt\varepsilon)$ with opposite angular momenta are added. One of them sits in the ergoregion, where $\partial_t$ is spacelike and a
wave can have negative Killing energy, and the total Killing energy of the two is negative. A wave enters the two charges with *minus* its Killing energy
and *minus* its angular momentum, the latter with the sign convention of Section 2.3 ((5.1) and (2)). So the waves contribute a positive multiple of $(1,0)$ to leading order, and suitable amplitudes cancel both charges exactly.
Nothing changes near the horizon, and the lighter end is paid for by the negative energy of the waves.

