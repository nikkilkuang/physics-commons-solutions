# Novelty check for the extension (`extension.md`)

All times UTC from `date -u`. The search for the main result (`solution.md`) is in `novelty_check.md`. Class of the extension: $x'(t)=-\mu f(x(t-1))$, $f(0)=0$, $f'>0$, constant negative
Schwarzian derivative, i.e. $f_c(x)=(e^{(1+c)x}-1)/(1+c\,e^{(1+c)x})$, $0\le c\le1$. The statements about other papers in this note and in `extension.md` were compared with the papers by referees with a fresh
context: `reviews/review3_citations.md`, for what was added or changed after that check (among it Beretka and Vas 2020) `reviews/review4_changes.md`, and for the passages on $\mu\le\frac\pi2$ (Section 3a) `reviews/review5_literature.md`. The corrections
are worked in.

## 1. Physics Commons

2026-12-31 23:52: "Wright", "PC-4690", "PC-706", "food-limited", "Schwarzian", "tanh" with "delay": new since the last check only #17213 (created 2026-12-31 23:49:30). This is the
submission of `solution.md` as #17213. Its text says that nonlinearities other than $e^x-1$ are not addressed. #148 and #11278 treat only $e^x-1$.

2027-01-01 01:54 to 01:55: "PC-706", "PC-4690", "PC-004690", "Wright", "food-limited", "Schwarzian", "tanh delay": no new issue on this equation. #17213 was accepted at 00:18:08 with the status "AI-checked".

2027-01-01 03:24 to 03:33: the same queries, and "PC-705", "Nazarenko", "delay differential", "slowly oscillating", "negative feedback" with "delay", "rapidly oscillating", "delay equation", "Wright" also in the texts: no new issue on this equation.

2027-01-01 09:49 to 09:50, for the supplement `slope_bound.md`: "PC-4690", "PC-004690", "PC-706", "PC-000706", "Wright equation", "Schwarzian", "food-limited", "Nazarenko", "delay equation" with "period" and "slope", "slowly oscillating": since #17213 no new issue on this equation, none on the class.

2027-01-01 12:05 to 12:06, the same queries and "delay differential" with "periodic", "Wright" with "delay": no change.

2027-01-01 19:07 to 19:09, the same 11 queries as at 12:05, and again 19:55 to 19:57: new is only #18219 (created 17:08:53), a review of #11278 with the verdict "Minor issues only". It concerns $e^x-1$ and not the class. Our proofs use ideas and some bounds of #11278 ((5.6) and (5.7) in `solution.md`), which are proved again there; no result of #11278 is an input.

**An oversight.** Issue #570 (PC-705, created 2026-12-11, accepted 2026-12-12 with the status "AI-checked", classified by its author as a partial result) was among the hits for "PC-706" in all our searches since 2026-12-31 20:23, and for "Schwarzian" since 23:52. We had
read only its title and opened it only on 2027-01-01 at 03:25. It concerns the range $\mu<\frac\pi2$ and corroborates a manuscript of K. Jin, see Section 3a. Until then this note said that we had found no proof for
$\max(\frac{37}{24},\frac{2\pi c}{(1+c)^2})<\mu\le\frac\pi2$; this has been corrected.

## 2. arXiv API (one request every 4 to 5 s, newest first)

* 2026-12-31 23:49, 7 queries: "food-limited" AND delay (1 hit); "negative Schwarzian" AND "delay differential" (5); "slowly oscillating periodic" AND unique (6); "slowly oscillating" AND "negative feedback"
  AND delay (4); "Wright's equation" (10, newest 2026-05-10); "rapidly oscillating" AND "delay differential equation" (1); "delayed negative feedback" AND tanh AND periodic (0).
* 2027-01-01 00:42 to 00:43, 4 queries: "Nazarenko" AND periodic AND delay (0); "uniqueness of periodic solution" AND "differential delay equation" (0); "delay differential" AND "uniqueness of slowly
  oscillating" (0); "Wright conjecture" AND delay (1).
* 2027-01-01 00:58 to 00:59, 10 queries: "period function" AND "delay differential" (5); "unique periodic" AND "delay differential equation" (2); author Krisztin AND delay (8); author Garab AND delay (5);
  author López-Nieto (6); "Schwarzian derivative" AND delay (6); "Hopf" AND "delay differential" AND global AND branches (3); delayed logistic / Hutchinson / delay logistic equation (27); monotone AND "delayed
  feedback" AND "periodic orbits" AND "global attractor" (0); "computer-assisted" AND "delay differential" AND periodic (5). The titles of all hits were read.
* 2027-01-01 01:53 to 01:54, 10 queries: "negative Schwarzian" AND delay (9); "slowly oscillating periodic" (13); "Wright's equation" (10); "Kaplan-Yorke" AND delay (6); "food-limited" (6); tanh AND "delay differential
  equation" AND periodic (0); "delay differential equation" AND isolated AND "periodic orbits" (0); "slowly oscillating" AND uniqueness (9); "scalar delay" AND "periodic orbits" AND bifurcation (4); math.DS AND "delay
  differential equation" (336, the newest 25 read, back to 2026-05-13). New titles whose abstracts were read: 2612.35171, 2612.36547, 2506.09564, 2611.04530. They prove existence for other equations, nothing on this class.

* 2027-01-01 03:31 to 03:32, 13 queries: "negative Schwarzian" AND delay (9); "Wright's equation" (10); "slowly oscillating periodic" (13); "food-limited" (6); "Wright-type" AND delay (4); "global attraction" AND "delay differential" (6);
  "global attractivity" AND delay AND Schwarzian (1); "Jones' conjecture" (117, the newest 12 read); "slowly oscillating" AND uniqueness (9); "delay differential equation" AND folds (13); math.DS AND "delay differential equation" (336,
  the newest 12 read); "delayed negative feedback" (15); author K. Jin AND delay (0). The only new entry since 01:53 is 2612.50133 (self-organised criticality), which is unrelated.

* 2027-01-01 07:48, for the supplement `slope_bound.md`, 3 queries: "period function" AND "delay differential equation" (5); "slowly oscillating" AND period AND delay (11); ("food-limited" OR "Nazarenko" OR "Schwarzian") AND delay AND
  periodic (3). The titles of all hits and the abstracts of 2610.36216 and 2612.35171 were read. Nothing on the slope of the period for $0<c<1$.
* 2027-01-01 09:50 to 09:51, newest entries first, 3 queries: math.DS AND "delay differential equation" (336, the newest 12 read); "delayed negative feedback" OR "Wright's equation" OR "negative Schwarzian" (58, the newest 15 read); periodic AND delay AND ("period map" OR
  "monotonicity of the period" OR "monotone period" OR "period function") (20, the newest 15 read): nothing new on this equation or class.
* 2027-01-01 12:06 to 12:07, newest entries first, the same 3 queries, "slowly oscillating" AND delay (14) and "food-limited" OR "Nazarenko's equation" (6), the newest 12 titles of each read: no new entry.
* 2027-01-01 19:09 and again 19:57, the same 5 queries (336, 58, 14, 20, 6 hits, the newest 12 of each compared with the lists of 12:06): no new entry.

Papers opened because of these searches:

| Paper | What it contains on this class |
|---|---|
| arXiv:0807.3452 (Liz, Röst 2008) | Conjecture 1(b′): unique slowly oscillating periodic solution if the equilibrium is unstable, for decreasing feedback, bounded on one side, with negative Schwarzian derivative |
| arXiv:math/0111285 (Liz, Pinto, Robledo, Trofimchuk, Tkachenko) | Conjecture 1.2 (generalised Wright conjecture), proof for $-f'(0)\le3/2$; Example 1.4 = food-limited equation |
| arXiv:2502.15965 (Díaz, Hasík, Kopfová, Trofimchuk 2025) | the same conjecture; proof for decreasing $f$ and $-f'(0)\le37/24$ (Theorem 1.4); Proposition 1.5: for decreasing $f$ global stability is equivalent to the absence of slowly oscillating periodic solutions; Proposition 1.6: no such solution if $-\pi/2<f'(x)<0$ for $x\ne0$, which gives $\mu<2\pi c/(1+c)^2$ for $f_c$; nothing on uniqueness for $-f'(0)>\pi/2$ |
| arXiv:1801.04325 (Balázs, Röst) | near the Hopf points: Corollary 5.1 (all Hopf bifurcations are supercritical if $Sf<0$), Theorem 4.2 (lower bound for the period) |
| arXiv:2002.01313v2 (López-Nieto) | Theorem 1.3 and Section 1.6: all periodic solutions for odd monotone feedback with $\lvert f(x)\rvert/x$ decreasing. This contains $c=1$ |
| arXiv:2506.07660 (López-Nieto 2025) | its class contains all $f_c$: components are annuli parametrised by time and amplitude (Theorem 2.2), so there are no closed loops of orbits (p. 6, there called isolas); two components have disjoint planar images or are rescaled copies of each other (Theorem 2.5); folds are the critical points of the delay as a function of the amplitude and are not excluded (p. 11) |
| arXiv:1512.09174 (Kennedy, Stumpf) | survey of uniqueness, examples with several slowly oscillating solutions |
| B. B. Kennedy, dissertation, Rutgers 2007, doi:10.7282/T3348KSS, Section 1.3 | quotes the uniqueness theorems of Nussbaum (1979), Cao (1996) and Xie, in a form that it calls simplified |
| T. Krisztin, Electron. J. Qual. Theory Differ. Equ., Proc. 6th Coll. (2000), No. 15, doi:10.14232/ejqtde.1999.5.15 (opened 2027-01-01 02:10) | for $x'=-ax+f(x(t-1))$, $a\ge0$, with odd decreasing bounded $f$ and $xf'(x)/f(x)$ strictly decreasing for $x>0$: at most one periodic orbit for every oscillation frequency (Proposition 4), the number of periodic orbits (Theorem 7); $-\alpha\tanh(\beta x)$ is an example. This contains the number of periodic orbits for $c=1$; $f_c$ with $c<1$ is not odd |

## 3. Journals

* S. Beretka, G. Vas, *Stable periodic solutions for Nazarenko's equation*, Commun. Pure Appl. Anal. 19 (2020), 3257–3281, doi:10.3934/cpaa.2020144. **This is the class of the extension in other variables** (`extension.md`, Section 1.1,
  Example (2)); we noticed this only on 2027-01-01 at 02:17, after the citation check. Read: the publisher's page with the abstract, Table 1, captions and references; the citation contexts on Semantic Scholar. The full text was not
  accessible (the publisher's links for the PDF and the HTML version answered 404 and 500; no arXiv version: queries au:Beretka (0) and Nazarenko AND equation in math.DS, math.CA, q-bio.PE (0) at 02:17). Result: the slowly oscillating positive
  periodic solution is unique and asymptotically stable if the delay or the exponent $n$ is sufficiently large. Table 1 has eleven parameter sets with a bound for the delay. In our variables ($\mu=pn\tau(1-pr/q)$, $c=\min(\kappa,1/\kappa)$,
  $\kappa=q/(pr)-1$ with the letters of that paper): $0.28<c<0.78$, and the bounds are $\mu\ge84.2$ in the best and $\mu\ge381.2$ in the worst case. Semantic Scholar lists no paper that cites it. So for $0<c<1$ we found uniqueness in the literature only
  for large $\mu$, and nothing for the remaining $\mu>\frac\pi2$.
* Á. Garab, T. Krisztin, *The period function of a delay differential equation and an application*, Period. Math. Hungar. 63 (2011), 173–190, doi:10.1007/s10998-011-8173-2. Only the abstract could be read (2027-01-01 02:12): for
  $x'(t)=-ax(t)+f(x(t-\tau))$ with $a>0$ and monotone $f$ with "some convexity properties", for which it is "well known" that there is a unique periodic solution for every oscillation frequency, the period is a nondecreasing function of $\tau$.
  The equation has $a>0$. For non-odd $f$ we know of no such uniqueness theorem: for the negative feedback case the theorem of Krisztin (2000) needs oddness.
* T. Krisztin, *Global dynamics of delay differential equations*, Period. Math. Hungar. 56 (2008), 83–95, doi:10.1007/s10998-008-5083-x (abstract only): a survey; "The dynamics is completely understood only for a small class of nonlinearities."
* Y. Cao, *Uniqueness of periodic solution for differential delay equations*, J. Differential Equations 128 (1996), 46–57: the publisher's page answers 403; **not opened**. The central condition on $h(x)=xf'(x)/f(x)$ is known to us
  from two independent quotations: Kennedy's dissertation (p. 14: $h$ is less than 1, strictly decreasing for $x>0$ and strictly increasing for $x<0$, besides monotonicity of $f'(x)$ and $f(x)/x$ for $x>0$; "simplified") and Beretka and Vas 2020
  (citation context on Semantic Scholar, read on 2026-12-31 and again on 2027-01-01: "requires h(x) = xf ′(x)/f(x) < 1 to be monotone decreasing in x ∈ (0, b) and monotone increasing in x ∈ (−a, 0) with some a > 0 and b > 0"). Krisztin (2000, p. 6)
  uses Cao's technique for odd $f$ and $h$ strictly decreasing for $x>0$. For $f_c$ with $c<1$ we have $h(x)=1+\frac{1-c}2x+O(x^2)$, so $h>1$ for small $x>0$, and the condition fails. This should still be compared with the original.
* X. Xie's theorem (quoted in the same dissertation) gives uniqueness for sufficiently large $\mu$ under conditions that hold for $0<c\le1$, without an explicit bound.
* Semantic Scholar's search answered 429 on 2026-12-31 23:51 (four times) and on 2027-01-01 at 01:01, 01:41, 02:12 and 03:32. So journals without an arXiv version were not searched by keywords. Instead we read, on 2027-01-01 from 03:33 to
  03:54, the titles of the papers from 2019 or later in Semantic Scholar's lists of the papers that cite Jaquette (1801.09806), van den Berg and Jaquette, Jaquette, Lessard and Mischaikow, Lessard, Liz and Röst, Liz et al. (2003), Díaz et al., Balázs and Röst (2020), Cao (1996), Xie (1991), Nussbaum (1975, 1979), Kaplan and Yorke (1975),
  Kennedy and Stumpf, Beretka and Vas, Garab and Krisztin, Krisztin (2000, 2008), Bánhelyi et al., Mallet-Paret and Sell (1996), and the two papers by López-Nieto. This gave the preprints [Wu], [EP] in Section 3a and, as far as titles show, nothing else on this class. One title is on the subject, but the saved data contain no abstract, and the paper was not opened: A. Ivanov, H. Matsunaga, *Global attractivity and
  periodicity in a delay differential equation of population dynamics*, J. Math. Anal. Appl., doi:10.1016/j.jmaa.2026.131043.

## 3a. Earlier claims for the range $\mu\le\frac\pi2$ (found on 2027-01-01, 03:25 to 03:35)

"No periodic orbit for $\mu\le\frac\pi2$" is a part of Theorem E. With [DHKT, Proposition 1.5] it is equivalent to the generalised Wright conjecture for $f_c$. For $c=0$ it is the theorem of van den Berg and Jaquette, for $c=1$ it is [DHKT, Corollary 1.7]
(for $\mu<\frac\pi2$ already from Krisztin's results, see [LPRTT, p. 3]). For $0<c<1$ it is proved for $\mu\le\frac{37}{24}$ and for $\mu<\frac{2\pi c}{(1+c)^2}$ (Díaz et al., see the table in Section 2). Beyond this the following was claimed in 2026 in
manuscripts that are not refereed. We have read Jin's manuscript without checking the proof, and the abstracts of the two others. So we do not count the range $\mu\le\frac\pi2$ as new.

* K. Jin, *Global attraction for Wright-type delay equations with negative Schwarzian derivative*, manuscript in the GitHub collection MColbrook/AIM ("AI for Mathematical Problems"; not the American Institute of Mathematics), problem 322, https://github.com/MColbrook/AIM/pull/218, submitted on 2026-12-03, merged on 2026-12-24. Theorem 1: if $f\in C^3$, $f(0)=0$,
  $xf(x)<0$ for $x\ne0$, $f$ is bounded below, has at most one critical point, which is a local extremum, and $Sf<0$ where $f'\ne0$, then $0<-f'(0)<\frac\pi2$ implies that every solution of $x'(t)=f(x(t-1))$ tends to $0$. The class contains all $-\mu f_c$ (for
  $c=0$ after the reflection $x\to-x$). Physics Commons #570 corroborates it and says that the end point $-f'(0)=\frac\pi2$ is outside the claim. But for $f''(0)\ne0$, that is, for $c<1$, the estimates in Jin's Sections 4 and 5
  are made with comparison slopes $\ge\frac\pi2$; the condition $-f'(0)<\frac\pi2$ is used only in Section 2.1 there, for $f''(0)=0$. So, if the proof is correct, it seems to cover the end point for all $c<1$ (noticed by the referee of
  `reviews/review5_literature.md`, and confirmed by reading these sections on 2027-01-01 at 04:22).
* H.-Y. Wu, *The generalized Wright conjecture for equations with negative Schwarzian derivative*, Zenodo 2026, doi:10.5281/zenodo.25591874: the same statement; moreover $0$ is the only bounded solution on $\mathbb R$. Only the abstract was read (Semantic Scholar).
* Anonymous, *Global attractivity at sharp stability thresholds for a band of delayed feedbacks: discrete population models with long delay, Wright-type equations and the food-limited equation*, Zenodo 2026, doi:10.5281/zenodo.25554608: for a "band" of feedback
  functions and $0<-f'(0)\le\frac\pi2$, **with the end point**, every solution tends to $0$; "for the food-limited equation with $0\le c\alpha\le0.1$, every solution tends to zero if and only if $\alpha r\le(\pi/2)(1+c\alpha)$". In our variables this is $0\le c\le0.1$,
  $\mu\le\frac\pi2$ (and its mirror image $\kappa\ge10$). Only the abstract was read (Semantic Scholar). (The letter $c$ in the family $f_c$, $-0.3\le c\le0.15$, of that abstract has another meaning. Whether the "band" contains our $f_c$ for some $c>0.1$ cannot be
  seen from the abstract.)

All three are about $\mu\le\frac\pi2$ only. The full texts of the two Zenodo preprints were not opened.

## 4. Conclusion

* $c=1$: known in substance (Krisztin 2000; arXiv:2002.01313, Theorem 1.3 and Section 1.6). New is only the computer-assisted proof that is uniform in $c$. The short proof in Remark 2.7 follows arXiv:2002.01313.
* $c=0$: `solution.md` (#17213).
* $0<c<1$: uniqueness of the slowly oscillating periodic solution is known for large $\mu$ (Xie; Beretka and Vas 2020). We found no proof of it, for any single $c$, for all $\mu>\pi/2$; for $\mu>\frac\pi2$ nothing that excludes folds away from the Hopf points, and nothing that excludes components that start at
  no Hopf point. The range $\mu\le\frac\pi2$ is not counted as new: see Section 3a for what is proved in refereed papers and for the claims of Jin, Wu and the anonymous preprint; for $\mu=\frac\pi2$, $0.1<c<1$ we found no
  earlier claim, but the estimates in Jin's manuscript for $f''(0)\ne0$ are made with slopes $\ge\frac\pi2$ and seem to cover this case. Given the theorems of arXiv:2506.07660, the exclusion of further components needs only a
  continuous curve of slow orbits whose planar curves grow from $0$ to $\infty$, not the monotonicity of $\alpha L(\alpha)$. So this part may be accessible from known results (Nussbaum's global bifurcation theorem of 1975 and arXiv:2506.07660);
  we did not find it stated. The uniqueness for all $\mu$ and the absence of folds need the new estimates.
* The slope of the period (supplement `slope_bound.md`, Theorem S: $P'(\alpha)>4$ for $0\le c<1$, $P(\alpha)=\alpha L(\alpha)$). For $c=0$ the bound $P'>4$ is a part of `solution.md` (#17213; Proposition 6.1(i) there); it also follows from $L'>0$ (#148 and #11278), because $L>4$. For $c=1$ we have $P=4\alpha$, which was known.
  For $0<c<1$ we found only local statements: Theorem 4.2 of Balázs and Röst (arXiv:1801.04325) is a lower bound for the period near the Hopf points; for the branch $k=0$ it says $P(\alpha)\ge2\pi$ for $\alpha$ near $\frac\pi2$, which is less than $P'>4$. The theorem of Garab and Krisztin
  (see above) concerns equations with $a>0$. So we count Theorem S as new for $0<c<1$.
* The comparison of orbits with different parameters by rescaling (proof of Theorem 2.6) is López-Nieto's idea.
