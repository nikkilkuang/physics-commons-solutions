> **Header note (added for the submission).** This is the report of a checker of the credits of the run: a subagent of
> the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it is
> not an independent review. The report is unchanged below the line, except that the container path of the run folder is
> removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what it
> asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the credits in `solution/solution.md`

Reviewer: AI agent with a fresh context. Scope: (1) are the credits to the papers complete and right, (2) the 12 lines changed after the last review.

- Start: 2027-01-01 13:00:18 UTC. End: 2027-01-01 13:32:18 UTC.
- SHA-256 of `solution/solution.md`, at the start: `39b0226cffc10d8b12d9aec11c15b4cc28eee8f73fce3dedd5fcb6970e58ddb8`
- at the end: `39b0226cffc10d8b12d9aec11c15b4cc28eee8f73fce3dedd5fcb6970e58ddb8`
- My scripts are in `reviews/scratch_credits/`: `number_map.py` (counts sections, statements and equations with the rules of the preamble), `compare_d1.py`, `more_checks.py`, `pc_checks.py` (compare formulas at 200 to 300 random points with 40 digits). The other scripts there only changed the wording of this report or checked its format.

"The paper" is always arXiv:2612.30195, version 2. Line numbers (l.) are those of `solution/solution.md`.

## Verdict

**The credits are not complete, and two sentences of §11 are wrong.**

- §11 calls formulas new whose content is in the paper (problem 1), and it says that the correction term was worked out here, although it is in the paper (problem 2).
- Birkhoff, who proved that the retrograde orbit exists, is not named anywhere (problem 3). The authors of the paper that poses the question are not named either (problem 4).
- §§8, 12 and 13 name no source and have no row in the table of §11, although many of their steps are in the paper (problems 5 to 7).
- Good: every section, statement and equation number that the text names is right, and nothing is credited to a source that is not there.
- The main claim of novelty stands. I found the right inequality in (0.1), the rate $\omega$, the coefficient $2/k^2$ and the bound (T) in none of the sources, also not as a special case or in other variables. Of the inequality for the action only one special case is there: arXiv:2407.19159, Theorem 3.6, says for small sets of parameters that no *symmetric* periodic orbit has smaller action than the retrograde one. The text says this (l. 365).

Problems 1 to 8 should be corrected before a person submits the text. Problems 9 to 12 are small, 13 is optional. No correction changes the mathematics.

## Problems, in order of importance

### 1. l. 370, "New here", and l. 355 (row §6): formulas for $G$ are called new, but their content is in the paper

*Wrong:* (5.3), (5.6), the second and third formula of (5.7) and (6.2) are listed as new. The row for §6 credits only the special case $\beta=0$, $\varphi=\pi$, $v_1=0$ of (6.2).

*In the source:*
- Lemma D.1, (76)–(78): $X\arg(Zu)$, $X\ln|u|$ and $XS$ (there $Xg=-a_0\,XS$) for **every** position and velocity, in terms of $A=Rq$, $B=-cRh_\varphi$, $V=\sqrt R\,v$. So (6.2) is $|u|^2$ times this with $\beta$ in place of $a_0$, multiplied out.
- Appendix D.3 and Table 2, region K ($R\le\frac3{16}R_L$): the same functions in the same five variables $D,p,\varphi,k\sqrt R,\arg V$, regular at $1/k=0$ and at collision. So (5.3) is there with another constant and in another arrangement.
- Proof of Lemma 3.9: the exact formula for $X\arg W_g$. Together with $XS$ this is (5.6).
- (10) and the display after (26): $\mathop{\mathrm{Re}}(Xu/u)$, the third formula of (5.7).

I compared (3.4), (3.3) for $XS$, (5.3), (6.2) and (13.6) with (76)–(78) at 200 random points: relative differences below $2\cdot10^{-39}$.

*Really new (not found in the paper):* the formulas for $F$, that is (5.2), (5.5), the first one of (5.7) and (6.1); also (7.3).

*Proposed wording for l. 370–371:*

> **New here:** the comparison of the angle with the action, that is, the right inequality in (0.1) and (2.1) for all parameters, with the coefficient $\frac2{k^2}$ and the rate $\omega$ for which it holds; the formulas for $F$ with which it can be proved up to all limits, (5.2), (5.5), the first one of (5.7) and (6.1); the bound (T) for the action of $B$, with (7.3); and hence the inequality $\mathcal A(\gamma)>\mathop{\mathrm{lk}}(\gamma,B)\,\mathcal A(B)$ of Theorem 1(a).
> The formulas for $G$, that is (5.3), (5.6), the second one of (5.7) and (6.2), are new only in their form. $X\arg(Zu)$ and $XS$ are given in Lemma D.1, (76), (77), of arXiv:2612.30195 for every position and velocity, in terms of $A=Rq$, $B=-cRh_\varphi$ and $V=\sqrt R\,v$, and are evaluated there up to all limits (near the primary in the same five variables); $X\arg W_g$ is in the proof of its Lemma 3.9. Here they are combined with the coefficient $\frac2{k^2}$ and arranged in another way. (The third formula of (5.7) is the real part of (10) there, divided by $ku$.)

The rows of the table: see "Proposed new table" below.

### 2. l. 377, "Origin of the plan", last sentence: the correction term was not worked out here

*Wrong:* "Worked out here are the correction term with its coefficient, …". The term $\mathop{\mathrm{Re}}(\bar Z\hat w)$, added to $\arg W_*$ as a correction that returns to its value, so that an inequality holds at every point, is in §6.3, (60), of the paper (there for the inequality with the rotation of the linearised flow). §0 (l. 35), §2 and the table say this correctly, so the text contradicts itself. `log.md` says that the part on dynamical convexity was read (entry of 2026-12-31, 01:58 UTC) before the term was chosen (entry of 02:14 UTC).

*Proposed wording:*

> Worked out here are the coefficient of the correction term (the term itself is in §6.3 of arXiv:2612.30195), $\omega$, the cut-off radii and the proofs.

### 3. §0, §7, §11: Birkhoff is not named

*Missing:* Theorem 1 begins with "There is a symmetric periodic orbit …". That it exists for every mass ratio and every energy below $L_1$ is a theorem of Birkhoff (1915), and the closing condition of §7 is his shooting argument. The word "Birkhoff" does not occur in the text. A reader could think that existence is claimed as new.

*In the sources:* the paper, §1.1 (first sentence), §1.5 ("Birkhoff constructed symmetric retrograde orbits for every mass ratio", with §§16–18 of his article), §4.1 after Theorem 4.1; arXiv:2407.19159, §1 (first sentence) and §3.1 ("Our argument follows Birkhoff's original argument, but it works on the regularization and is quantitative"). The theorem is stated exactly as it is needed here (for every $0<\mu<1$ and every $E<L_1(\mu)$ a symmetric retrograde orbit, for both components), with a short account of the proof, in arXiv:2506.17867 (L. Liu, P. A. S. Salomão), Theorem 5.1. The article of 1915 itself is not among the files in `sources/`, so the text must say that it was not opened.

*Proposed wording, after l. 24:*

> That such an orbit exists for every mass ratio and every energy below $L_1$ is a theorem of G. D. Birkhoff (*The restricted problem of three bodies*, Rend. Circ. Mat. Palermo 39 (1915), 265–334, §§16–18), proved by a shooting argument. (We did not open this article. The theorem and its proof are described in arXiv:2506.17867, Theorem 5.1; see also arXiv:2612.30195, §§1.1, 1.5, and arXiv:2407.19159, §§1, 3.1.)

*Proposed wording, at the end of l. 220 and l. 222:*

> (This is Birkhoff's shooting argument: a symmetric orbit is found from two orthogonal crossings of the axis by a change of sign. arXiv:2407.19159, §3.1, carries it out with validated numerics on boxes of parameters.) … (The near resonance is pointed out in arXiv:2612.30195, §3.6, after (32).)

### 4. §0, §11: arXiv:2407.19159 is credited too briefly, and most authors are not named

*Missing:*
- The names Joung, Liu, Salomão and Hryniewicz do not occur. "van Koert" occurs only in another list. The text says "the paper in which the question was posed" without saying who posed it.
- The Introduction of that paper already says: "numerical experiments suggest that the retrograde orbit is the orbit with minimal action and minimal Conley-Zehnder index, namely … $3$". So the answer was expected. The text does not say so (`novelty.md` does).
- "Not used" (l. 365) names only Theorem 3.6. Also there: index 3 in the Levi-Civita regularisation for $\mu\in[0,0.5]$, $c\in[2.1,2.1+10^{-6}]$ (Theorem 1.2(4)).
- Used or repeated in the text without credit: Proposition 2.2 (retrograde, if the angular momentum has the right sign; l. 148), a global frame from quaternions applied to one vector field (§2.3; here l. 283).

*Proposed wording, a new paragraph in §11 (the sentence on Theorem 3.6 in l. 365 can then go):*

> **From arXiv:2407.19159 (C. Joung, O. van Koert).** The question. The Introduction reports numerical experiments which suggest that the retrograde orbit has the smallest action and index $3$. Proved there, with validated numerics and for small sets of parameters: the retrograde orbit has the smallest action among the symmetric periodic orbits (Theorem 3.6; see also Theorems 1.2(1) and 3.7), and its index is $3$ (Theorem 1.2(4)). Used here: the definition of retrograde orbits and its characterisation by the angular momentum (Definition 2.1, Proposition 2.2) and the formula for the index (Proposition 2.15). A shooting argument with validated numerics and a global frame from quaternions are also there (§§3.1, 2.3).

*Also add a list of references at the end of §11.* The README has most of it (it should name Birkhoff, too), the text has none. Data from the sources in `sources/`:

> - G. D. Birkhoff, *The restricted problem of three bodies*, Rend. Circ. Mat. Palermo 39 (1915), 265–334 (not opened).
> - P. Albers, U. Frauenfelder, O. van Koert, G. P. Paternain, *Contact geometry of the restricted three-body problem*, Comm. Pure Appl. Math. 65 (2012), 229–263, arXiv:1010.2140 (not opened).
> - C. Joung, O. van Koert, *Computational symplectic topology and symmetric orbits in the restricted three-body problem*, Nonlinearity 38 (2025), 025015, arXiv:2407.19159.
> - U. Kandel, *Birkhoff's retrograde orbit conjecture, stability and dynamical convexity in the planar restricted three-body problem*, arXiv:2612.30195 (version 2).
> - L. Liu, P. A. S. Salomão, *Birkhoff's retrograde orbit conjecture in the planar circular restricted three-body problem*, arXiv:2612.32098.
> - L. Liu, P. A. S. Salomão, *Finite energy foliations and global dynamics in the restricted three-body problem*, arXiv:2506.17867.
> - U. L. Hryniewicz, P. Salomão, *Right-handedness on strictly convex energy levels and a conjecture of Ghys*, arXiv:2612.41346.
> - C. A. Grisa, *Exact fiber elimination for the Levi–Civita convexity gates of the planar restricted three-body problem, with a global convexity reconnaissance*, Celest. Mech. Dyn. Astron. 138 (2026), 72, doi:10.1007/s10569-026-10343-w (not opened).
> - B. Chen, solutions of PC-1147 and PC-5945, Physics Commons, issues 2712 and 2692.

### 5. §13 (l. 406–466): no credit and no row in the table

*Missing:* §13 reads as if all derivations were new. Many are those of the paper, step by step, in our notation:

| §13 | in the paper |
|---|---|
| (1.1): $H+\frac12c_0$; $\hat K=\frac{4R}{\kappa^2}(H+\frac C2)$ | §2.1, (2); proof of Lemma 2.2 ($K=4\lvert z\rvert^2(H+\frac12c_0+\frac12E)$) |
| gradient $2Z(g_R+\frac iRg_\varphi)$; (13.1) | proof of Lemma 3.2 |
| (1.3), (3.1): divide by $R$, complete the square | proof of Lemma 3.2 |
| (3.3), first step: $\Lambda$ is half the radial derivative of $\frac14\hat K$ (also l. 362) | proof of Lemma 2.2, $\lambda(X_K)=dK(Y)$ with the radial field $Y$ |
| (3.2): the formula for $Xu$ before (3.1) is inserted, and the step after it; (3.4) as $X\theta+\mathop{\mathrm{Im}}(Xu/u)$ | proof of Lemma 3.2 |
| (5.8): $\partial_RM$, $L>0$ from "left minus right side of (3.1)" | §4.4, (44) and the text after it |
| (5.9): $1-\Delta^{-3/2}=r\Pi$; $\mathfrak a$ without cancellation; second derivatives | Appendix D.1 ($1-D^3=r\varpi$), (80); (7); proof of Lemma D.1 |
| (1.5) from (1.4) and $c=1-\kappa^3$ | §3.4, before (23) |
| (13.6) and $X\arg(Zu)$ from it; $XS$ | Lemma D.1, (77), and its proof. (13.6) is $\frac k{4\sqrt R}(iV-fp)$ there (checked) |
| (7.1) by subtracting $i\nu\Omega u$; $\rho-4$ | §3.6, (30), (31) and the text after them |

*Not in the paper:* (13.2)–(13.5) in this form, the formula (3.3) for $\Lambda$, the full formula for $\lambda$, the formulas for $F$, (7.3).

*Proposed wording, after l. 408:*

> Many of these derivations are those of arXiv:2612.30195 in our notation: (1.1) and $\Lambda$ as a radial derivative in §2.1 and the proof of Lemma 2.2; the gradients, (13.1), (1.3), (3.1), (3.2) and (3.4) in the proof of Lemma 3.2; (1.5) in §3.4; $L>0$ in §4.4; the tide without cancellation in Appendix D.1; (13.6) and $XS$ in Lemma D.1; (7.1) in §3.6.

### 6. §12(ii) (l. 390–399): no credit

*Missing:* $b_0$ in (12.2) is not only similar to the estimate in the paper. It is **exactly** the solution that (32) gives for the quadratic tide $\mathcal H_2$, (15), at $R_B=4/k^2$: modes $j=0,2,-2$ with the factors $2+\ell_0$, $4+\ell_0$, $\ell_0$ and the divisors $\nu$, $4-\nu$, $4+\nu$ (checked at 300 points, differences below $2\cdot10^{-41}$). The proof of Lemma 3.13 estimates these three modes, by $\frac{3/4}\nu$, $\frac{15/8}{4-\nu}$, $\frac{3/8}{4+\nu}$.
Also in the paper: the splitting $\ell=\ell_0+(\ell-\ell_0)$ used in (12.3) (Appendix A.2, there $\ell_B=1/(1+8/k^3)$).
*Difference:* in the paper the modes are estimated; here their sum is subtracted and only the rest is integrated.

*Proposed wording, after (12.2):*

> (This is the answer of the equation to the quadratic tide, that is, the modes $j=0,\pm2$ of (15), (32) in §3.6 of arXiv:2612.30195, with the same divisors. There they are estimated, in the proof of Lemma 3.13; here their sum $b_0$ is subtracted. The splitting $\ell=\ell_0+(\ell-\ell_0)$ below is also in its Appendix A.2.)

### 7. §8 (l. 233–242): no credit and no row in the table

*Missing:* these devices for the computer proof are also in the paper, in the same combination. Some of them are standard.

| §8 | in the paper |
|---|---|
| difference quotient of $R$: derivative along the segment with an enclosure of $R$ on the **whole** segment, intersected with the direct quotient | §4.4(i); Appendix B ("the program intersects the two enclosures of step (i)") |
| $\lvert f\rvert\le\arcsin(\lvert u_B\rvert/\lvert u\rvert)$ | §3.5; Lemma 4.9 |
| in the annulus the outer and the inner function must both exceed the gluing cost; a box may belong to two cases | §3.5, (27), (28); §6.3; Appendix D.4 |
| boxes without an admissible energy are discarded (also rule 1 of §6) | Appendices B, D.4 |
| round to nearest, then widen by about $2.2\cdot10^{-16}\lvert x\rvert$; cube roots verified by cubing; sine and cosine by Taylor polynomials with remainder | Appendices A, B |

*Different here:* means over up to four parts of the segment, derivatives of the combinations (5.8), and the direction $\chi$ as a variable up to $t=0$. The paper uses the mean value theorem in the variable $R$ for the tide (§4.4(ii)).

*Proposed wording:* the row "§8" in the new table below.

### 8. l. 367, "read after this proof was finished": not exact, and common formulas are not mentioned

- The two Commons proofs were read on 2026-12-31 at 08:25–08:30 UTC (`log.md`). The formulas of §§1–9 were final before that (I compared the version of 06:53 UTC in `archive/solution_before_additions/`; later only explanations were added). But §12, §13 and the third program were written on 2027-01-01, **after** the reading.
- I saw no sign that anything was taken. But these formulas and devices are also there:
  - PC-5945: the formulas (1.5) (§1); closed forms of the tide without cancellation, the same functions as $\mathfrak a,\mathfrak b,\mathfrak e,Q_2$ in (5.9) (§5; checked); existence of $B$ by validated integration over half a period and the intermediate value theorem (§5); divided differences near $B$ with the derivative at equality ((7)); $-F_u>2\sqrt F/f$, which has the role of Lemma 5 (§1); index exactly $3$ (§4).
  - PC-1147: the mass formula (1.5) and a closed box of parameters that contains the limit $E\to-\infty$ (§5); divided differences near $B$ ((11)); $g\ge b\,Z(t)$ and $|h|\le.65g$, which have the role of Lemma 5 and the neck criterion ((1)); the three modes of (12.2) with the same divisors, $\omega^2=\nu^2/4$, $n^2-\omega^2=\frac{(4-\nu)(4+\nu)}4$ for $n=2$ ((7); checked), again only estimated.
- The description of the two results in the text is right.

The same statement is in `README.md` (l. 76) and `solution/novelty.md` (l. 78).

*Proposed wording for the heading (only the author can know whether the last part is true):*

> **Related results in the Physics Commons (not used; read on 31 December 2026, after the proof in §§1–9 was finished; §§12, 13 and the third program were written later, without using them).**

*and at the end of the paragraph:*

> Some formulas and devices of this text are also there: (1.5), difference quotients near the orbit and an inequality with the role of Lemma 5 in both; the tide (5.9) without cancellation, existence of the orbit by validated integration and the intermediate value theorem, and index $3$ in PC-5945; the modes of (12.2) with the same divisors in PC-1147.

### 9. l. 204 and l. 355, Lemma 5: the credit names only the more distant version

*Incomplete:* Lemma 3.5 integrates up to $R_0$ and uses $-Q'\ge6R$. A closer version is in §4.5, "near $L_1$", step (ii): $\hat b'(x)^2=2\int_x^1(-\hat b')\hat b''\ge2M_2\bigl(\hat b(x)-\hat b(1)\bigr)$, with integration up to $L_1$ and a lower bound of a second derivative on the way, as in our proof. Lemma 4.7(i) has the constant $\sqrt{3(1+2c)}$. All three concern $\varphi=\pi$; I did not find the version for every $\varphi$ in the paper.

*Proposed wording for l. 204:*

> (The argument is that of Lemma 3.5 of arXiv:2612.30195, which concerns $\varphi=\pi$, the quantity $2q-\frac{y^2}4$ and the constant $\sqrt3$; with integration up to $L_1$ and the minimum of a second derivative, as here, it is used for $\varphi=\pi$ in its §4.5, "near $L_1$", (ii).)

### 10. l. 147–148: $B$ closes, goes once around the primary, has no collision, is symmetric, is retrograde also in axes of fixed direction

*Missing:* the same arguments are in the paper, §3.7 (first paragraph) and §3.1 (after Theorem 3.1).

*Proposed wording, at the end of l. 148:* "(So also in arXiv:2612.30195, §3.1, after Theorem 3.1, and §3.7.)"

### 11. Small formulas and estimates without credit

| here | in the paper |
|---|---|
| l. 68: only "the first two bounds" of (1.2) are credited. The third one follows from $\lvert\nabla T\rvert\le\lvert\xi\rvert\frac{2-r}{(1-r)^2}$ | Appendix C.1, last paragraph |
| Lemma 1(c): $R_L<1$; $\frac{cR_L^3}{1-d_1}=(1-R_L^3)\frac{1-d_1}{2-d_1}\le\frac12(1-R_L^3)$ | §4.1, (35) and the text after it |
| Lemma 1(c): bound for $k\sqrt R$ from $y^2\ge0$ | Lemma D.3(a), for $R\le\frac3{16}R_L$ |
| l. 126: $X\arg(\hat w+ikZ)=\frac k4$ at collision | Lemma 3.2, last statement |
| l. 197–198: $q$; $\Lambda=R(q-\frac12Rv_2)$ | $q=A/R$ (Lemma D.1) $=\mathsf m/R$ ((49)); $\Lambda$ only for $\kappa=0$, as $dh_0(X)$ in the proof of Lemma 2.3(2) |
| l. 208: $L_2$ for $\mu\to0$ | §6.3, before Table 2; Appendix D.2 |
| l. 71: $b_\varphi(R)$ | $\Pi(R,\varphi)$, §4.5 |
| l. 155: $\mathfrak h$ | $c\,g$ in §4.4(ii) |

*Proposed wording for l. 68:* "(The expansion and the first two bounds: arXiv:2612.30195, Lemma 3.3 and its proof; the third one is contained in the bound for the gradient of the tide in its Appendix C.1.)" The others: in the new table below.

### 12. l. 375 (also `README.md` l. 86, `novelty.md` l. 98, `status.json` l. 25), the article of Grisa: two sources in hand say what it contains

*Incomplete:* the text says "could not be opened, not even its abstract … By its title it is about the convexity". But the paper (Appendix E) reports the abstract: "According to its abstract, a further paper of the same author reports exact identities and a numerical scan of convexity for other mass ratios". arXiv:2612.32098 (§2.5) says: "Grisa obtained algebraic reductions of the Levi–Civita curvature tests and numerical surveys of their parameter dependence". Both give the place: volume 138 (2026), article 72.

*Proposed wording:*

> One journal article, which could not be opened: C. A. Grisa, … 138 (2026), 72, doi:10.1007/s10569-026-10343-w. According to arXiv:2612.30195 (Appendix E), which reports its abstract, and arXiv:2612.32098 (§2.5), it contains exact identities and numerical surveys for the convexity of the regularised surface; they mention nothing about the action.

### 13. Cosmetic and optional

- l. 283, l. 357 "the frame": in the paper the frame is built from the unit normal ($e_1=\mathsf J\nu$, $e_2=\mathsf I\mathsf J\nu$), here from the position vector $\mathsf p$. Write "the frame (there from the normal vector, here from $\mathsf p$)".
- l. 58: $\bar k$, $\ell$, $h$, $\mathcal H$ are also the notation of the paper (§3.2). Add them.
- l. 361: the paper's Lemma 2.2 rests on Albers, Frauenfelder, van Koert, Paternain, Proposition 5.1, too. The text says this only of arXiv:2407.19159. That the surface is smooth and $\cong S^3$ also follows in the paper without that theorem (§3.7, "The surface $\mathcal L$").
- l. 365: a pointwise inequality with a total derivative that drops out after integration is also used in arXiv:2612.32098 (Proposition 4.1), for the index. Optional.
- Context, optional: A. Abbondandolo, O. Edtmair, J. Kang, arXiv:2412.01777: an orbit of least action on a uniformly convex surface in $\mathbb R^4$ bounds a disk-like surface of section. This does not say which orbit it is. (arXiv:2612.32098, §2.6, describes this result and a related one of Edtmair.)
- Context, optional, **from my memory only, not among the files, to be looked up before it is cited**: D. Bechara Senior, U. L. Hryniewicz, P. A. S. Salomão, *On the relation between action and linking*. As I remember it, its "action-linking lemma" expresses the contact area of a surface bounded by periodic orbits as a mean of asymptotic intersection numbers. Then the identity behind the volume check in §10 (l. 325) is a simple case of it. The proof of Theorem 1 does not use this identity.

## Proposed new table for §11 (replaces l. 344–357)

It contains the corrections of problems 1, 5 to 7, 9 to 11 and 13. I compared every entry with the source.

```
| here | content | in arXiv:2612.30195 |
|:---|:----------------------|:------------|
| §0 | an angle that increases along every orbit other than $B$; $X\arg W_*>0$ for all parameters (the left inequality in (0.1) is a variant of this) | §§1.2, 3.1, Proposition 3.11 |
| §1.1 | regularisation, scaling, $\kappa,\Gamma,k$, (1.1), $X$, $\theta$, $u$, $\bar k$, $\ell$, $h$, $\mathcal H$ | §§2.1, 2.2, 2.4, 3.2, 6.2 |
| §1.2 | expansion of $h$ and the first two bounds of (1.2); the third bound | Lemma 3.3; Appendix C.1 |
| §1.3 | (1.3); $b(R)$ and (1.4); $b_\varphi(R)$, there $\Pi$; Lemma 1(a), (b) and $k>4$, with the same proofs; in (c) $R_L<1$ and the identity for $cR_L^3/(1-d_1)$, and the way to bound $k\sqrt R$ | Lemma 3.2; §3.3; §4.5; Lemma 3.4; §4.1, after (35); Lemma D.3(a) |
| §1.4 | (1.5) with $D$ as parameter; bounds that stay finite for $D\to0$; a closed box of parameters that contains the limits | §§3.4, 4.5, 6.3, Appendix D |
| §2 | the scheme of Proposition 2 (comparison of two speeds); the argument for $\mathop{\mathrm{lk}}(\gamma,B)\ge1$ and the sign $\epsilon$; $\mathop{\mathrm{Re}}(\bar Z\hat w)$ as a correction of $\arg W_*$ with mean zero (there with the coefficient $-(0.32-0.2D)$) | §§1.4, 6.2; Propositions 3.16, 6.5, 6.8; §6.3 |
| §3 | (3.1), (3.2), (3.4) and the value of $X\arg W_*$ at collision; $XS$ in (3.3), in other variables; the derivation of (3.5); $\lambda$ on $\{\theta=\mathrm{const}\}$ | Lemma 3.2; Lemma D.1; proof of Lemma 3.9; proof of Proposition 6.5 |
| §4 | $W_*$ (there with the radii $0.1k$, $0.2k$), the bound $1.05/\ln2$, (4.1); $B$ closes, goes once around the primary without collision, is symmetric and retrograde also in axes of fixed direction; the reduction to $\varphi\in[0,\pi]$ by the reflection | §3.5; §§3.1, 3.7; §6.3 |
| §5 | the variables $k^2R$, $k^2u_B$ and the regular limit $k=\infty$; (5.1); $X\arg(Zu)$ and $XS$ in a form that is regular at $k=\infty$ and at collision, hence (5.3) in another arrangement and with another coefficient; the first formula of (5.8), $L>0$ and the estimate of differences by derivatives along the segment from $u_B$ to $u$; (5.9) for $\mathfrak a,\mathfrak b,\mathfrak e$ | §3.5, Appendix B; Appendix D; Lemma D.1, Appendix D.3; §4.4, proof of Lemma 3.9; §§2.4, 4.5, Appendix D |
| §6 | the five variables $D,p,x,\varphi,\psi$; $q$ and $v$ (there $A/R$ and $V/\sqrt R$) with $X\arg(Zu)$ and $XS$ in these terms, hence (6.2) for every constant $\beta$ in another form; its special case $\beta=0$, $\varphi=\pi$, $v_1=0$; the argument of Lemma 5 (there for $\varphi=\pi$) and its use near $L_1$; $L_2$ for $\mu\to0$ | §6.3 (region K); Lemma D.1, (76)–(78); §3.4, (19); Lemmas 3.5, 4.7(i), §4.5; §3.4; §6.3 |
| §7 | (7.1), the formula for $\rho-4$, the frequency $\nu$ and the near resonance; existence of $u_B$ (here with another proof) | §3.6; Proposition 3.8 |
| §8 | in the annulus both functions have to exceed the gluing cost, with $\lvert f\rvert\le\arcsin(\lvert u_B\rvert/\lvert u\rvert)$, and a box may belong to two cases; the derivative of $R$ along the segment with an enclosure of $R$ on the whole segment, intersected with the direct quotient; boxes without an admissible energy are discarded; rounding to nearest followed by widening, cube roots verified by cubing | §§3.5, 6.3, Appendix D.4; §4.4(i), Appendix B; Appendices B, D.4; Appendix A |
| §9 | the rotation along $B$ in the $u$-plane between $2\pi$ and $4\pi$ and non-degeneracy (upper bound here with another proof); $\mathsf I,\mathsf J$, the frame (there from the normal vector, here from $\mathsf p$), the orientation, the loop of linear maps with winding number $0$ | Theorem 4.1(3); §6.2, Proposition 6.5 |
| §12 | $b_0$ in (12.2): the three modes of the quadratic tide and their divisors (there estimated, here subtracted); the splitting of $\ell$ | §3.6, (15), (32), proof of Lemma 3.13; Appendix A.2 |
| §13 | the derivations of (1.1) and of $\Lambda$ as half the radial derivative of $\frac14\hat K$; of (13.1), (1.3), (3.1), (3.2), (3.4); of (1.5); of $L>0$; of the tide without cancellation; of (13.6) and $XS$; of (7.1) | §2.1, proof of Lemma 2.2; proof of Lemma 3.2; §3.4; §4.4; Appendix D.1; Lemma D.1; §3.6 |
```

## Table of the comparison

"yes" = credited at the place or in the table of §11, and the named place is right.

### Rows with a problem

| place in our text | content | place in the paper (other sources: named) | credited? | proposal |
|---|---|---|---|---|
| (5.3), (5.6), (5.7) second and third, (6.2); l. 370 | $X\phi$ outside and near $B$ | Lemma D.1, (76)–(78); App. D.3; proof of Lemma 3.9; after (26) | no; called new | problem 1 |
| l. 377 | correction term $\mathop{\mathrm{Re}}(\bar Z\hat w)$ | §6.3, (60) | contradiction: §§0, 2 yes, l. 377 "worked out here" | problem 2 |
| Theorem 1, §7 closing condition | existence of the symmetric retrograde orbit, shooting | Birkhoff 1915, by §§1.1, 1.5; arXiv:2506.17867, Theorem 5.1; arXiv:2407.19159, §§1, 3.1 | no | problem 3 |
| §0, l. 365 | the question, the expected answer, earlier results | arXiv:2407.19159, Introduction, Theorems 1.2, 3.6, 3.7 | incomplete, no names | problem 4 |
| l. 148 | retrograde = sign of the angular momentum | arXiv:2407.19159, Proposition 2.2 | incomplete (only Definition 2.1) | problem 4 |
| l. 283 | global frame from quaternions | §6.2; arXiv:2407.19159, §2.3 | incomplete | problems 4, 13 |
| §13 | ten derivations or steps | see the list in problem 5 | no | problem 5 |
| (12.2) | three modes, divisors $\nu,4\mp\nu$ | §3.6, (15), (32), proof of Lemma 3.13 | no | problem 6 |
| (12.3) | $\ell=\ell_0+(\ell-\ell_0)$ | App. A.2 | no | problem 6 |
| §8 | quotients, annulus rule, discarding, arithmetic | §§3.5, 4.4(i), 6.3; App. A, B, D.4 | no (only the derivative along the segment, in row §5) | problem 7 |
| l. 222 | near resonance $\nu\to2$ | §3.6, after (32) | no | problem 3 |
| l. 367 | time of reading; common formulas | PC-1147, §§1, 3, 4, 5; PC-5945, §§1, 3, 4, 5 | incomplete | problem 8 |
| Lemma 5 | $q>\frac12\sqrt{m_g}\,y$ | Lemma 3.5 (named); §4.5 (ii), Lemma 4.7(i) (not named) | incomplete | problem 9 |
| l. 147–148 | $B$ closes, once around, symmetric | §§3.1, 3.7 | no | problem 10 |
| (1.2), third bound | $\lvert h_\varphi\rvert\le\frac{(2-r)R^2}{(1-r)^2}$ | App. C.1 | no | problem 11 |
| Lemma 1(c) | $R_L<1$, identity, bound for $k\sqrt R$ | §4.1 after (35); Lemma D.3(a) | no | problem 11 |
| end of §3 | value at collision | Lemma 3.2 | no (the lemma is named, not this statement) | problem 11 |
| l. 197–198 | $q$; $\Lambda$ | Lemma D.1, (49); proof of Lemma 2.3(2) | no | problem 11 |
| l. 208 | $X=0$ at $L_2$ for $\mu\to0$ | §6.3, App. D.2 | no | problem 11 |
| l. 375 | article of Grisa | App. E; arXiv:2612.32098, §2.5 | incomplete | problem 12 |
| l. 361 | $\mathcal L\cong S^3$ | Lemma 2.2 (rests on Albers et al.), §3.7 | yes; basis incomplete | problem 13 |

### Rows without a problem

| place in our text | content | place in the paper | credited? |
|---|---|---|---|
| §0, (0.1) left | increasing angle | §§1.2, 3.1, Prop. 3.11 | yes |
| Theorem 1(a) first half, (b) | $\mathop{\mathrm{lk}}\ge1$, index 3 | Theorem 6.1 | yes |
| l. 24, l. 26 | uniqueness; dynamical convexity | Theorems 4.1, 6.1 | yes |
| §1.1 | shift, Levi-Civita, scaling, $\hat K$, $k$, $X$, $\theta$, $u$ | §§2.1, 2.2, 2.4, 3.2, 6.2 | yes |
| l. 60–63 | map to the surface of arXiv:2407.19159 | that paper, §2.2 (its coordinates); the map is not in the sources | yes |
| §1.2 | expansion, first two bounds | (14), Lemma 3.3 | yes |
| (1.3), (1.4) | circle, $L_1$ | (13), (17) | yes |
| Lemma 1(a), (b), $k>4$ | region, coordinates | Lemma 3.4(a), (c), (e) | yes |
| (1.5), (1.6) | parameter $D$ | (23), (48), (79), (81); App. D.1 ($\varrho\le1$) | yes |
| l. 92 | closed box $[0,1]\times[0,\frac14]$ | Table 2, region K (the same box) | yes |
| §2 | scheme, $\mathop{\mathrm{lk}}$, sign | §§1.4, 6.2, Props. 3.16(2), 6.5, 6.8(1) | yes |
| (2.2) | $S$; $\beta,\omega,\delta$ | $S$: (60); the rest not found | yes; new |
| (3.1), (3.2), (3.4) | | (12), (10), (11) | yes |
| (3.3) | $XS$; $\Lambda$ | (77); $\Lambda$ not found as a formula | yes; new |
| (3.5) | $X\arg W_g$ | proof of Lemma 3.9 | yes |
| $\lambda$ on $\{\theta=\mathrm{const}\}$ | | proof of Prop. 6.5 | yes (the $ds$ part is not there) |
| $W_*$, (4.1) | gluing | (26) and the next display | yes |
| symmetry | | §3.7, §6.3, after Lemma 4.9 | yes |
| (5.1) | $Y^2$ | (78), (81), App. D.3 | yes |
| (5.4) | level equation in scaled form | (12); special case (29) | yes |
| (5.8) first formula, $L>0$ | | (44) and the text after it | yes |
| (5.8) others | derivatives of the combinations | not found; for the tide another way (§4.4(ii)) | new |
| (5.9) $\mathfrak a,\mathfrak b,\mathfrak e$ | | (7), (49), (80) | yes |
| (5.9) $Q_2,E_2$ | | only in other combinations ($\mathsf T_1,\mathsf T_2$, proof of Lemma D.1) | not called new |
| (5.10), estimate of $Q_2$ for $r\ge0.8$ | | not found | – |
| five variables of §6 | | Table 2, region K | yes |
| use near $L_1$ | two quantities tend to 0 together | §§1.2, 3.4 | yes |
| (6.1), neck criterion | $F$ near $L_1$ | not found | new |
| (7.1), $\rho-4$, $\nu$ | | (31), (30), §3.6 | yes |
| existence of $u_B$ | | Prop. 3.8 | yes |
| (7.2), Picard steps | | not found (there Fourier series) | – |
| (T), (7.3) | action of $B$ | not found; only "area of a page", Prop. 3.16(1) | new |
| §9, rotation in the $u$-plane | | Theorem 4.1(3), Prop. 6.8(2) | yes |
| §9, frames, orientation, winding 0 | | proof of Prop. 6.5 | yes |
| §9, index formulas | | arXiv:2612.41346, §2.1; arXiv:2407.19159, Prop. 2.15 | yes |
| §10, volume | $V>T_B^2$ | supplement, not open to us | yes ("Not checked") |
| §12(i), (iii) | $y$ as a variable; integration along rays | not found | not called new |

## Task 2: the 12 changed lines

**All changes are correct, and they do what the last report asked for.**

| line | subject | result |
|---|---|---|
| 3 | who wrote, who reviewed | The wording proposed by the last reviewer. "No human took part after the start" cannot be seen from the files; `log.md` names only an automatic stop hook. The reviewers (I too) also see the short memory index of the author; one of its lines says that the claim is "full solution". |
| 30, 40 | both algebra programs named | right; I ran both (13:14 UTC): `algebra_appendix.py` "all true: True 30" (4 s), `algebra.py` "ALL OK" (6 s) |
| 60 | unscaled $z,w$, common sign | right; I derived the map again by hand |
| 178, 354 | credit for $L>0$ | right, §4.4 has the same argument. §13 (l. 447) uses it again without credit (problem 5) |
| 283 | sign of $e_2$; $d\lambda(e_1,e_2)=\lvert\mathsf p\rvert^2$ | right. $d\lambda(a,b)=\langle\mathsf Ia,b\rangle$ gives $d\lambda(\mathsf J\mathsf p,\mathsf I\mathsf J\mathsf p)=\lvert\mathsf I\mathsf J\mathsf p\rvert^2=\lvert\mathsf p\rvert^2$. The projection along $\mathsf p$ changes nothing, because $\langle\mathsf I\mathsf J\mathsf p,\mathsf p\rangle=0$ and $\langle\mathsf I\mathsf p,\mathsf I\mathsf J\mathsf p\rangle=\langle\mathsf p,\mathsf J\mathsf p\rangle=0$ |
| 291 | angle of the polar decomposition | right. The matrix is a positive factor times a rotation; the positive factor turns a direction by less than $\frac\pi2$ at every time; both angles start at the same value and agree modulo $2\pi$ at the end, so they are equal. The trace is less than $2$, because otherwise there is a positive eigenvalue. $\vartheta/\pi\in(2,4)$ gives $3$ |
| 305 | file name | the file exists; it differs from `data/arb.log` only in the version line and two lines with times |
| 310 | numbers of points | agree with `2027-01-01_complete_review.md`, l. 116–126: 33.6 + 1.44 + 0.55 = 35.59 million; 12 parameter points for orbits, 9 for the index |
| 313, 408 | "most of the other steps" | right, as asked |

The changed passages are also in `solution.html`; all 99 sums in `data/SHA256SUMS` are right.

## What I did not check

- Birkhoff's article of 1915, the paper of Albers et al., the article of Grisa and the supplement on Zenodo. They are not among the files.
- The compiled PDF of the sources. All numbers come from my count in the LaTeX files.
- The source code of the three proofs and of the programs of the paper. I compared only what the texts say about the programs.
- Of arXiv:2612.32098, 2506.17867 and 2612.41346 only the places named here; the other downloaded papers not at all.
- Whether the author really took nothing from the two Commons proofs. I can only say which formulas are in both.
- The mathematics beyond the compared formulas and the 12 changed lines; the pages of `solution.pdf`.
