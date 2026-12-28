# PC-5860 · Under a Diophantine condition Dio(n₀) on α(z) and the exponents γ_ℓ(z), real-analytic counterexamples of Petrov type I exist at resonant spins; unconditionally, every real-analytic counterexample is of type I and has only the Killing fields K and ∂_φ

**Claim type: partial result.** PC-5860 stays open: the condition Dio(n₀) is not proved at any spin. The proofs are AI-generated and have not been refereed; they were checked only by AI agents (§I.5).

**Part I** (this part) was written for the submission: claims with their status, what is not claimed, prior work. It adds no mathematics. **Part II** consists of verbatim excerpts of the run's write-up; its head note lists the omissions and the only editorial changes. Numbers of sections, theorems and equations are the run's.

## I.1 What is claimed

**Setting** (§0.1). Units $r_0=1$; spin $z=a^2\in(0,3)$, $\Lambda=3(1-z)/(3+z)$ (PC-5860 assumes $\Lambda\ne0$, i.e. $z\ne1$), $E=(z^2+6z-3)/(3+z)$, which vanishes at $z_*=2\sqrt3-3$. A *vacuum metric with data $z$* has $\mathrm{Ric}=\Lambda g$ near a degenerate Killing horizon $\mathcal H$ (Killing field $K$) whose sections carry exactly the data (0.1) of the extremal Kerr–(A)dS horizon; $g_K$ is extremal Kerr–(A)dS and $g_{NH}$ its near-horizon geometry. $\gamma_\ell(z)$ ($\ell\ge2$) are the exponents (0.2) given by the spectrum of the Lamé-type operator $H_z$, $\alpha(z)=\pi/(2\sqrt E\,\mathsf K(-q))$, and $\mathcal R=\{z:\gamma_\ell(z)\in\mathbb N$ for some $\ell\}\subset(z_*,3)$ is the resonant set, countable and dense. By [#5538], real-analytic uniqueness holds for $z\notin\mathcal R\cup\{1\}$; at $z\in\mathcal R$ it constructs formal deformations and leaves open whether a convergent one exists ([#5538], §7).

**Dio($\sigma$)** (Theorem A): there are $c_0>0$, $\tau\ge1$ with (H1) $|k\sigma-\gamma_\ell|\ge c_0k^{-\tau}$ for all $k\ge1$, $\ell\ge2$ with $k\sigma\ne\gamma_{\ell_0}$, and (H2) $|k\sigma-\alpha m|\ge c_0k^{-\tau}$ for all $k,m\ge1$. (At $z=1$, $\alpha=1$ and (H2) fails; $z=1$ is excluded below.)

**Claim 1 (conditional on Dio; Theorem A, parts 2 and 3).** Let $z\in\mathcal R\setminus\{1\}$, $\gamma_{\ell_0}(z)=n_0\in\mathbb N$.
- If Dio($n_0$) holds, then for every $\varepsilon\in\mathbb C\setminus\{0\}$ there is an axisymmetric real-analytic metric on $\mathbb R_v\times(-r_1,r_1)\times S^2$ which is a vacuum metric with data $z$, has scaling limit $g_{NH}$, and is of Petrov type I on an open dense set. So no open set that meets this set is isometric to an open subset of Kerr–(A)dS or of $g_{NH}$: the uniqueness asked for in PC-5860 fails at $z$. The two real parameters of $\varepsilon$ correspond to the kernel $E_{n_0}(z)$ of [#5538, Theorem 2].
- If Dio(1) holds, $g_K$ itself deforms: real-analytic vacuum metrics $g_\varepsilon$ with data $z$, $g_0=g_K$, deviating from $g_K$ at exact order $r^{n_0}$, of type I on an open dense set for $\varepsilon\ne0$.

*Status: detailed proof, checked only by AI; conditional on Dio($n_0$), resp. Dio(1), which is not established at any $z\in\mathcal R$ and for which no method of proof is known. Path: §§2–5 (Prop. 2.1 to Prop. 5.2). The bounds of Lemmas 3.4, 3.5 and Prop. 3.6, uniform in the weight $n$, are proved at the level of a Gronwall/Prüfer sketch; this is the step most likely to hide a gap. Their constants were computed numerically up to $n=1536$ and do not grow (a test, not a proof). The function-space estimates of Lemmas 4.1 and 4.6 (the multilinear estimate and its extension to complex rays) were checked by no program, and by the deep review and the audit only in parts. The algebraic identities are exact computer algebra. Part 1 of Theorem A (one-sided metrics for every $\gamma$ under Dio($\gamma$)) is in Part II with the same status, because part 2 is its case $\gamma=n_0$; part 1 for non-integer $\gamma$ is not claimed separately.*

**Evidence for Dio (Prop. 7.3; computer-assisted).** At the two lowest resonances, $z_{2,3}=0.69682756988\ldots$ ($n_0=3$, $\Lambda>0$) and $z_{3,2}=1.64210356614\ldots$ ($n_0=2$, $\Lambda<0$), the inequalities of Dio($n_0$) and Dio(1) hold with $\tau=1$, $c_0=2\cdot10^{-5}$ for all $k$ with $kn_0\le10^{980}$ (in particular for all $k\le10^{979}$). *Status: computer-assisted (ball arithmetic in Arb, using the explicit constants of Lemma 7.2(b), whose proof is a sketch). This is evidence, not a proof of Dio, which concerns all $k$. No claim depends on it.*

**Claim 2 (unconditional, real-analytic metrics).** Let $z\in(0,3)\setminus\{1\}$ and let $g$ be a real-analytic vacuum metric with data $z$ near $\mathcal H$ that is not isometric near $\mathcal H$ to $g_K$ or $g_{NH}$ (by [#5538] this forces $z\in\mathcal R\setminus\{1\}$). Then (a) $g$ is of Petrov type I on an open dense subset of a neighbourhood of $\mathcal H$; (b) near every point of a neighbourhood of $\mathcal H$ the Killing fields of $g$ are exactly the linear combinations of $K$ and the axial field $\partial_\phi$.

*Status: proved, modulo exact computer-algebra identities; checked only by AI. (a): Lemma 8.4 (axisymmetry, = [#5538, Theorem 1]) and §12.6 (Theorem P, part 1, Steps 1–5, and the paragraph "For real-analytic metrics" after the theorem); a second argument for $z\in(z_*,3)$ is the last paragraph of §11.6 (for analytic metrics, the analyticity that it takes from Theorem D [not included] is given); Step 5 uses the circularity argument of that paragraph. (b): Prop. 12.7, case $z\ne z_*$. At $z=z_*$ no such $g$ exists by [#5538, Theorem 3(1)], so the case $z=z_*$ of Prop. 12.7, which uses Prop. 10.6 [not included], is not needed. For type D, part (a) may also follow from the classification of type D Λ-vacua (§I.4); this was not checked.*

**Claim 3 (unconditional, finitely differentiable metrics; beyond the question posed; Theorem B, parts 1 and 2).**
- Let $z\in(z_*,3)\setminus\{1\}$, $g_b\in\{g_{NH},g_K\}$, $\gamma_\ell>2$, $m=\lceil\gamma_\ell\rceil-1$. For $0<|\varepsilon|\le1$ there is an axisymmetric vacuum metric with data $z$ of class $C^m$ in Gaussian null coordinates, equal to $g_b$ for $r\le0$, with $\mu_\varepsilon=\mu_b+\varepsilon r^{\gamma_\ell}\mathfrak m_\ell(x)+O(r^{\gamma_\ell+\delta'})$ for $r>0$, and isometric to $g_K$ or $g_{NH}$ near no point of $\mathcal H$. As $\gamma_\ell\to\infty$, local uniqueness fails in $C^m$ for every finite $m$.
- At $z\in\mathcal R\setminus\{1\}$ the coefficient of $r^{n_0}$ is free in class $C^N$ on both sides, if no $\gamma_\ell(z)$ is an integer in $(n_0,N]$ (Prop. 9.1).

*Status: argued (weighted Sobolev contraction, §§8.3, 9), checked only by AI; the function-space estimates were not checked line by line. Related constructions on other horizons: [#6931], [#6953].*

## I.2 What is not claimed

Names only; these results of the run are omitted from Part II and are not part of this submission: Theorem A, part 4 (almost every spin); Theorem B, part 3 (uniqueness in $C^{10}$ for $z<z_*$, and the threshold at $z_*$); Theorems C, D, E, F, G, H and the supplement's Theorem S; Theorem P, part 2 ($C^{28}$) and Corollary 12.6; Corollary 7.5; Propositions 6.3, 6.5, 10.3, 10.5, 10.6, 12.5, 12.8, 12.9; the numerical observations of §§6, 7.4 and 13 that no claim uses. The run's readers found and repaired errors in some of these (Theorem G, Theorem F part 3, Corollary 7.5, Proposition 6.3(c)); the deep review did not read most of them. Nothing is claimed at $z=1$ ($\Lambda=0$, extremal Kerr), which PC-5860 excludes; the run's statements include it (§I.4).

## I.3 Where a referee should start

1. Lemmas 3.4, 3.5 and Prop. 3.6 (uniformity in $n$; a loss of $n^\epsilon$ per step would destroy convergence).
2. Lemmas 4.2, 4.3 and Prop. 4.4 (Siegel-type separation and counting; the divisor family $\alpha\mathbb N$ from the residual conformal gauge).
3. §12.6, Steps 1–5: the closed form (12.19) and the uniqueness of the first-order data ($H_z-2E>0$).
4. Lemma 7.2(b), on which the certificate of Prop. 7.3 rests.

## I.4 Prior and related work, and Commons submissions

| Work | Relation |
|---|---|
| [#5538] (PC-5860, accepted) | The base. Lemma 1.1(a), (c) is in its Theorem 2, (b) is a version of its Liouville bound; Lemma 8.4 is its Theorem 1 (re-proved by a mode identity); $E_1(z)=\{0\}$ in its Theorem 1(3) is closely related to Step 4 of Theorem P. New here: convergence under Dio (Claim 1), i.e. the PDE obstacle of its §7, by the route that its §7 suggests (a semilinear circular Weyl–Lewis–Papapetrou conformal gauge with a Siegel/Brjuno small-divisor majorant and analyticity in $x$; the run's §15 [not included] says so), with a second divisor family $\alpha\mathbb N$ that its §7 does not list (whether (H2) is needed is not proved); the deformation of $g_K$; Claims 2 and 3; the inequalities of Prop. 7.3, beyond the finite-weight checks of its Theorem 4(4). |
| T. Tanaka, PALOMAR-2026-12-22-000188 | Known to us only through [#5538], which reports local $C^\infty$ non-uniqueness and failure of finite-order jet determination at the extremal Kerr horizon, $\Lambda=0$. Not opened. The run's statements at $z=1$ are therefore not claimed as new. |
| [#227] (PC-5094), [Zhou] | Smooth rigidity on the branch $z<z_*$; no overlap with Claims 1–3. |
| [#6931] (PC-4320), [#6953] (PC-5835) | Degenerate horizons with hyperbolic sections, $\Lambda<0$: [#6931] has finite-regularity deformations, the same kind of construction as Claim 3 on different horizons; [#6953] has smooth jet rigidity off a resonant locus and formal series on it, with convergence not checked, the analogue of the situation before Claim 1. |
| [PD76], [DKM84], [GP06] | Classification and integration of type D Λ-vacua (record or abstract opened). For type D, Claim 2(a) and Theorem P, part 1 may follow from it; not checked. Not covered by it: the algebraically special types II, III, N, and the argument from the horizon data along a transversal repeated principal null direction. |
| [MS13] | Characterisation of Kerr–NUT–(A)dS among Λ-vacua with a Killing field (abstract opened). Related to Claim 2; not used. |
| [HKS22] | Non-integer exponents at extremal AdS horizons at the linear level; context for Theorem A, part 1 and Claim 3. |
| [DL23] | Classification of the horizon data; used in §0.1. |
| [LL19] | A progress source of PC-5860. Its Theorem 3: smooth axisymmetric marginally trapped first-order (transverse) deformations of the extreme Kerr–AdS horizon are those of Kerr–AdS. [#5538], Theorem 1(3), removes these assumptions; related to Step 4 of Theorem P. |
| [MP21], [MP22], [KLS19] | Extremal isolated horizons and their identification with horizons of type D black holes, without and with $\Lambda$; constraints on extremal horizons stationary to the second order (abstracts opened by the run). Related to Claim 2; not used. |
| #6474 (PC-8424), #8852 (PC-3932) | Other extremal and subextremal uniqueness problems; no overlap. |

Commons: the only submission on PC-5860 is [#5538]. A search of arXiv and INSPIRE on 2026-12-28 found no work on convergent resonant deformations or on finite-regularity non-uniqueness at degenerate horizons with $\Lambda\ne0$ besides those above.

## I.5 How this was checked

The proofs were checked only by AI agents: by subagents of the run (further instances of Claude Opus 5.6), by a deep review and by an audit, both by Claude Opus 5.5. No human has read them.
- *The run* (Claude Opus 5.6, 24 h) started 29 subagents that read parts of its write-up, mostly with programs of their own (readings (a)–(bb) of §14 [not included], and one of the supplement). They found errors, among them two in the statement of Theorem P, part 1, which were repaired. The repairs after the readings (t) and (v)–(bb) were read only by the run's main agent (§14 item 13 [not included]); among them is the present proof of Proposition 12.7(ii), which reader (y) suggested (Remark (a) after Proposition 12.7), and which Claim 2(b) uses.
- *The deep review* re-derived Lemma 4.2, Lemma 4.3 with Prop. 4.4, Prop. 5.2, the mode identity of Lemma 8.4, and Steps 2 and 4 of Theorem P; it checked the logic of Lemma 2.2 and Prop. 5.1, the sketch of Lemmas 3.4, 3.5 and Prop. 3.6 for consistency (not line by line), spot-checked Lemmas 4.1, 4.6 and the exponents in Theorem B, part 1, and recomputed $\alpha(z_{2,3})=1.5102964328850629294$ and $\alpha(z_{3,2})=0.6544120986114814206$ with its own code, in agreement with Prop. 7.3.
- *The audit* re-ran `verify/run.sh` from an empty copy in the pinned environment (all 69 outputs as stored), compared Part II with the run's file by its own script, rebuilt the trace from the redacted source, recomputed $z_{2,3}$, $z_{3,2}$, $\alpha$ and the minima of step (ii) of Prop. 7.3 with its own spectral code, tested the counting bound of Lemma 4.3 with its own program, re-derived the expansion of $I^3-27J^2$ in Prop. 5.2 by computer algebra, and checked by hand Steps 1–5 of Theorem P with the closed form (12.19), the paragraph "For real-analytic metrics" and the proof of Prop. 12.7. It read Lemmas 3.4, 3.5 and Prop. 3.6 for consistency only, and did not check Lemmas 4.1, 4.6 or §§8.2–9 line by line.
- *Packaging*: `verify/run.sh` was run from an empty copy, with the pinned Python 3.12.16 environment (`check_output.txt`) and with a fresh venv from `verify/requirements.txt`; both runs exited 0, and all 69 outputs were the same as the run's stored ones. Part II was checked by script against the run's file.

## I.6 Reproduction

`bash verify/run.sh` runs the 67 jobs of the run's `run_all.sh` behind Claims 1–3 and Prop. 7.3 (37 programs, unchanged; about 5 minutes on 6 cores) and compares every output with the run's stored one. Exact: the identities of Props. 2.1, 3.1, Lemmas 2.3, 3.2 and of (1.5), (1.6), (8.10), (8.14), (11.1), (12.19), (12.26), (12.27), several with a second program. Certified: Prop. 7.3, with a negative control. Numerical, without error bounds: the constants of Lemmas 3.4, 3.5, Prop. 3.6; the series of §4 at $z_{2,3}$, $z_{3,2}$, whose partial sums have a four-dimensional Ricci residual that falls with the order (at $z_{2,3}$, $t=0.05$, $x=0$: $4\cdot10^{-2}$ with one order, $5\cdot10^{-11}$ with ten), an illustration only.

## References

Only works that were opened are listed (the run's opened sources, or the record or abstract opened for this submission); every work cited in Part II is here.

- [#5538] Physics Commons issue 5538 (PC-5860, accepted). https://github.com/OpenRSI-Foundation/physics-commons/issues/5538
- [#227] Physics Commons issue 227 (PC-5094). https://github.com/OpenRSI-Foundation/physics-commons/issues/227
- [#6931] Physics Commons issue 6931 (PC-4320). https://github.com/OpenRSI-Foundation/physics-commons/issues/6931
- [#6953] Physics Commons issue 6953 (PC-5835). https://github.com/OpenRSI-Foundation/physics-commons/issues/6953
- [Zhou] Y. Zhou, Finite determination of Einstein metrics near degenerate Killing horizons, arXiv:2611.11495 (v2).
- [DL23] M. Dunajski, J. Lucietti, Intrinsic rigidity of extremal horizons, arXiv:2306.17512.
- [LL19] C. Li, J. Lucietti, Electrovacuum spacetime near an extreme horizon, Adv. Theor. Math. Phys. 23 (2019) 1903–1950, arXiv:1809.08164.
- [MP21] D. Matejov, J. Podolský, Uniqueness of extremal isolated horizons and their identification with horizons of all type D black holes, Class. Quantum Grav. 38 (2021) 135032, arXiv:2101.00038 (abstract).
- [MP22] D. Matejov, J. Podolský, Extremal isolated horizons with Λ and the related unique type D black holes, Phys. Rev. D 105 (2022) 064016, arXiv:2112.12293 (abstract).
- [KLS19] M. Kolanowski, J. Lewandowski, A. Szereszewski, Extremal horizons stationary to the second order: new constraints, Phys. Rev. D 100 (2019) 104057, arXiv:1907.00955 (abstract).
- [HKS22] G. T. Horowitz, M. Kolanowski, J. E. Santos, Almost all extremal black holes in AdS are singular, arXiv:2210.02473.
- [PD76] J. F. Plebański, M. Demiański, Rotating, charged, and uniformly accelerating mass in general relativity, Ann. Phys. 98 (1976) 98–127, doi:10.1016/0003-4916(76)90240-2 (INSPIRE record).
- [DKM84] R. Debever, N. Kamran, R. G. McLenaghan, Exhaustive integration and a single expression for the general solution of the type D vacuum and electrovac field equations with cosmological constant for a nonsingular aligned Maxwell field, J. Math. Phys. 25 (1984) 1955–1972, doi:10.1063/1.526386 (INSPIRE record).
- [GP06] J. B. Griffiths, J. Podolský, A new look at the Plebański–Demiański family of solutions, Int. J. Mod. Phys. D 15 (2006) 335, arXiv:gr-qc/0511091 (abstract).
- [MS13] M. Mars, J. M. M. Senovilla, A spacetime characterization of the Kerr–NUT–(A)de Sitter and related metrics, arXiv:1307.5018 (abstract).

---

# Part II. The proofs: verbatim excerpts of the run's write-up

*This part copies, verbatim, the parts of the run's write-up `solution.md` (2,046 lines, 498 KB) on which the claims of Part I depend: 754 of its lines, in their original order. It keeps the run's section, theorem and equation numbers and its first-person voice. Part I refers to them by the run's numbers.*

*Included, by line numbers of `solution.md`: the title (1); §0.1 and §0.2 up to part 3 of Theorem A, the two paragraphs after it, and parts 1 and 2 of Theorem B (15–48, 50–53, 57–62); the outline of the proof of Theorem A, §§1–5 without Remark 4.5, and §§7.1–7.3 (159–473, 482–548, 712–778); §8 and §9 up to Proposition 9.1 and the paragraph after it (925–1087); the heading of §11, §11.1, and the last paragraph of §11.6, which contains the circularity argument used in Step 5 of the proof of Theorem P (1273, 1279–1288, 1347–1348, 1355–1359); the heading of §12, §12.1 without Lemma 12.1, and the beginning of §12.2, which fix the notation of §12.6 (1397, 1401–1407, 1413–1421); §12.6 up to part 1 of Theorem P, the two paragraphs after it, Steps 1–5 of its proof, and Proposition 12.7 with its proof and remarks (1580–1586, 1589–1591, 1609–1631, 1679–1707).*

*Editorial changes are only these, 26 edits in all (a script of the packaging, and independently one of the audit, checked that the excerpts are the run's text with exactly these changes; the scripts are not part of these materials):*
- *Every omission is marked "Omitted from this document" and says what was left out.*
- *A reference to a section, theorem, lemma, remark, step or equation that is not in this document is followed by the tag "[not included]"; once, "Steps 4 and 6" is followed by "[Step 6 not included]". Items of which only a part is included (§0.2, §4, §7, §9, §11, §11.6, §12, §12.1, §12.2, §12.6; Theorems A, B and P) and headings are not tagged.*
- *The run divides its write-up into "Part I. Real-analytic metrics" (§§1–7), "Part II. Smooth and finitely differentiable metrics" (§§8–12) and "Part III" (§§13–15, not included). To avoid confusion with the two parts of this document, the two included headings read "Run's Part I" and "Run's Part II". "Part I" inside the excerpts (in §9) means the run's Part I.*

*How to read the excerpts:*
- *Status words in the excerpts ("proved", "computer-assisted proof", "verified") are the run's own. The status that this submission claims for each result is in Part I, §I.1.*
- *The "readers" (for example "reader (y)" in Proposition 12.7) and the "independent" code and computations mentioned in the excerpts are further instances of the same model (Claude Opus 5.6) started by the run, or code written by the run itself. No human was involved (Part I, §I.5).*
- *Script names in code font refer to the run's `code/` directory. Those behind the claims of Part I are copied unchanged to `verify/code/` and run by `verify/run.sh`. `resonance_table.py` (the certified test at 14 further resonances, for $kn_0\le10^{45}$) and `gauss_kuzmin.py` (statistics of the partial quotients of $\alpha$), cited at the end of §7.3, are not included; their results are the run's observations, and no claim of Part I uses them.*
- *The excerpts state results for every spin $z\in(0,3)$, including $z=1$ ($\Lambda=0$, extremal Kerr). Nothing is claimed at $z=1$, which PC-5860 excludes (Part I, §I.2).*

# Local uniqueness at rotating extremal Kerr–(A)dS horizons (PC-5860): conditional failure for real-analytic metrics, results for smooth metrics

*[Omitted from this document: the run's summary of all its results and its table of contents (lines 2-14 of the write-up); Part I states what is claimed here.]*

## 0. Results

### 0.1 Setting

Units: horizon radius $r_0=1$; $z=a^2\in(0,3)$, $w=\sqrt z$, and

$$\lambda:=\Lambda=\frac{3(1-z)}{3+z},\quad q=\frac{\lambda z}{3},\quad E=z-\lambda=\frac{z^2+6z-3}{3+z},\quad j=\frac{3+z}{3-z},\quad k_0=\frac{2w}{j},$$

$$B=1+zx^2,\qquad p_0=(1-x^2)(1+qx^2),\qquad x\in[-1,1].$$

$0<z<1$ is Kerr–de Sitter, $1<z<3$ Kerr–anti-de Sitter ($z=1$ is $\Lambda=0$). $E$ is $-D(z)$ of [#5538]; it vanishes at the *ultracold* value $z_*=2\sqrt3-3$ and is positive on the *black-hole branch* $(z_*,3)$.

**Data of parameter $z$**: on $S^2\ni(x,\phi)$, the metric and one-form

$$\gamma=\frac{B}{p_0}dx^2+\frac{j^2p_0}{B}d\phi^2,\qquad \mathsf h=-\frac{B_x}{B}dx-\frac{j^2p_0k_0}{B^2}d\phi .\tag{0.1}$$

A *vacuum metric with data $z$* is a Lorentzian metric $g$ with $\mathrm{Ric}(g)=\Lambda g$ near a null hypersurface $\mathcal H\cong\mathbb R\times S^2$ and a Killing field $K$ that is null, non-zero and geodesic with zero surface gravity on $\mathcal H$, such that the cross-sections have induced metric $\gamma$ and $\nabla_XK=-\tfrac12\mathsf h(X)K$ for $X\in T\mathcal H$. In Gaussian null coordinates (GNC) this is $g=2dv\,dr+2r\,\mathsf h_a dx^adv+r^2F\,dv^2+\mu_{ab}dx^adx^b$ with $K=\partial_v$ and $\mu|_{r=0}=\gamma$, $\mathsf h|_{r=0}$ as in (0.1). The two known vacuum metrics with data $z$ are the near-horizon geometry $g_{NH}$ (1.1) and extremal Kerr–(A)dS $g_K$ (1.2). By the classification of Dunajski and Lucietti [arXiv:2306.17512] the data (0.1), $0<z<3$, are, up to scaling and twofold covers, those of all degenerate Killing horizons in vacuum, for every $\Lambda\in\mathbb R$, that have compact sections and are not static (§12.6, proof of Corollary 12.6 [not included]). So the theorems below apply to all these horizons.

**Spectrum.** Let $H_zy=-(p_0y_x)_x+V_zy$, $V_z=4-4q-2\lambda+2qx^2+4(1+q)^2x^2/p_0$, on $L^2(-1,1)$, with eigenvalues $E\nu_\ell(z)$, $\ell=2,3,\dots$ (increasing), and real eigenfunctions $y_\ell$ in some fixed normalisation, and put

$$\gamma_\ell=-\tfrac12+\sqrt{\tfrac14+\nu_\ell},\qquad \nu_\ell=\gamma_\ell(\gamma_\ell+1),\qquad \alpha(z)=\frac{\pi}{2\sqrt E\,\mathsf K(-q)} ,\tag{0.2}$$

$\mathsf K(m)=\int_0^{\pi/2}(1-m\sin^2\varphi)^{-1/2}d\varphi$. [#5538] shows that analytic uniqueness holds for $z\in(0,z_*]$ and for $z\in(z_*,3)\setminus(\{1\}\cup\mathcal R)$, where $\mathcal R=\{z:\ \gamma_\ell(z)\in\mathbb N\text{ for some }\ell\}$ is countable and dense ($1\in\mathcal R$, because $\gamma_\ell(1)=\ell$), and leaves open whether uniqueness really fails at $z\in\mathcal R$ (existence of a *convergent* deformation), and what happens for smooth metrics when $z\ge z_*$.

### 0.2 Theorems

**Theorem A (analytic metrics).** Let $z\in(z_*,3)$, $\ell_0\ge2$ and $\gamma:=\gamma_{\ell_0}(z)$. For $\sigma>0$ let $\mathrm{Dio}(\sigma)$ be the hypothesis: *there are $c_0>0$, $\tau\ge1$ such that*

* (H1) $\ |k\sigma-\gamma_\ell|\ge c_0k^{-\tau}$ *for all integers $k\ge1$, $\ell\ge2$ with $k\sigma\ne\gamma$;*
* (H2) $\ |k\sigma-\alpha m|\ge c_0k^{-\tau}$ *for all integers $k,m\ge1$.*

1. *If $\mathrm{Dio}(\gamma)$ holds, then for every $\varepsilon\in\mathbb C\setminus\{0\}$ there are $r_1>0$ and functions $a,b,c,h$ of $(t,x)$, real-analytic near $\{0\}\times[-1,1]$ and vanishing at $t=0$, such that with $t=r^{\gamma}$ the metric (5.1) solves $\mathrm{Ric}(g)=\Lambda g$ on $\mathbb R_v\times(0,r_1)\times S^2$, differs from $g_{NH}$ by $O(r^\gamma)$ in the scale-invariant frame $r^{-1}\partial_v,\,r\partial_r,\,e_1,e_2$, and is algebraically general (Petrov type I) on an open dense set. Here $\varepsilon$ is the amplitude of the leading term: the master variable (3.4) of the terms of order $r^\gamma$ is $\varepsilon y_{\ell_0}$.*
2. *If $\gamma=n_0\in\mathbb N$ (so $z\in\mathcal R$) and $\mathrm{Dio}(n_0)$ holds, these metrics are real-analytic on $\mathbb R_v\times(-r_1,r_1)\times S^2$, are vacuum metrics with data $z$ whose scaling limit is $g_{NH}$, and are Petrov type I on an open dense set. In particular no open subset meeting that set is isometric to an open subset of Kerr–(A)dS or of a near-horizon geometry: the uniqueness asked for in PC-5860 fails at this $z$.*
3. *If $\gamma=n_0\in\mathbb N$ and $\mathrm{Dio}(1)$ holds, extremal Kerr–(A)dS itself is deformable: there is a family $g_\varepsilon$, $\varepsilon\in\mathbb C$, of real-analytic vacuum metrics with data $z$ on neighbourhoods of $\mathcal H$ (which may depend on $\varepsilon$), $g_0=g_K$, whose deviation from $g_K$ in scale-invariant frames is of exact order $r^{n_0}$ for $\varepsilon\ne0$, and which are Petrov type I on an open dense set for every $\varepsilon\neq0$.*

*[Omitted from this document: part 4 of Theorem A (almost every spin; not part of this submission).]*

The two real parameters in $\varepsilon$ correspond to the two parities under the reflection $x\mapsto-x$; they are the two-dimensional kernel $E_{n_0}(z)$ of [#5538, Theorem 2]. In parts 1 and 2 the scaling $(v,r)\mapsto(v/s,sr)$ removes $|\varepsilon|$, so that up to isometry only $\arg\varepsilon$ remains; in part 3 both parameters are essential, up to $\varepsilon\mapsto(-1)^{\ell_0}\bar\varepsilon$ (Theorem E [not included]).

*On the hypothesis.* For $\sigma\in\mathbb N$, (H2) holds for some $\tau$ if and only if $\alpha(z)$ is irrational and not a Liouville number: if $|k\sigma-\alpha m|<1$ then $m\le Ck$, and conversely $\sigma|p-\alpha m|=|p\sigma-\alpha m\sigma|$. Each of the two conditions can be weakened if the other one is kept: (H2) to a condition of Brjuno type, (H1) to a lower bound $c_0\exp(-k^\beta)$ with $\beta<1/\tau$, see Remark 4.5 [not included]. (H1) also excludes the coincidences $k\sigma=\gamma_\ell$ with $k\ge2$. For $k=2$ this cannot be avoided: for every $\ell_0$ there are infinitely many spins with $2\gamma_{\ell_0}\in\{\gamma_\ell\}$ at which the conclusion of part 1 is false for this $\ell_0$ and every $\varepsilon\ne0$, see Proposition 6.5 [not included]. ($\gamma_{\ell_0}$ is not an integer at the nine spins given there, nor at those close to $z=3$; so parts 2 and 3 are not affected.) Numerical results indicate that (H2) cannot simply be dropped: at certain spins at which it fails there is no solution of the form (5.1), and the coefficients of the corresponding series in Gaussian null coordinates grow factorially, see Remark 6.1 [not included]. Remark 6.2 [not included] relates the radius of convergence at nearby spins, and at the resonance $z_{2,3}$, to closed null leaves, also numerically. Proposition 6.3 [not included] isolates one scalar equation whose formal solution must converge if the deformations are to converge for more than a null set of amplitudes.

*[Omitted from this document: a remark on Proposition 7.3 and Corollary 7.5 (Corollary 7.5 is not part of this submission).]*

**Theorem B (finite differentiability, no hypothesis).**

1. *Let $z\in(z_*,3)$, let $g_b$ be $g_{NH}$ or $g_K$, $\ell\ge2$ with $\gamma_\ell>2$, and $m=\lceil\gamma_\ell\rceil-1\ (\ge2)$. For $\varepsilon\in\mathbb C$, $0<|\varepsilon|\le1$, there is an axisymmetric vacuum metric $g_\varepsilon$ with data $z$, of class $C^m$ in GNC, on a neighbourhood $|r|<r_1$ of $\mathcal H$ ($r_1$ independent of $\varepsilon$), with $g_\varepsilon=g_b$ on the side $r\le0$, and for $r>0$, in GNC,*
$$\mu_\varepsilon=\mu_b+\varepsilon\,r^{\gamma_\ell}\,\mathfrak m_\ell(x)+O(r^{\gamma_\ell+\delta'}),\qquad\delta'>0,$$
*where $\mu$ is the $S^2$-part of the metric (8.1) and $\mathfrak m_\ell\not\equiv0$ is the explicit trace-free tensor (9.1) (for complex multiples of trace-free tensors see there). Every neighbourhood of every point of $\mathcal H$ contains points where $g_\varepsilon$ is not of Petrov type D; so near no point of $\mathcal H$ is $g_\varepsilon$ isometric to $g_K$ or $g_{NH}$. Since $\gamma_\ell\to\infty$, local uniqueness fails in $C^m$ for every finite $m$, even among metrics that coincide with $g_b$ on one side of $\mathcal H$ and to order $m$ on $\mathcal H$.*
2. *(The resonant coefficient is free.) Let $z\in\mathcal R$, $\gamma_{\ell_0}(z)=n_0$, and let $N\ge n_0$ be an integer such that no $\gamma_\ell(z)$ is an integer in $(n_0,N]$. For $\varepsilon\in\mathbb C$, $0<|\varepsilon|\le1$, there is an axisymmetric vacuum metric with data $z$, of class $C^N$ on both sides of $\mathcal H$, with $\mu_\varepsilon=\mu_b+\varepsilon r^{n_0}\mathfrak m_{\ell_0}(x)+O(|r|^{n_0+\delta'})$, $\delta'>0$. Near no point of $\mathcal H$ is it isometric to $g_K$ or $g_{NH}$ (Proposition 9.1).* (At $z_{2,3}\approx0.6968$ and $z_{3,2}\approx1.6421$ the condition on $N$ holds for every $N\le10^{980}$, by a computer-assisted proof, Proposition 7.3.)

*[Omitted from this document: part 3 of Theorem B; the statements of Theorems C, D, E, F, P, G, H; §§0.3-0.5 (summary table, status list, reading guide). None of these is part of this submission; for Theorem P part 1 see §12.6 below.]*

# Run's Part I. Real-analytic metrics

**Outline of the proof of Theorem A.**

1. *Gauge (§2).* For $r>0$ the metric is written in the form (2.1), with a flat conformal gauge on the two-dimensional orbit space. The field equation becomes a semilinear elliptic system (2.7) for four functions $U=(a,b,c,h)$ on a strip, $s=\log r$, whose two edges are the two halves of the axis. The coefficients do not depend on $s$, and only first derivatives of $U$ enter quadratically.
2. *Recursion (§4.1).* $U=\sum_ke^{k\sigma s}U_k$. At each order $U_k$ solves a linear boundary value problem for ordinary differential equations in $\vartheta$, with the weight $n=k\sigma$.
3. *Linear theory (§3).* One combination of the unknowns, the master variable $y$, satisfies $[H_z-En(n+1)]\,y=$ source; the rest is residual gauge freedom, which is regular at both edges only if $n\in\alpha\mathbb N$. So the problem at weight $n$ is solvable if $n\notin\{\gamma_\ell\}\cup\alpha\mathbb N$, and the solution is bounded by $C/(\delta_1\delta_2)$, the distances of $n$ to the two sets, *with a constant that does not depend on $n$* (Proposition 3.6).
4. *Convergence (§§4.2–4.4).* The products in the source cost at most a logarithm (Lemma 4.1). By $\mathrm{Dio}(\sigma)$ two orders with very small divisors are far apart, so the product of the divisors along a tree of the recursion is at least $C^{-k}$ (Lemmas 4.2, 4.3). This gives $\|U_k\|\le C^k$, also in a complex neighbourhood of $[-1,1]$ in the variable $x$.
5. *Horizon and Petrov type (§5).* In the coordinates of (5.1) the metric is a convergent series in $r^\sigma$ with coefficients that are analytic on $S^2$. If $\sigma\in\mathbb N$ it extends analytically across $r=0$ and has the data (0.1). The leading term of $\mathsf I^3-27\mathsf J^2$ is computed explicitly and is not zero.
6. *Almost every spin (§6 [not included]).* Borel–Cantelli, with the expansion $\gamma_\ell+\frac12=\alpha(\ell+\frac12)+O(1/\ell)$ of Lemma 1.1.

## 1. Background

### 1.1 The two model metrics

$$g_{NH}=2B\,dv\,dr-EBr^2dv^2+\frac{j^2p_0}{B}(d\phi-k_0r\,dv)^2+\frac{B}{p_0}dx^2,\tag{1.1}$$

$$g_K=-\frac{\Delta}{\varrho^2}\varpi^2+2\varpi\,d\hat r+\frac{\varrho^2}{p_0}dx^2+\frac{p_0}{\varrho^2}\Big(\frac{j(\hat r^2+z)}{1+z}d\phi-w(\hat r^2-1)dv\Big)^2,\tag{1.2}$$

$$\varrho^2=\hat r^2+zx^2,\quad \varpi=B\,dv+\frac{wj}{1+z}(1-x^2)d\phi,\quad \Delta=(\hat r^2+z)\Big(1-\frac{\lambda\hat r^2}3\Big)-2M\hat r,\quad M=\frac{(1+z)^2}{3+z}.$$

(1.2) is the usual extremal Kerr–(A)dS metric in ingoing co-rotating coordinates. The following facts are used; they are checked exactly by `check_typeD.py` and `check_kerr_form.py`.

* (F1) $\Delta(1)=\Delta'(1)=0$, $\tfrac12\Delta''(1)=E$, $\tfrac16\Delta'''(1)=-\tfrac43\lambda$. Both metrics satisfy $\mathrm{Ric}=\lambda g$ and are of Petrov type D everywhere, with $\Psi_2=-M/(\hat r\mp iwx)^3\neq0$ (put $\hat r=1$ for $g_{NH}$).
* (F2) On $\hat r=1$ (resp. $r=0$, $r=\hat r-1$) the two metrics have the same $g(K,\cdot)=B\,dr$, the same $dK^\flat$ and the same induced metric, $K=\partial_v$. Since $\nabla_XK=\tfrac12(i_XdK^\flat)^\sharp$, they have the same data, namely (0.1). Indeed for (1.1), $K^\flat=B\,dr+O(r)$, $dK^\flat|_{r=0}=B_xdx\wedge dr-\frac{j^2p_0k_0}{B}dr\wedge d\phi$, and $i_XdK^\flat=-\mathsf h(X)B\,dr$ with $\mathsf h$ as in (0.1).
* (F3) The $(v,\phi)$ block of $g_K$ has determinant $-j^2\Delta p_0$.

### 1.2 The spectrum

$H_z$ is the Friedrichs operator; near $x=\pm1$ solutions of $H_zy=Es(s+1)y$ behave like $(1\mp x)^{\pm1}$, so eigenfunctions are $(1-x^2)$ times analytic functions, eigenvalues are simple, and $y_\ell$ has parity $(-1)^\ell$.

**Lemma 1.1.** *Let $z\in(z_*,3)$.*
*(a) $\gamma_\ell(z)>1$ for all $\ell\ge2$.*
*(b) There is a constant $C$, locally uniform in $z$, with $|(\gamma_\ell+\tfrac12)/\alpha-(\ell+\tfrac12)|\le C/\ell$ and $|\partial_z[(\gamma_\ell+\tfrac12)/\alpha]|\le C/\ell$. Moreover $\gamma_\ell$ and $\alpha$ are real-analytic functions of $z$.*
*(c) For fixed $\ell$, $\limsup_{z\to3}\gamma_\ell(z)\le(\sqrt{10}-1)/2<1.09$; and $\alpha(z)\to0$ as $z\to3$.*

*Proof.* (a) $V_z-2E=4-4q-2z+2qx^2+4(1+q)^2x^2/p_0$. If $z\le1$ then $q\ge0$ and $V_z-2E\ge4-4q-2z=\frac{12-6z+2z^2}{3+z}>0$. If $1\le z<3$ then $q\le0$, $2qx^2\ge2q$, and $V_z-2E\ge4-2q-2z=\frac{12-4z}{3+z}>0$. Hence $\nu_\ell>2=1\cdot2$.

(b) Use the strip coordinate $d\vartheta=\sqrt{E/p_0}\,dx$, $\vartheta(0)=0$, which maps $[-1,1]$ onto $[-\vartheta_0,\vartheta_0]$, $\vartheta_0=\sqrt E\,\mathsf K(-q)=\pi/(2\alpha)$; write $'=d/d\vartheta$, $d=\vartheta_0-\vartheta$, $P=\tfrac12\log p_0$. As a function of $d$, $x$ solves $x_{dd}=p_{0,x}/(2E)$, $x(0)=1$, $x_d(0)=0$, so $x$ is analytic and even in $d$, and

$$1-x=\frac{1+q}{2E}d^2+O(d^4),\qquad p_0=\frac{(1+q)^2}{E}d^2+O(d^4).\tag{1.3}$$

$H_zy=-E(y''+P'y')+V_zy$, so $y=p_0^{-1/4}v$ turns $H_zy=En(n+1)y$ into

$$v''+\big[(n+\tfrac12)^2-Q\big]v=0,\qquad Q=\frac{V_z}E-\frac{P'^2}4-\frac{\lambda B}{E}-\frac14 ,\tag{1.4}$$

where $P''=-1-P'^2-2\lambda B/E$ was used (proved in (2.5) below). Since $p_{0,x}^2=4x^2[(1+q)^2-4qp_0]$, explicitly

$$Q=\frac{4-4q-3\lambda}E-\frac14+\frac{15}4\,\frac{(1+q)^2x^2}{E\,p_0}.\tag{1.5}$$

In fact
$$Q=\frac54+\frac{15}4\,\wp(d),\qquad g_2=\frac43,\quad g_3=\frac8{27}\,\frac{(3+z^2)(z^4-36z^3-66z^2+108z+9)}{(z^2+6z-3)^3},\tag{1.6}$$
$\wp$ being the Weierstrass function with these invariants: $W=\frac4{15}(Q-\frac54)$ satisfies $W'^2=4W^3-\frac43W-g_3$ (`lame_exact.py`) and has a double pole at $d=0$. So (1.4) is the Lamé equation of index $\frac32$, and *the $\gamma_\ell$ are the numbers $\gamma>1$ for which*
$$v''=\Big[\tfrac{15}4\wp(d)-(\gamma^2+\gamma-1)\Big]v$$
*has a solution that is $O(d^{5/2})$ at $d=0$ and at the next pole $d=2\vartheta_0=\pi/\alpha$.* On $(z_*,3)$ $g_3$ decreases strictly from $+\infty$ to $-\frac8{27}$. (The proofs below use only (1.4) and (1.5). (1.6) is used in Remark 7.4 [not included]; (7.1) is the Fourier expansion of $\wp$.) $Q$ is even and meromorphic at $d=0$ with $Q=\frac{15}{4d^2}+O(1)$, and likewise at the other end. The model potential $Q_{ref}=\frac{15}4\alpha^2/\sin^2(\alpha d)$ on $(0,2\vartheta_0)=(0,\pi/\alpha)$ has Friedrichs eigenvalues $\alpha^2(\ell+\frac12)^2$, $\ell\ge2$ (Pöschl–Teller, $s(s-1)=\frac{15}4$, $s=\frac52$). $Q-Q_{ref}$ is bounded, so $|(\gamma_\ell+\frac12)^2-\alpha^2(\ell+\frac12)^2|\le C$, which gives the first claim. In the variable $\tau=\alpha d/\pi\in(0,1)$ the operator $(\pi/\alpha)^2(-\partial_d^2+Q)=-\partial_\tau^2+\frac{15}4\frac{\pi^2}{\sin^2\pi\tau}+W_z(\tau)$ depends on $z$ only through the bounded potential $W_z(\tau)$, which is analytic in $(z,\tau)$ up to the end points. Its simple eigenvalues $\Lambda_\ell=\pi^2((\gamma_\ell+\frac12)/\alpha)^2$ are therefore analytic in $z$ with $|\partial_z\Lambda_\ell|\le\sup|\partial_zW_z|$; divide by $2\pi\sqrt{\Lambda_\ell}$.

(c) As $z\to3$: $q,\lambda\to-1$, $E\to4$, $p_0\to(1-x^2)^2$, $V_z\to10-2x^2$. With $x=\tanh u$, $y=\cosh u\,f$, the limit form is $\frac14\int(1-x^2)^2y_x^2+(10-2x^2)y^2\,dx=\frac14\int f_u^2+9f^2\,du$ and $\int y^2dx=\int f^2du$. Its infimum on every subspace of finite codimension is $\frac94$; inserting $\ell-1$ orthonormal test functions in $C_c^\infty$ and letting $z\to3$ gives $\limsup\nu_\ell\le\frac94$. $\mathsf K(-q)\to\infty$ as $q\to-1$ gives $\alpha\to0$. $\square$

(Parts (a), (c) are also contained in [#5538], Theorem 2. (b) is a version of its Liouville bound that includes the $z$-derivative.)

## 2. The conformal gauge

### 2.1 Reduction of the field equation

**Proposition 2.1.** *Let $\rho,X>0$, $\kappa$, $A$ be $C^3$ functions of $(s,\vartheta)$ in a simply connected planar domain and*
$$g=-\frac{\rho^2}{X}dt^2+X(d\phi'-A\,dt)^2+e^{\kappa}(ds^2+d\vartheta^2).\tag{2.1}$$
*Put $\omega=\log\rho$, $\psi=\log X$; $\nabla,\Delta$ are flat. Then $\mathrm{Ric}(g)=\lambda g$ if and only if there is a function $Y$ with*
$$A_s=\rho X^{-2}Y_\vartheta,\qquad A_\vartheta=-\rho X^{-2}Y_s,\tag{2.2}$$
*such that*

$$\begin{aligned}
&\Delta\omega+|\nabla\omega|^2=-2\lambda e^\kappa,\\
&\Delta\psi+\nabla\omega\cdot\nabla\psi=-e^{-2\psi}|\nabla Y|^2-2\lambda e^\kappa,\\
&\Delta Y+\nabla\omega\cdot\nabla Y-2\nabla\psi\cdot\nabla Y=0,\\
&\Delta\kappa=\nabla\omega\cdot\nabla\psi-\tfrac12|\nabla\psi|^2+\tfrac12e^{-2\psi}|\nabla Y|^2,
\end{aligned}\tag{2.3}$$

*and $\mathcal C:=\partial^2\rho-\partial(\psi+\kappa)\,\partial\rho+\tfrac12\rho\big[(\partial\psi)^2+e^{-2\psi}(\partial Y)^2\big]=0$, where $\partial=\frac12(\partial_s-i\partial_\vartheta)$. Moreover (2.3) implies $\bar\partial\mathcal C=0$.*

*Proof.* With $\mathcal Y:=X^2\rho^{-2}|\nabla A|^2$ one has identically (`prove_conformal.py`: polynomial identities in the 23 independent 2-jet variables)

$$\begin{aligned}
&e^\kappa(R^t{}_t+R^{\phi'}{}_{\phi'})=-(\Delta\omega+|\nabla\omega|^2),\qquad e^\kappa R_{\phi'\phi'}/X=-\tfrac12(\Delta\psi+\nabla\omega\cdot\nabla\psi+\mathcal Y),\\
&R_{t\phi'}=\tfrac{\rho}{2Xe^\kappa}\nabla\!\cdot(X^2\rho^{-1}\nabla A)\ \ \text{where }A=0,\qquad R_{ss}+R_{\vartheta\vartheta}=-\big(\Delta\kappa+\Delta\omega+|\nabla\omega|^2-\nabla\omega\cdot\nabla\psi+\tfrac12|\nabla\psi|^2-\tfrac12\mathcal Y\big),\\
&\tfrac12(R_{ss}-R_{\vartheta\vartheta})=-2\rho^{-1}\mathrm{Re}\,\mathcal C,\qquad R_{s\vartheta}=2\rho^{-1}\mathrm{Im}\,\mathcal C .
\end{aligned}$$

$\nabla\cdot(X^2\rho^{-1}\nabla A)=0$ is the integrability condition for $Y$ in (2.2); the integrability condition of (2.2) for $A$ is the third equation of (2.3), and $\mathcal Y=e^{-2\psi}|\nabla Y|^2$, $(\partial Y)^2=-X^4\rho^{-2}(\partial A)^2$. For the last claim let $T=(\partial\psi)^2+e^{-2\psi}(\partial Y)^2$, $S=|\partial\psi|^2+e^{-2\psi}|\partial Y|^2$. (2.3) reads $\partial\bar\partial\rho=-\frac\lambda2\rho e^\kappa$ and, from the second and third equations, $\bar\partial T=-(\bar\partial\omega)T-(\partial\omega)S-\lambda e^\kappa\partial\psi$; from the second and fourth, $\partial\bar\partial(\psi+\kappa)=-\frac12S-\frac\lambda2e^\kappa$. Hence
$$\bar\partial\mathcal C=-\tfrac\lambda2e^\kappa(\partial\rho+\rho\,\partial\kappa)+\tfrac12(S+\lambda e^\kappa)\partial\rho+\tfrac\lambda2\rho e^\kappa\partial(\psi+\kappa)-\tfrac12S\,\partial\rho-\tfrac\lambda2\rho e^\kappa\partial\psi=0.\ \square$$

### 2.2 The near-horizon background and the perturbation equations

For $r>0$ put $r=e^s$, $t=v+\frac1{Er}$, $\phi'=\phi-\frac{k_0}E\log r$. Then (1.1) takes the form (2.1) on the strip $\{(s,\vartheta):|\vartheta|<\vartheta_0\}$ with

$$\rho_0=j\sqrt{Ep_0}\,e^s,\quad X_0=\frac{j^2p_0}B,\quad A_0=k_0e^s,\quad e^{\kappa_0}=\frac BE,\quad Y_0'=e^{\psi_0}\Theta,\quad \Theta:=\frac{2w}B\sqrt{\frac{p_0}E}.\tag{2.4}$$

(Indeed $2B\,dv\,dr-EBr^2dv^2=-EBr^2dt^2+\frac{B}{Er^2}dr^2$ and $d\phi-k_0r\,dv=d\phi'-k_0r\,dt$.) With $P=\frac12\log p_0$, $\beta=\log B$, $\eta=2\lambda/E$ and $'=\partial_\vartheta$, one has $\psi_0'=2P'-\beta'$, $\Theta'=(P'-\beta')\Theta$, and (2.3) for the background says

$$P''=-1-P'^2-\eta B,\qquad \psi_0''=-\Theta^2-\eta B-P'\psi_0',\qquad \beta''=P'\psi_0'-\tfrac12\psi_0'^2+\tfrac12\Theta^2.\tag{2.5}$$

At the equator $\vartheta=0$: $P'=\beta'=\psi_0'=0$, $B=1$, $P''=-1-\eta$, $\beta''=2+\eta$, $\Theta_0^2:=\Theta(0)^2=4z/E=2(2+\eta)$. Near the axis $d=\vartheta_0-\vartheta\to0$, by (1.3), $P$ is $\log d$ plus an even analytic function of $d$, $B$ is even analytic, and $\Theta=\tau_1d+O(d^3)$ is odd analytic with $\tau_1=\frac{2w(1+q)}{E(1+z)}$.

Write a nearby solution as

$$\omega=\omega_0+a,\quad\psi=\psi_0+b+2a,\quad\kappa=\kappa_0+b+c,\quad Y=Y_0+e^{\psi_0}h,\qquad U:=(a,b,c,h).\tag{2.6}$$

Let $\psi_1=b+2a$, $\kappa_1=b+c$, $\mathsf v=(h_s,\,h'+\psi_0'h)$, $\mathsf V=\Theta\mathsf v_\vartheta-\Theta^2\psi_1$, $W=\psi_0''-\psi_0'^2+P'\psi_0'=-\Theta^2-\eta B-\psi_0'^2$,

$$\epsilon=e^{\kappa_1}-1-\kappa_1,\qquad \mathsf Q=|\mathsf v|^2+(e^{-2\psi_1}-1+2\psi_1)\Theta^2+(e^{-2\psi_1}-1)(2\Theta\mathsf v_\vartheta+|\mathsf v|^2).$$

Then (2.3) is *equivalent* to

$$\begin{aligned}
a''+2P'a'+a_{ss}+2a_s&=-\eta B(b+c)-|\nabla a|^2-\eta B\epsilon,\\
b''+P'b'+b_{ss}+b_s&=2a_s+\beta'a'-2\mathsf V+\eta B(b+c)-\nabla a\cdot\nabla b-\mathsf Q+\eta B\epsilon,\\
c''+c_{ss}&=2b_s+\beta'b'+3\mathsf V-\eta B(b+c)-\tfrac12|\nabla b|^2+\tfrac32\mathsf Q-\eta B\epsilon,\\
h''+P'h'+h_{ss}+h_s+Wh&=\Theta(2b'+3a')+(2\nabla b+3\nabla a)\cdot\mathsf v .
\end{aligned}\tag{2.7}$$

*Derivation.* $\nabla\omega_0=(1,P')$ gives the first line. $e^{-2\psi}|\nabla Y|^2=e^{-2\psi_1}\big[h_s^2+(\Theta+\mathsf v_\vartheta)^2\big]=\Theta^2+2\mathsf V+\mathsf Q$; the second line is (equation for $\psi_1$) $-2\,\times$ (equation for $a$), using $2P'-\psi_0'=\beta'$. The equation for $\kappa_1$ is $\Delta\kappa_1=b_s+2a_s+(P'-\psi_0')b'+(2P'-\psi_0')a'-\nabla a\cdot\nabla b-\frac12|\nabla b|^2+\mathsf V+\frac12\mathsf Q$; subtracting the second line gives the third. The fourth is the $Y$-equation divided by $e^{\psi_0}$. $\square$

The point of the variables $(a,b,c,h)$ is that the *singular* parts at the axis decouple: with $P'=-\frac1d+O(d)$, the four operators on the left are, up to regular terms, the radial Laplacians in dimensions $3,2,1$ and the Bessel operator of order $2$, and all couplings on the right have bounded coefficients.

### 2.3 Axis, equator, and the constraint

*Axis-regular at $\vartheta=\vartheta_0$* means: $a,b,c$ and $h/d^2$ are of class $C^2$ in $(s,d)$ near $d=0$ and even in $d$, and $c=2a$ at $d=0$. (The last condition is the absence of a conical singularity: $X/X_0$ and $e^{\kappa}/e^{\kappa_0}$ agree on the axis.) Let $\mathscr R$ be the reflection $(\mathscr RU)(s,\vartheta)=(a,b,c,-h)(s,-\vartheta)$. As $P',\beta',\psi_0'$ are odd and $\Theta,B,W$ even in $\vartheta$, $\mathscr R$ maps solutions of (2.7) to solutions. $U$ is *axis-regular at $\vartheta=-\vartheta_0$* if $\mathscr RU$ is axis-regular at $\vartheta_0$.

**Lemma 2.2.** *Let $U$ be a solution of (2.7), analytic for $s<s_1$, $0\le\vartheta<\vartheta_0$, axis-regular at $\vartheta=\vartheta_0$. Then $\mathcal C\equiv0$. The same holds order by order: if a formal series $U=\sum_{k\ge1}e^{k\sigma s}U_k(\vartheta)$, $\sigma>0$, with analytic, axis-regular coefficients solves (2.7) up to and including the order $e^{K\sigma s}$, then $e^{-s}\mathcal C$ vanishes up to and including this order.*

*Proof.* Near $d=0$ write $\rho=\rho_1(s)d+O(d^3)$, $\psi=2\log d+u(s)+O(d^2)$, $\kappa=k(s)+O(d^2)$; $\partial=\frac12(\partial_s+i\partial_d)$. Then $\partial^2\rho=\frac i2\rho_1'+O(d)$, $\partial\rho=\frac i2\rho_1+\frac12\rho_1'd+O(d^2)$, $\partial(\psi+\kappa)=\frac12(u'+k')+\frac id+O(d)$, $(\partial\psi)^2=-\frac1{d^2}+\frac{iu'}d+O(1)$, $e^{-2\psi}(\partial Y)^2=O(d^2)$, so
$$\mathcal C=\tfrac i2\rho_1'-\big[-\tfrac{\rho_1}{2d}+\tfrac i2\rho_1'+\tfrac i4\rho_1(u'+k')\big]+\big[-\tfrac{\rho_1}{2d}+\tfrac i2\rho_1u'\big]+O(d)=\tfrac i4\rho_1(u'-k')+O(d),$$
and $u'-k'=\partial_s(\psi_1-\kappa_1)|_{d=0}=\partial_s(2a-c)|_{d=0}=0$. $\mathcal C$ is holomorphic in $s+i\vartheta$ by Proposition 2.1 and has boundary value $0$ on the line $\vartheta=\vartheta_0$, so $\mathcal C\equiv0$. For formal series the same computation shows, for $k\le K$, that the coefficient of $e^{(1+k\sigma)s}$ in $\mathcal C$ is a constant multiple of $e^{i(1+k\sigma)\vartheta}$ and vanishes at $\vartheta=\vartheta_0$; so it is zero. $\square$

**Lemma 2.3 (Kerr–(A)dS in this gauge).** *For $\hat r>1$ let $e^{s}=(\hat r-1)(1+O(\hat r-1))$ be defined by $ds=\sqrt{E/\Delta}\,d\hat r$, and*
$$dt=dv-\frac{\hat r^2+z}{(1+z)\Delta}d\hat r,\qquad d\phi'=d\phi-\frac{w(\hat r^2-1)}{j\Delta}d\hat r.\tag{2.8}$$
*Then $g_K$ has the form (2.1) with $\rho^2=j^2\Delta p_0$, $e^\kappa=\varrho^2/E$, $X=g_{\phi\phi}$, $A=-g_{v\phi}/X$. In terms of (2.6) it is $U^K(e^s,x)$ with $U^K$ analytic near $\{0\}\times[-1,1]$, $U^K=0$ at $e^s=0$; it is axis-regular, $a,b,c$ are even and $h$ is odd in $x$. Its first-order coefficients are*
$$a_1=-\tfrac{2\eta}3,\quad b_1=\tfrac4{1+z}-\tfrac2B+\tfrac{4\eta}3,\quad c_1=\tfrac4B-\tfrac4{1+z}-\tfrac{4\eta}3,\quad h_1=-\frac{4w^3x(1-x^2)}{(3+z)B(1+qx^2)} .$$

*Proof.* Complete the square: $-\frac\Delta{\varrho^2}\varpi^2+2\varpi d\hat r=-\frac\Delta{\varrho^2}\big(\varpi-\frac{\varrho^2}\Delta d\hat r\big)^2+\frac{\varrho^2}\Delta d\hat r^2$. The substitution (2.8) turns $\varpi-\frac{\varrho^2}\Delta d\hat r$ and $\frac{j(\hat r^2+z)}{1+z}d\phi-w(\hat r^2-1)dv$ into the same expressions in $dt,d\phi'$ without $d\hat r$, because $B(\hat r^2+z)+z(1-x^2)(\hat r^2-1)=(1+z)\varrho^2$. The orbit-space metric is $\frac{\varrho^2}Eds^2+\frac{\varrho^2}{p_0}dx^2=\frac{\varrho^2}E(ds^2+d\vartheta^2)$; the determinant is (F3). $\Delta=E(\hat r-1)^2\cdot$(analytic, $=1$ at $\hat r=1$), so $e^s$ is an analytic coordinate at $\hat r=1$, and $\rho/\rho_0$, $X/X_0$, $e^{\kappa-\kappa_0}$ are analytic in $(e^s,x)$ and equal $1$ at $e^s=0$. $Y_s=-X^2\rho^{-1}A_\vartheta=O(e^s)$ is analytic in $(e^s,x)$ and $O(d^4)$ at the axis, and $Y_\vartheta=X^2\rho^{-1}A_s\to Y_0'$ as $s\to-\infty$; so $h=e^{-\psi_0}\int_{-\infty}^sY_sds$ has the stated properties. $c=2a$ on the axis because the metric is regular there. The first-order coefficients are verified in `check_kerr_form.py`. $\square$

## 3. Linear theory at weight $n$

### 3.1 The homogeneous problem

Insert $U=e^{ns}(a,b,c,h)(\vartheta)$ in the linear part of (2.7), with sources $F=(F_a,F_b,F_c,F_h)$:

$$\begin{aligned}
a''+2P'a'+(n^2+2n)a&=-\eta B(b+c)+F_a,\\
b''+P'b'+(n^2+n)b&=2na+\beta'a'-2\mathsf V+\eta B(b+c)+F_b,\\
c''+n^2c&=2nb+\beta'b'+3\mathsf V-\eta B(b+c)+F_c,\\
h''+P'h'+(n^2+n+W)h&=\Theta(2b'+3a')+F_h,\qquad \mathsf V=\Theta(h'+\psi_0'h)-\Theta^2(b+2a).
\end{aligned}\tag{3.1}$$

The class of solutions considered is $\mathfrak C$: axis-regular at $d=0$ (i.e. at $\vartheta=\vartheta_0$), in particular $c_0=2a_0$, where $a=a_0+O(d^2)$, $b=b_0+O(d^2)$, $c=c_0+O(d^2)$, $h=h_2d^2+O(d^4)$. The equations have exponents $\{0,-1\},\{0,0\},\{0,1\},\{2,-2\}$ at $d=0$, so solutions of (3.1) that are even in the above sense form, for $F=0$, the four-dimensional space with coordinates $(a_0,b_0,c_0,h_2)$; $\mathfrak C$ is its three-dimensional subspace $c_0=2a_0$.

The linearisation of $4\mathcal C/\rho_0$ at weight $n$ is $e^{ns}(R+iI)$ with (use $2\partial f=nf-if'$ and (3.1))

$$\begin{aligned}
R&=2n(n+1)a-n(2b+c)+\eta B(b+c)+P'c'+\beta'(b'+2a')-\mathsf V,\\
\tfrac12I&=b'+\tfrac12c'-n\big[a'+P'a-\tfrac12P'c-\tfrac12\beta'(b+2a)+\tfrac12\Theta h\big].
\end{aligned}\tag{3.2}$$

As in Lemma 2.2, for $F=0$ and $U\in\mathfrak C$ the function $\sqrt{p_0}\,(R+iI)e^{(n+1)s}$ is holomorphic and vanishes on the axis, so

$$R=0\ \ (\mathrm{CR}),\qquad I=0\ \ (\mathrm{CI}).\tag{3.3}$$

(That (3.1) propagates (3.3) is also checked directly in `prove_master.py iii`.)

### 3.2 The master variable

**Proposition 3.1.** *Let $n>1$, $F=0$, $U\in\mathfrak C$, $G=b+\frac12c$ and*
$$\mathsf S_1=n(n-1)(a-\tfrac12c)-G''-(\beta'-P')G',\quad \mathsf S_2=n(n-1)h+\Theta G',\quad y=\frac{e^{-2i\theta}(\mathsf S_1+i\mathsf S_2)}{n(n-1)},\quad\theta=\arctan(wx).\tag{3.4}$$
*(a) $H_zy=En(n+1)y$, and $y$ is regular ($O(d^2)$) at the axis.*
*(b) Let $\delta\mathrm R$ be the first variation of the Riemann tensor (indices down) of (2.1) in the direction $e^{ns}U$ at $g_{NH}$, $\mathsf l=\partial_r+\frac1{Er^2}\partial_t+\frac{k_0}{Er}\partial_{\phi'}$ (a repeated principal null direction of $g_{NH}$) and $e_1=\sqrt{p_0/B}\,\partial_x$, $e_2=(j\sqrt{p_0/B})^{-1}\partial_{\phi'}$. Then*
$$\delta\mathrm R(\mathsf l,e_1,\mathsf l,e_1)-\delta\mathrm R(\mathsf l,e_2,\mathsf l,e_2)+2i\,\delta\mathrm R(\mathsf l,e_1,\mathsf l,e_2)=r^{n-2}(\mathsf S_1+i\mathsf S_2)=n(n-1)\,r^{n-2}e^{2i\theta}y .$$

*Proof.* Both statements are identities between linear forms in the $2$-jet of $U$ with coefficients in $\mathbb Q(w,x,n)$, modulo (3.1) and (3.3). They are proved by exact computation in that field in `prove_master.py` (parts ii and i). For regularity in (a): $\mathsf S_1,\mathsf S_2,\theta$ are smooth even functions of $d$, and the exponents of $H_zy=En(n+1)y$ at $d=0$ are $\pm2$. $\square$

Let $Y_n$ be the real solution of $H_zY_n=En(n+1)Y_n$ with $Y_n=d^2+O(d^4)$ at $\vartheta=\vartheta_0$. By parity, $Y_n(0)=0$ iff $n=\gamma_\ell$ with $\ell$ odd, and $Y_n'(0)=0$ iff $n=\gamma_\ell$ with $\ell$ even. By Proposition 3.1, $y=\mathsf aY_n$ for a constant $\mathsf a\in\mathbb C$. Put $\theta_1=\arctan w$.

**Lemma 3.2 (axis and equator maps).** *For $U\in\mathfrak C$, $F=0$, $n>1$:*
$$e^{2i\theta_1}\mathsf a=-\tfrac{n+2}8\big[2a_0+(n+1)b_0\big]+i\big[h_2+\tau_1(a_0+\tfrac12b_0)\big].\tag{3.5}$$
*The following holds for every solution $U$ of (3.1) with $F=0$, $n>1$, that satisfies (3.3) at $\vartheta=0$, for instance if $U\in\mathfrak C$ or $\mathscr RU\in\mathfrak C$, or for sums of such solutions; $y$ is defined by (3.4).*
$$\mathrm{Im}\,y(0)=h+\frac{\Theta_0(b'+\frac12c')}{n(n-1)},\qquad \mathrm{Re}\,y'(0)=\frac{(n^2+n-2-\eta)\,b'+\frac12(2n-2-\eta)\,c'}{n(n-1)}\qquad(\text{values at }\vartheta=0).\tag{3.6}$$
*The kernel of the map $(b',c',h)\mapsto(\mathrm{Im}\,y(0),\mathrm{Re}\,y'(0))$ is spanned by $N_n:=(2n-2-\eta,\ -2(n^2+n-2-\eta),\ \Theta_0)$. Moreover $b',c',a'$ at $\vartheta=0$ are recovered from $(\kappa_1',\psi_1',h)$ by*
$$b'=\frac{\psi_1'-\kappa_1'/n+\Theta_0h}{1+1/n},\qquad c'=\kappa_1'-b',\qquad a'=\tfrac1n(b'+\tfrac12c')-\tfrac12\Theta_0h.\tag{3.7}$$
*For the other half of the Cauchy data at $\vartheta=0$,*
$$\mathrm{Re}\,y(0)=\psi_1,\qquad\mathrm{Im}\,y'(0)=h'-\tfrac12\Theta_0(\kappa_1+3\psi_1);\tag{3.6$'$}$$
*the kernel of $(\kappa_1,\psi_1,h')\mapsto(\mathrm{Re}\,y(0),\mathrm{Im}\,y'(0))$ is spanned by $N^-:=(2,0,\Theta_0)$, and*
$$a=\frac{(n-\Theta_0^2)\psi_1+(n-\eta)\kappa_1+\Theta_0h'}{2n(n+2)},\qquad b=\psi_1-2a,\qquad c=\kappa_1-b\qquad(\text{at }\vartheta=0).\tag{3.7$'$}$$

*Proof.* (3.5), (3.6): insert the Taylor expansions of $U$ at $d=0$ (two orders of the recursion from (3.1)) and at $\vartheta=0$ (where $P'=\beta'=\psi_0'=0$ and (CI) reads $b'+\frac12c'=n(a'+\frac12\Theta_0h)$) in (3.4); the algebra is in `axis_equator.py`. For the kernel: $\Theta_0+\Theta_0\frac{(2n-2-\eta)-(n^2+n-2-\eta)}{n(n-1)}=0$, and the second component vanishes trivially. (3.7) follows from (CI) and $\psi_1'=b'+2a'$, $\kappa_1'=b'+c'$. At $\vartheta=0$ (CR) reads $2n(n+2)a=(n-\Theta_0^2)\psi_1+(n-\eta)\kappa_1+\Theta_0h'$, which is (3.7$'$); if this and (3.1) are inserted in (3.4) and in the derivative of (3.4) (with $\theta'(0)=\frac12\Theta_0$), everything except (3.6$'$) cancels (`axis_equator.py`). $\square$

### 3.3 The gauge solution

If $f$ is holomorphic, $\zeta=s+i\vartheta$, pulling (2.4) back by $\zeta\mapsto\zeta+\epsilon' f(\zeta)$ gives solutions of (2.3) with $\mathcal C=0$. Taking $f=e^{n(\zeta-i\vartheta_0)}$ and differentiating at $\epsilon'=0$ gives the homogeneous solution $U^{g}_n$ (weight $n$)

$$a=\xi_1+\xi_2P',\quad \psi_1=\xi_2\psi_0',\quad\kappa_1=\xi_2\beta'+2n\xi_1,\quad h=\xi_2\Theta,\qquad\xi_1=\cos nd,\ \ \xi_2=-\sin nd .\tag{3.8}$$

It lies in $\mathfrak C$, with $a_0=n+1$, $b_0=-2$, $h_2=-n\tau_1$; so $\mathsf a=0$ by (3.5), and by (3.5) the solutions in $\mathfrak C$ with $\mathsf a=0$ are exactly the real multiples of $U^g_n$. At the equator

$$(b',c',h)(U^g_n)=-\sin(n\vartheta_0)\,N_n,\qquad\kappa_1'(U_n^g)=(2n^2-2-\eta)\sin(n\vartheta_0).\tag{3.9}$$

$$(\kappa_1,\psi_1,h')(U^g_n)=n\cos(n\vartheta_0)\,N^- .\tag{3.9$'$}$$

($h=-\Theta_0\sin n\vartheta_0$, $\kappa_1'=\xi_2\beta''+2n\xi_1'$ and (3.9$'$) are immediate from (3.8), and by Lemma 3.2 $(b',c',h)$ is a multiple of $N_n$.) Note $\sin(n\vartheta_0)=0$ iff $n\in2\alpha\mathbb N$, and $\cos(n\vartheta_0)=0$ iff $n\in\alpha(2\mathbb N-1)$.

**Corollary 3.3 (the whole strip).** *Let $n>1$, $n\notin\alpha\mathbb N$. If $n\notin\{\gamma_\ell\}$, then $U=0$ is the only solution of (3.1) with $F=0$ on $|\vartheta|<\vartheta_0$ that is axis-regular at both axes. If $n=\gamma_\ell$, then for every $\varepsilon\in\mathbb C$ there is exactly one such solution with $y=\varepsilon y_\ell$. It is denoted by $U^{res}_\ell[\varepsilon]$, and there are no others.*

*Proof.* Let $U$ be such a solution. From (3.4), the master variable of $\mathscr RU$ is the complex conjugate of $y(-\vartheta)$. So $y$ is regular at both axes, hence $y=0$ or, if $n=\gamma_\ell$, $y=\varepsilon y_\ell$. If $y=0$, then $U=\mu U^g_n$. By (3.8) $U_n^g$ is regular at $\vartheta=-\vartheta_0$, where $P'$ has a pole, only if $\sin(2n\vartheta_0)=0$, i.e. $n\in\alpha\mathbb N$. So $\mu=0$. This proves the first claim and the uniqueness in the second. For the existence let $n=\gamma_\ell$. By (3.5) there are solutions $U_*$ and $U_{**}$, axis-regular at $\vartheta_0$ and $-\vartheta_0$, respectively, with $y=\varepsilon y_\ell$. For $U_*-U_{**}$, which satisfies (3.3) at $\vartheta=0$, we have $y=0$. So its Cauchy data at $\vartheta=0$ satisfy $(b',c',h)\in\mathbb RN_n$ and $(\kappa_1,\psi_1,h')\in\mathbb RN^-$ by Lemma 3.2, and $a',a$ are given by (3.7), (3.7$'$). By (3.9), (3.9$'$) (note that $\mathscr R$ changes the sign of $b',c',h$ and not that of $\kappa_1,\psi_1,h'$) the same is true for all combinations of $U^g_n$ and $\mathscr RU^g_n$, and since $\sin n\vartheta_0\cos n\vartheta_0\ne0$ all such data occur. Hence $U_*-U_{**}=\mu_1U_n^g+\mu_2\mathscr RU_n^g$, and $U_*-\mu_1U_n^g=U_{**}+\mu_2\mathscr RU^g_n$ is axis-regular at both axes. $\square$

This is the statement that the only small divisors are $\mathrm{dist}(n,\{\gamma_\ell\})$ (true resonances) and $\mathrm{dist}(n,\alpha\mathbb N)$ (the residual conformal freedom). As $\mathscr RU^{res}_\ell[\varepsilon]=U^{res}_\ell[(-1)^\ell\bar\varepsilon]$, the resonant solution is symmetric under the reflection of the sphere if and only if $\varepsilon$ is real ($\ell$ even) or imaginary ($\ell$ odd).

### 3.4 Uniform estimates

Constants $C,c>0$ below depend only on $z$ (and on a lower bound $n\geq n_{min}>1$ where stated). For weight $n\ge1$ put

$$m_n(d)=\min(1,nd),\qquad w_n(d)=(d+\tfrac1n)^{1/2},$$

$$\|U\|_n=\sup_{0<d\le\vartheta_0}\Big\{w_n\Big[\frac{|a_d|+|b_d|+|h_d|}{m_n}+n(|a|+|b|)+\frac{n|h|}{m_n^2}\Big]+\frac{|c_d|}{m_n}+n|c|\Big\}=:\sup_d\mathcal N(d),$$

$$\langle F\rangle_n=\int_0^{\vartheta_0}\big[d^{1/2}(|F_a|+|F_b|+|F_h|)+|F_c|\big]dd+\sup_{d\le1/n}\Big[n^{-3/2}\Big(|F_a|+|F_b|+\frac{|F_h|}{(nd)^2}\Big)+\frac{|F_c|}n\Big].$$

Letting $d\to0$: $n|c_0|+n^{1/2}(|a_0|+|b_0|+n^{-2}|h_2|)=:\mathcal D_n(U)\le\|U\|_n$.

**Lemma 3.4 (evolution from the axis).** *Every solution of (3.1) that is even at $d=0$ in the sense of §3.1 (with any $c_0$, not necessarily $2a_0$) satisfies $\|U\|_n\le C(\mathcal D_n(U)+\langle F\rangle_n)$ for all $n\ge1$.*

*Proof.* Inner region $nd\le1$. Put $\tau=nd$ and $\bar a=n^{1/2}a$, $\bar b=n^{1/2}b$, $\bar c=nc$, $\bar h=n^{1/2}h/\tau^2$. Then $\mathcal N\le C\sum(|\bar u|+|\bar u_\tau|/\tau)$, the sum being over $\bar u\in\{\bar a,\bar b,\bar c,\bar h\}$, and (3.1) becomes $\bar u_{\tau\tau}+\frac{N_u}{\tau}\bar u_\tau=f_u$ with $N_u=2,1,0,5$. Uniformly in $n\geq1$,
$$|f_a|,|f_b|,|f_c|\le C\Big(\sum_{u}|\bar u|+\tau^2\sum_{u}\frac{|\bar u_\tau|}\tau+\mathcal F\Big),\qquad|f_h|\le\text{the same}+\frac C{n^2}\,\frac{|\bar a_\tau|+|\bar b_\tau|}\tau ,$$
where $\mathcal F\le\langle F\rangle_n$ is the supremum term. For instance $P_d/n=\frac1\tau+O(\tau/n^2)$; $\beta_da_d$ in the $b$-equation contributes $O(\frac\tau{n^2})\bar a_\tau$; $\mathsf V=O(\frac\tau n\cdot n^{1/2}\tau)(|\bar h|+\tau|\bar h_\tau|)+\dots$; $2nb$ in the $c$-equation becomes $2n^{-1/2}\bar b$; $h_{dd}+P_dh_d-\frac4{d^2}h=n^{3/2}\tau^2(\bar h_{\tau\tau}+\frac5\tau\bar h_\tau+\dots)$, and $\Theta(2b_d+3a_d)=O(\frac\tau n)\,n^{1/2}(|\bar b_\tau|+|\bar a_\tau|)$, divided by $n^{3/2}\tau^2$, gives the last term. Since $\bar u_\tau/\tau=\tau^{-N_u-1}\int_0^\tau\tau'^{N_u}f_ud\tau'$, we have $|\bar u_\tau/\tau|\le\sup_{(0,\tau]}|f_u|$. Use this first for $a,b,c$ and insert the result in the bound for $f_h$: the supremum $D(\tau)$ of $\sum|\bar u_\tau/\tau|$ over $(0,\tau]$ obeys $D\le C(V+\tau^2D+\mathcal F)$ with $V(\tau)=\sup_{(0,\tau]}\sum|\bar u|\le V(0)+\int_0^\tau\tau'D\,d\tau'$ and $V(0)\le C\mathcal D_n$. Gronwall on $[0,\tau_0]$ with $C\tau_0^2\le\frac12$, and then on the regular interval $[\tau_0,1]$, gives $\mathcal N\le C(\mathcal D_n+\langle F\rangle_n)$ for $nd\le1$.

Outer region $nd\ge1$. For $f\in\{a,b,h\}$ let $v=\sqrt d\,f$, $\mathcal E_f=(v_d^2+n^2v^2)^{1/2}$, and $\mathcal E_c=(c_d^2+n^2c^2)^{1/2}$; $\mathcal N$ is comparable to $\mathcal E:=\mathcal E_a+\mathcal E_b+\mathcal E_h+\mathcal E_c$. If $f_{dd}+(\frac Nd+O(d))f_d+(n^2+O(n)+O(d^{-2}))f=R_f$ with $N\in\{1,2\}$, then $v_{dd}+\frac{N-1}dv_d+n^2v=\sqrt dR_f+O(d)v_d+O(n+d^{-2})v$, and since $-\frac{N-1}dv_d^2\le0$,
$$\partial_d\mathcal E_f\le\sqrt d|R_f|+C\Big(1+\frac1{nd^2}\Big)\mathcal E_f,\qquad \partial_d\mathcal E_c\le|R_c|.$$
The couplings are bounded by the energy: $\sqrt d|R_a|,\sqrt d|R_b|,\sqrt d|R_h|\le C\mathcal E+\sqrt d|F_\cdot|$ (note $\sqrt d\,2n|a|\le2\mathcal E$, $\sqrt d|\beta_da_d|\le C\mathcal E$, $\sqrt d|\mathsf V|\le C\mathcal E$), and $|R_c|\le C(1+d^{-1/2})\mathcal E+|F_c|$ because $|2nb|\le2d^{-1/2}\mathcal E_b$. As $\int_{1/n}^{\vartheta_0}(1+d^{-1/2}+\frac1{nd^2})dd\le C$ uniformly in $n$, Gronwall gives $\mathcal E(d)\le C(\mathcal E(1/n)+\langle F\rangle_n)$. $\square$

**Lemma 3.5 (lower bounds at the equator).** *Let $\delta_1(n)=\min(1,\mathrm{dist}(n,\{\gamma_\ell\}_{\ell\ge2}))$. For $n\ge1$*
$$|Y_n(0)|\ge c\,n^{-5/2}\delta_1(n),\qquad|Y_n'(0)|\ge c\,n^{-3/2}\delta_1(n).$$

*Proof.* Let $v=p_0^{1/4}Y_n$, $m=n+\frac12$: $v_{dd}+(m^2-Q)v=0$ by (1.4). Prüfer variables $v=R\sin\varphi$, $v_d=mR\cos\varphi$ give
$$\varphi_d=m-\frac Qm\sin^2\varphi,\qquad(\log R)_d=\frac Q{2m}\sin2\varphi .$$
Since $Q=\frac{15}{4d^2}+O(1)$, $\int_{1/m}^{\vartheta_0}\frac{|Q|}{2m}dd\le C$, so $R$ varies by a bounded factor on $[1/m,\vartheta_0]$. For $m\to\infty$, $m^{5/2}v(\tau/m)$ converges uniformly on $\tau\in[0,1]$ to a positive multiple of $\sqrt\tau J_2(\tau)$, and $J_2(1)>0$; hence $R\ge cm^{-5/2}$ on $[1/m,\vartheta_0]$ for large $m$, and for $m$ in a bounded range by continuity ($R>0$ because $v\not\equiv0$). Next, from $(v_dv_m-vv_{dm})_d=2mv^2$ ($v_m=\partial_mv$) one gets
$$\partial_m\varphi(\vartheta_0)=\frac{2m^2\int_0^{\vartheta_0}v^2dd+vv_d}{m^2R^2}\Big|_{d=\vartheta_0}.$$
For large $m$ this lies between two positive constants: $\int v^2\ge cR(\vartheta_0)^2$ because $R$ is comparable to $R(\vartheta_0)$ and $\varphi_d\in[\frac m2,2m]$ on $[C/m,\vartheta_0]$, while $|vv_d|\le\frac1{2}mR^2$. In a bounded range of $m$, $\partial_m\varphi(\vartheta_0)>0$ at every zero of $\sin2\varphi(\vartheta_0)$ (there $vv_d=0$), so these zeros are simple. The zeros of $\sin\varphi(\vartheta_0;m)$, resp. $\cos\varphi(\vartheta_0;m)$, are exactly $m=\gamma_\ell+\frac12$ with $\ell$ odd, resp. even. Therefore $|\sin\varphi(\vartheta_0)|$ and $|\cos\varphi(\vartheta_0)|$ are $\ge c\,\delta_1(n)$. Finally $Y_n(0)=v(\vartheta_0)=R\sin\varphi$ and $|Y_n'(0)|=mR|\cos\varphi|$, because $p_0=1$, $P'=0$ at the equator. $\square$

**Proposition 3.6 (matching).** *Let $n\ge n_{min}>1$, $n\notin\{\gamma_\ell\}\cup\alpha\mathbb N$, $\delta_2(n)=\min(1,\mathrm{dist}(n,\alpha\mathbb N))$.*

*(a) For every $\mathbf m\in\mathbb R^3$ there is a unique $U\in\mathfrak C$ solving (3.1) with $F=0$ and $(\kappa_1',\psi_1',nh)=\mathbf m$ at $\vartheta=0$, and a unique one with $(n\kappa_1,n\psi_1,h')=\mathbf m$ at $\vartheta=0$. In both cases*
$$\|U\|_n\le\frac{C|\mathbf m|}{\delta_1(n)\,\delta_2(n)} .$$

*(b) Let $U^+$ and $U^-$ be solutions of (3.1) on $|\vartheta|<\vartheta_0$ with the same $F$, axis-regular at $\vartheta_0$ and at $-\vartheta_0$, respectively, such that the Cauchy data of $U^+-U^-$ at $\vartheta=0$ satisfy (3.3). There is exactly one solution $U$ of (3.1) on $|\vartheta|<\vartheta_0$ that is axis-regular at both axes, and*
$$\|U\|_n\le\frac{C}{\delta_1(n)\delta_2(n)}\big(\|U^+\|_n+\|\mathscr RU^-\|_n\big),\qquad\|\mathscr RU\|_n\le\text{the same}.$$

*Proof.* (a) *First case.* If $\mathbf m=0$, then $b'=c'=a'=0$ by (3.7), so $\mathrm{Im}(\mathsf a)Y_n(0)=0$ and $\mathrm{Re}(\mathsf a)Y_n'(0)=0$ by (3.6), hence $\mathsf a=0$, $U=\mu U_n^g$ and $\mu\sin n\vartheta_0=0$. This proves uniqueness. By (3.7) the target values satisfy $|b'|,|c'|\le C|\mathbf m|$, $|h|\le|\mathbf m|/n$. By (3.6) the corresponding $\mathrm{Im}\,y(0)$, $\mathrm{Re}\,y'(0)$ are bounded by $C|\mathbf m|/n$ and $C|\mathbf m|$. Put $\mathrm{Im}\,\mathsf a=\mathrm{Im}\,y(0)/Y_n(0)$, $\mathrm{Re}\,\mathsf a=\mathrm{Re}\,y'(0)/Y_n'(0)$; by Lemma 3.5, $|\mathsf a|\le Cn^{3/2}|\mathbf m|/\delta_1$. Let $U_*\in\mathfrak C$ have $a_0=0$ and this $\mathsf a$: by (3.5), $|b_0|\le Cn^{-2}|\mathsf a|$, $|h_2|\le C|\mathsf a|$, so $\mathcal D_n(U_*)\le Cn^{-3/2}|\mathsf a|$ and $\|U_*\|_n\le C|\mathbf m|/\delta_1$ by Lemma 3.4. The equator values $(b',c',h)$ of $U_*$ and the target differ by $\mu N_n$; comparing $\kappa_1'$, resp. (for $n$ in a bounded set, where $|2n^2-2-\eta|$ may be small) $h$, whose component in $N_n$ is $\Theta_0\ne0$, gives $|\mu|\le Cn^{-2}|\mathbf m|/\delta_1$. So $U=U_*-\frac\mu{\sin n\vartheta_0}U^g_n$ has the required values, and the claim follows from $|\sin n\vartheta_0|\ge c\,\delta_2(n)$ and $\|U_n^g\|_n\le Cn^2$. The last bound follows from (3.8): $|a|,|b|\le C\min(n,1/d)$, $|a_d|,|b_d|\le C\min(n^3d,\ n+n/d+d^{-2})$, $|c|\le Cn$, $|c_d|\le C\min(n^3d,n^2)$, $|h|\le C\min(nd^2,d)$, $|h_d|\le C\min(nd,1+nd)$.

*Second case.* The proof is the same with (3.6$'$), (3.7$'$), (3.9$'$) in place of (3.6), (3.7), (3.9). By (3.6$'$), $|\mathrm{Re}\,y(0)|\le|\mathbf m|/n$ and $|\mathrm{Im}\,y'(0)|\le C|\mathbf m|$. Put $\mathrm{Re}\,\mathsf a=\mathrm{Re}\,y(0)/Y_n(0)$, $\mathrm{Im}\,\mathsf a=\mathrm{Im}\,y'(0)/Y_n'(0)$. Again $|\mathsf a|\le Cn^{3/2}|\mathbf m|/\delta_1$, and there is $U_*\in\mathfrak C$ with this $\mathsf a$ and $\|U_*\|_n\le C|\mathbf m|/\delta_1$. The values $(\kappa_1,\psi_1,h')$ of $U_*$ and the target differ by $\mu N^-$; comparing $\kappa_1$ gives $|\mu|\le Cn^{-1}|\mathbf m|/\delta_1$. So $U=U_*-\frac\mu{n\cos n\vartheta_0}U_n^g$ has the required values and obeys the bound, because $|\cos n\vartheta_0|\ge c\,\delta_2(n)$. If $\mathbf m=0$, then $\mathsf a=0$ and $U=\mu U_n^g$ with $\mu\cos n\vartheta_0=0$, so $U=0$.

(b) Uniqueness is Corollary 3.3. Let $\mathbf D$ be the Cauchy data of $U^+-U^-$ at $\vartheta=0$. By (a) there are $V_1,V_2\in\mathfrak C$ with $(\kappa_1',\psi_1',h)(V_1)=-(\kappa_1',\psi_1',h)(\mathbf D)$ and $(\kappa_1,\psi_1,h')(V_2)=-(\kappa_1,\psi_1,h')(\mathbf D)$. As $V_1,V_2$ and $\mathbf D$ satisfy (3.3), (3.7) and (3.7$'$) show that also $(a',b',c')(V_1)=-(a',b',c')(\mathbf D)$ and $(a,b,c)(V_2)=-(a,b,c)(\mathbf D)$. Put $V=\frac12(V_1+V_2)$, $V'=\frac12(V_1-V_2)$. At $\vartheta=0$ the reflection $\mathscr R$ changes the sign of $a',b',c',h$ and not that of $a,b,c,h'$. So the Cauchy data of $V-\mathscr RV'$ are $(a',b',c',h)(V_1)$ and $(a,b,c,h')(V_2)$, i.e. they are equal to $-\mathbf D$. Hence $U^++V$ and $U^-+\mathscr RV'$ have the same Cauchy data and are equal. The bound follows from (a), because the norms at $d=\vartheta_0$ control $\mathbf D$. $\square$

(`check_matching.py` evaluates the best constant in (a) numerically: for all $n=kn_0\le240$, $k\ge2$, the quantity $\delta_1\delta_2\sup_{|\mathbf m|=1}\|U\|_n$, with the distance to $2\alpha\mathbb N$ in the first case and to $\alpha(2\mathbb N-1)$ in the second case as $\delta_2$, lies in $[0.92,4.82]$ and $[0.58,4.90]$ at $z_{2,3}$, and in $[0.29,1.96]$ and $[0.29,1.97]$ at $z_{3,2}$, without growth in $n$. `check_sources.py` does the same for Lemma 3.4 with sources. It computes the propagator of (3.1), and from it the largest $\|U\|_n$ for a point source in one of the four equations at any $d'\ge1/n$, normalised by $\langle F\rangle_n=1$, an upper bound for the effect of all sources in $d'\le1/n$, and the constant for the axis data. At $z=0.5$, $z_{2,3}$, $z_{3,2}$ and $2.9$, for $n$ up to $1536$, $1536$, $1152$ and $384$, the three constants are at most $33$, $21$ and $98$; the largest values occur for small $n$, and there is no growth with $n$: at the largest $n$ they are at most $15.3$, $6.7$ and $47$.)

## 4. The nonlinear series and its convergence

### 4.1 The recursion

Two cases are treated together. Let $\varepsilon\in\mathbb C$.

* **Case N** (parts 1, 2 of Theorem A): $\varepsilon\ne0$, step $\sigma=\gamma=\gamma_{\ell_0}(z)$, $\bar k=1$, $U_1:=U^{res}_{\ell_0}[\varepsilon]$ from Corollary 3.3 (its existence needs $\gamma\notin\alpha\mathbb N$, which is part of (H2)).
* **Case K** (part 3): $\gamma=n_0\in\mathbb N$, step $\sigma=1$, $\bar k=n_0$; $U_k:=U^K_k$ for $k<n_0$ and $U_{n_0}:=U^K_{n_0}+U^{res}_{\ell_0}[\varepsilon]$, where $U^K=\sum U^K_ke^{ks}$ is the Kerr–(A)dS solution of Lemma 2.3.

We look for $U=\sum_{k\ge1}e^{k\sigma s}U_k(\vartheta)$ on $|\vartheta|<\vartheta_0$. Inserting this in (2.7), $U_k$ must solve (3.1) with $n=n_k:=k\sigma$ and $F=\mathcal S_k(U_1,\dots,U_{k-1})$, the coefficient of $e^{k\sigma s}$ in the quadratic and higher terms of (2.7). For $k>\bar k$ we let

$$U_k:=\text{the solution on }|\vartheta|<\vartheta_0\text{ that is axis-regular at both axes.}\tag{4.1}$$

It exists and is unique: $n_k\notin\{\gamma_\ell\}\cup\alpha\mathbb N$ for $k>\bar k$ by $\mathrm{Dio}(\sigma)$, and $n_k\ge\min(2,2\gamma)>1$. (For $k\le\bar k$ the inequality (H1) is not used.) Let $U^+_k$ and $U_k^-$ be the solutions with zero axis data $(a_0,b_0,c_0,h_2)$ at $\vartheta_0$ and at $-\vartheta_0$, respectively. The formal series $(U_1,\dots,U_{k-1},U_k^+)$ and $(U_1,\dots,U_{k-1},U_k^-)$ solve (2.7) up to the order $k$, so by Lemma 2.2 (applied to the second one after reflection) $e^{-s}\mathcal C$ vanishes for both up to the order $k$. The order-$k$ part of $4\mathcal C/\rho_0$ is $R+iI$ of (3.2) plus terms which depend only on $U_1,\dots,U_{k-1}$; the latter are the same in both cases at $\vartheta=0$. So the Cauchy data of $U_k^+-U_k^-$ at $\vartheta=0$ satisfy (3.3), and Proposition 3.6(b) applies. With Lemma 3.4 and $\delta_i(k):=\delta_i(n_k)$,

$$\|U_k\|\le\frac{C\,\langle\mathcal S_k\rangle}{\delta_1(k)\delta_2(k)},\qquad k>\bar k.\tag{4.2}$$

Here and below $\|U_k\|$ is the maximum of $\|U_k\|_{n_k}$ and $\|\mathscr RU_k\|_{n_k}$, and similarly $\langle\cdot\rangle$ is the maximum over the two halves of the strip. In case K the given $U_k$, $k\le n_0$, solve the same recursion, because $\mathcal S_{k}$ for $k\le n_0$ only involves $U_j=U_j^K$, $j<n_0$, and $U^{res}$ is a homogeneous solution at weight $n_0$; they are axis-regular at both axes by Lemma 2.3 and Corollary 3.3. (If $U_1$, resp. $U_{n_0}$, is symmetric under $\mathscr R$, so are all $U_k$, by uniqueness.)

### 4.2 The multilinear estimate

**Lemma 4.1.** *There is $C$ with*
$$\langle\mathcal S_k\rangle\le\sum_{j\ge2}C^j\sum_{k_1+\dots+k_j=k}(1+\log k_{(2)})\prod_{i=1}^j\|U_{k_i}\|,$$
*$k_{(2)}$ being the second largest of $k_1,\dots,k_j$.*

*Proof.* Let $U,\tilde U,\dots$ have weights $n_1,n_2,\dots$ with $n=\sum n_i$, and write $M_i=\|U^{(i)}\|_{n_i}$, $w_i=w_{n_i}$, $m_i=m_{n_i}$. By definition of the norm, with $\nabla a=(na,a')$ etc.,
$$|\nabla a|,|\nabla b|\le\frac{CM}{w},\quad|\nabla c|\le CM,\quad|\mathsf v|\le\frac{CMm}{w},\quad|\psi_1|\le\frac{CM}{nw}\le\frac{CM}{\sqrt n},\quad|\kappa_1|\le\frac{CM}{nw}\leq \frac{CM}{\sqrt n},\tag{4.3}$$
where $|\psi_0'h|\le C|h|/d\le CMm^2/(ndw)\le CMm/w$ was used.

*Integral part of $\langle\cdot\rangle$.* For products of two factors $\nabla a,\nabla b,\mathsf v$ in $F_a,F_b,F_h$: $\int_0^{\vartheta_0}\frac{d^{1/2}dd}{w_1w_2}\le\int_0^{\vartheta_0}w_2^{-1}dd\le C$. In $F_c$ ($|\nabla b|^2$ and $|\mathsf v|^2$), if $n_1\ge n_2$: $\int_0^{\vartheta_0}\frac{dd}{w_1w_2}\le\int_0^{1/n_2}\sqrt{n_2/d}\,dd+\int_{1/n_2}^{\vartheta_0}\frac{dd}d\le C(1+\log n_2)$. The remaining terms are products of $\eta B$, $\Theta$ or $\Theta^2$ (bounded) with at least two factors out of $\kappa_1$, $\psi_1$, $\mathsf v$, at most two of them being $\mathsf v$; a factor $\psi_1$ or $\kappa_1$ is bounded by $CM$ and, when two factors are needed for the integral, by $CM/(nw)$; so these terms obey the same bounds. The exponential series contribute coefficients $\le C^j/j!$ or $C^j$.

*Supremum part*, $nd\le1$ (so $n_id\le1$ for all $i$, $w_i\ge n_i^{-1/2}$, $m_i=n_id$). $n^{-3/2}|\nabla a||\nabla\tilde b|\le Cn^{-3/2}(n_1n_2)^{1/2}M_1M_2\le CM_1M_2$, similarly for $|\mathsf v||\tilde{\mathsf v}|$, and $n^{-1}|F_c|\le Cn^{-1}(n_1n_2)^{1/2}M_1M_2$. For $F_h=(2\nabla b+3\nabla a)\cdot\mathsf v$: the $s$-components give $|n_1a||n_2h|\le CM_1n_1^{1/2}M_2(n_2d)^2n_2^{1/2}$, the $\vartheta$-components $|a_d||\mathsf v_\vartheta|\le CM_1(n_1d)n_1^{1/2}M_2(n_2d)n_2^{1/2}$; divided by $n^{3/2}(nd)^2$ both are $\le CM_1M_2$. Additional factors $\psi_1,\kappa_1$ are bounded by $CM_i$. $\square$

*Remark.* This is where the choice of variables in (2.6) matters: only first derivatives enter quadratically, so no power of $k$ is lost, and the only loss, a logarithm of the smaller weight, is harmless: for $k=\sum k_i$ we have $k\le jk_{(1)}$ and $1+\log k_{(2)}\le k_{(2)}^2$, so $k^2(1+\log k_{(2)})\le j^2\prod k_i^2$. Hence $u_k:=k^2\|U_k\|$ satisfies, with a new constant $C_1$,
$$u_k\le\frac{C_1}{\delta_1(k)\delta_2(k)}\sum_{j\ge2}C_1^j\sum_{k_1+\dots+k_j=k}\ \prod_iu_{k_i},\qquad k>\bar k.\tag{4.4}$$

### 4.3 Small divisors: separation and counting

**Lemma 4.2 (separation).** *Assume $\mathrm{Dio}(\sigma)$. There are $c_1,\epsilon_0>0$ such that with $\mathcal Q(\epsilon)=c_1\epsilon^{-1/\tau^2}$, for $i=1,2$ and $0<\epsilon<\epsilon_0$: if $k>\bar k$ and $\delta_i(k)<\epsilon$ then $k\ge\mathcal Q(\epsilon)$; if $k>k'>\bar k$ and $\delta_i(k),\delta_i(k')<\epsilon$ then $k-k'\ge\mathcal Q(\epsilon)$.*

*Proof.* The first claim is (H1) resp. (H2), since $\tau\ge1$. For $i=2$: $|k\sigma-\alpha m|,|k'\sigma-\alpha m'|<\epsilon$ imply $|(k-k')\sigma-\alpha(m-m')|<2\epsilon$; as $(k-k')\sigma\ge\sigma>2\epsilon_0$ we have $m>m'$ and (H2) gives $c_0(k-k')^{-\tau}<2\epsilon$. For $i=1$: $|k\sigma-\gamma_\ell|,|k'\sigma-\gamma_{\ell'}|<\epsilon$. Then $\ell>\ell'$, and by Lemma 1.1(b) $\gamma_\ell-\gamma_{\ell'}=\alpha(\ell-\ell')+O(1/\ell')$, with $\ell'\ge ck'\ge c\,\epsilon^{-1/\tau}$ by the first claim. So $|(k-k')\sigma-\alpha(\ell-\ell')|\le2\epsilon+C\epsilon^{1/\tau}\le C'\epsilon^{1/\tau}$, and (H2) gives $c_0(k-k')^{-\tau}\le C'\epsilon^{1/\tau}$. $\square$

A *tree* is a finite rooted tree in which every internal node has at least two children and each leaf carries an integer weight $\ge1$; the weight $k_\nu$ of an internal node $\nu$ is the sum of the weights of the leaves below it, $|T|$ is the weight of the root. We only consider trees whose internal nodes have weight $>\bar k$ and whose leaves have weight $\le \bar k$.

Decrease $\epsilon_0$ so that $\mathcal Q(\epsilon_0)>\bar k$; then a subtree of weight $\ge\mathcal Q(\epsilon)$, $\epsilon<\epsilon_0$, is not a leaf, since leaves have weight $\le\bar k$.

**Lemma 4.3 (counting).** *For $i=1,2$ and $\epsilon<\epsilon_0$ let $\mathfrak N(T)$ be the number of internal nodes $\nu$ of $T$ with $\delta_i(k_\nu)<\epsilon$ ("bad" nodes), $\mathcal Q=\mathcal Q(\epsilon)$. Then $\mathfrak N(T)\le\max(0,\,2|T|/\mathcal Q-1)$.*

*Proof.* Induction on the number of nodes. If $|T|<\mathcal Q$ there are no bad nodes by Lemma 4.2. Let $|T|\ge\mathcal Q$; then $2|T|/\mathcal Q-1\ge1$. Let $T_1,T_2,\dots$ be the subtrees at the children of the root, $g$ the number of those with $|T_i|\ge\mathcal Q$; the others contain no bad nodes. If the root is not bad: $\mathfrak N(T)=\sum\mathfrak N(T_i)\le2|T|/\mathcal Q-g$ if $g\ge1$, and $\mathfrak N(T)=0$ if $g=0$. If the root is bad and $g=0$, $\mathfrak N(T)=1$. If the root is bad and $g\ge2$, $\mathfrak N(T)\le1+2|T|/\mathcal Q-g\le2|T|/\mathcal Q-1$. There remains: root bad and $g=1$. Follow the chain $T\supset T^{(1)}\supset T^{(2)}\supset\dots$ where $T^{(i+1)}$ is the only subtree of weight $\ge\mathcal Q$ at the root of $T^{(i)}$, as long as this is unique and the root of $T^{(i)}$ is not bad (for $i\ge1$). All subtrees left aside contain no bad nodes, so $\mathfrak N(T)=1+\mathfrak N(T^{(i)})$. The chain ends at some $T^*=T^{(i)}$, $i\ge1$, for one of these reasons. (1) The root of $T^*$ is bad: then $|T|-|T^*|\ge\mathcal Q$ by Lemma 4.2 (the weights are different since every node has $\geq 2$ children), and $\mathfrak N(T)\le1+2|T^*|/\mathcal Q-1\le2|T|/\mathcal Q-2$. (2) The root of $T^*$ is not bad and has no subtree of weight $\ge\mathcal Q$: $\mathfrak N(T)=1$. (3) The root of $T^*$ is not bad and has $\ge2$ such subtrees: $\mathfrak N(T)\le1+2|T^*|/\mathcal Q-2$. In all cases the bound holds. $\square$

**Proposition 4.4.** *Under $\mathrm{Dio}(\sigma)$ there is $C$ with $\|U_k\|\le C^k$ for all $k$.*

*Proof.* Iterating (4.4) bounds $u_k$ by a sum over trees $T$ with $|T|=k$, with leaves of weight $\le \bar k$ (carrying the factors $u_1,\dots,u_{\bar k}$), of the products over internal nodes of $C_1^{1+j_\nu}\delta_1(k_\nu)^{-1}\delta_2(k_\nu)^{-1}$, $j_\nu$ the number of children. (Terms in which an internal node would have weight $\le \bar k$ do not occur, since those $U_k$ are given.) A tree of weight $k$ has at most $k$ leaves and at most $k-1$ internal nodes, and there are at most $C^k$ such trees, so all factors except the divisors contribute $\le C^k$. For the divisors choose an integer $e_0$ with $2^{-e_0}<\epsilon_0$. By Lemma 4.3, for $i=1,2$,
$$\log_2\prod_\nu\delta_i(k_\nu)^{-1}\le e_0(k-1)+\sum_{e\ge e_0}(e+1)\,\#\{\nu:\delta_i(k_\nu)<2^{-e}\}\le e_0k+\frac{2k}{c_1}\sum_{e\ge e_0}(e+1)2^{-e/\tau^2}\le Ck.\ \square$$

*[Omitted from this document: Remark 4.5 (weaker forms of (H1), (H2); not part of this submission).]*

### 4.4 Joint analyticity in $(t,x)$ up to the poles

**Lemma 4.6.** *There are $C$ and a complex neighbourhood $\mathcal V$ of $[-1,1]$ such that $a_k,b_k,c_k$ and $h_k/p_0$ extend holomorphically to $x\in\mathcal V$ and are bounded there by $C^k$.*

*Proof.* We show this for $h_k/d^2$ and a neighbourhood of $[0,1]$; note $p_0=d^2\cdot$(analytic, non-zero) there. The other half follows by applying $\mathscr R$. The coefficients of (3.1) extend holomorphically in $d$ to $\mathcal D\setminus\{0\}$, where for small $\chi_0,\delta_0>0$
$$\mathcal D=\{e^{i\chi}\tau:|\chi|\le\chi_0,\ 0\le\tau\le\vartheta_0+\delta_0\}\cup\{|d|\le\delta_0\},$$
with the same type of singularity at $d=0$. By induction the $U_k$ extend to $\mathcal D$ (solutions of linear ODEs with holomorphic sources; $a_k,b_k,c_k,h_k/d^2$ are even and holomorphic at $d=0$). On a ray $d=e^{i\chi}\tau$ in $\mathcal D$ define $\|U\|_n^{\chi}$ and $\langle F\rangle^\chi_n$ as before with $d$ replaced by $\tau=|d|$ and with the extra weight $e^{-n|\mathrm{Im}\,d|}$ under the supremum and the integral. Lemma 3.4 holds for these norms, uniformly in $\chi$: in the inner region the weight is comparable to $1$. In the outer region the equations read $f_{\tau\tau}+(\frac N\tau+O(\tau))f_\tau+e^{2i\chi}(n^2+\dots)f=e^{2i\chi}R_f$; for $\mathcal E^2=|v_\tau|^2+n^2|v|^2$ the only new term in $\partial_\tau\mathcal E^2$ is $2\,\mathrm{Re}\,[\bar v_\tau(1-e^{2i\chi})n^2v]\le4|\sin\chi|\,n^2|v||v_\tau|\le2n|\sin\chi|\,\mathcal E^2$, so $\partial_\tau\mathcal E\le n|\sin\chi|\mathcal E+\dots$, which is exactly compensated by the weight $e^{-n|\sin\chi|\tau}$. Lemma 4.1 holds because weights multiply: $n=\sum n_i$. Therefore
$$\|U_k\|^\chi\le C\big(\mathcal D_{n_k}(U_k)+\langle\mathcal S_k\rangle^\chi\big)\le C\|U_k\|+C\langle\mathcal S_k\rangle^\chi ,\tag{4.5}$$
*without small divisors*, since the axis data of $U_k$ are already controlled by Proposition 4.4. With $\hat u_k=k^2\sup_\chi\|U_k\|^\chi$ this gives $\hat u_k\le C^k+C\sum_{j\ge2}C^j\sum\prod\hat u_{k_i}$; the majorant series $V=\sum_k V_kt^k$ defined by $V=\sum_{k\ge1}(Ct)^k+C\sum_{j\ge2}(CV)^j$ is analytic near $t=0$ by the implicit function theorem, so $\hat u_k\le C'^k$. Since $e^{n_k|\mathrm{Im}\,d|}\le C^k$ on $\mathcal D$, the functions $a_k,b_k,c_k,h_k/d^2$ are bounded by $C^k$ on $\mathcal D$. They are even near $d=0$, hence holomorphic functions of $d^2$ for $|d|<\delta_0$, and by (1.3) $d^2$ is a holomorphic function of $x$ near $x=1$. For $0<d\le\vartheta_0$ we have $x_d=-\sqrt{p_0/E}\ne0$ and $x$ is strictly decreasing; so for small $\chi_0,\delta_0$ the map $d\mapsto x$ is injective on the part $|\chi|\le\chi_0$ of $\mathcal D$, and $d$ is there a holomorphic function of $x$. (Rays with $|\chi|>\chi_0$ are only used for $|d|\le\delta_0$.) So the image of $\mathcal D$ contains a neighbourhood $\mathcal V$ of $[0,1]$ as claimed. $\square$

### 4.5 The solution

By Lemma 4.6 the series $a=\sum a_k(x)t^k$, …, $h/p_0=\sum(h_k/p_0)t^k$, $t=e^{\sigma s}$, converge to functions holomorphic for $|t|<t_1$, $x\in\mathcal V\supset[-1,1]$, vanishing at $t=0$; they solve (2.7) for $0<t<t_1$, $|\vartheta|<\vartheta_0$ and are axis-regular at both axes. By Lemma 2.2, $\mathcal C\equiv0$. Hence (Proposition 2.1), with $A$ determined by (2.2) and $A\to0$ as $s\to-\infty$, (2.1) is a solution of $\mathrm{Ric}=\lambda g$. For later use note

$$A_s=\frac\rho{X^2}Y_\vartheta=k_0e^{s}\,e^{a-2\psi_1}\Big(1+\frac{\mathsf v_\vartheta}\Theta\Big)\ \Longrightarrow\ A=r\Big(k_0+\sum_{k\ge1}A_k(x)t^k\Big),\tag{4.6}$$

with the same convergence, because $\mathsf v_\vartheta/\Theta=(h'+\psi_0'h)/\Theta$ is an even analytic function of the distance to each axis (as $h=d^2\cdot$even) and integration in $s$ divides the $k$-th coefficient by $1+k\sigma$. In case K with $\varepsilon=0$ the construction returns $U^K$, by uniqueness in (4.1).

## 5. The metric across the horizon; proof of Theorem A, parts 1–3

### 5.1 Regular coordinates

Let $r=e^s$, $\Delta(r)=Er^2$ in case N, and $r=\hat r-1$, $\Delta=\Delta(\hat r)$ as in (1.2) in case K. In case K, $e^s=r(1+O(r))$ is an analytic function of $r$ near $0$. Put

$$dt=dv-\mathcal T(r)\,dr,\quad d\phi'=d\phi-\Phi(r)\,dr;\qquad \text{case N: }\mathcal T=\frac1{Er^2},\ \Phi=\frac{k_0}{Er};\qquad\text{case K: (2.8)}.$$

With $N:=\rho^2/X$ and $G:=A\mathcal T-\Phi$, the metric (2.1) becomes

$$\begin{aligned}
g=\ &(-N+XA^2)\,dv^2+2(N\mathcal T-XAG)\,dv\,dr+\Big(\frac{Ee^\kappa}\Delta-N\mathcal T^2+XG^2\Big)dr^2\\
&+X\,d\phi^2-2XA\,dv\,d\phi+2XG\,dr\,d\phi+\frac{Ee^{\kappa}}{p_0}dx^2 .
\end{aligned}\tag{5.1}$$

In case N, explicitly, $N=EBr^2e^{-b}$, $X=\frac{j^2p_0}Be^{b+2a}$, $Ee^\kappa=Be^{b+c}$, $G=\frac{A-k_0r}{Er^2}$, so

$$g=-EBr^2e^{-b}dv^2+2Be^{-b}dv\,dr+\frac{B(e^{b+c}-e^{-b})}{Er^2}dr^2+X\big(d\phi-A\,dv+G\,dr\big)^2+\frac{Be^{b+c}}{p_0}dx^2.\tag{5.1$'$}$$

**Proposition 5.1.** *Let $\gamma=n_0\in\mathbb N$ and let (5.1) be built from the solution of §4 in case N or K. Then $g$ extends to a real-analytic Lorentzian metric on $\mathbb R_v\times(-r_1,r_1)\times S^2$ for some $r_1>0$, it satisfies $\mathrm{Ric}(g)=\Lambda g$, $\partial_v$ and $\partial_\phi$ are Killing, $\mathcal H=\{r=0\}$ is a degenerate Killing horizon of $K=\partial_v$ with $S^2$ sections, and its data are (0.1).*

*Proof.* Note $n_0\ge2$ (Lemma 1.1(a)). Let $g_b$ be the base metric ($g_{NH}$ or $g_K$), for which (5.1) is (1.1) resp. (1.2), analytic at $r=0$. In case N all of $a,b,c$ and $A/r-k_0$ are power series in $t=r^{n_0}$ without constant term. In case K the series for $g$ and for $g_K$ have the same coefficients for $k<n_0$, so the *differences* of $\log N,\log X,\kappa$ from their base values are $O(r^{n_0})$ and that of $A$ is $O(r^{n_0+1})$; here and below $O(r^m)$ means $r^m$ times a function analytic in $(r,x)$ near $\{0\}\times[-1,1]$. Since $N=O(r^2)$, $A=O(r)$, $\mathcal T,\Delta^{-1}\in r^{-2}\cdot$analytic, $\Phi\in r^{-1}\cdot$analytic, the differences $\delta(\cdot)$ from the base metric are

$$\delta g_{vv}=O(r^{n_0+2}),\ \ \delta g_{v\phi}=O(r^{n_0+1}),\ \ \delta g_{vr}=O(r^{n_0}),\ \ \delta g_{r\phi}=O(r^{n_0-1}),\ \ \delta g_{rr}=O(r^{n_0-2}),\ \ \delta g_{\phi\phi},\delta g_{xx}/g_{xx}=O(r^{n_0}).$$

So all components are analytic in $r$ for $n_0\ge2$. *At the poles* $x=\pm1$: $g_{v\phi},g_{r\phi},g_{\phi\phi}$ are $(1-x^2)$ times analytic functions of $(r,x)$, and $(1-x^2)d\phi$ is an analytic one-form on $S^2$; the remaining part is $X\,d\phi^2+\frac{Ee^\kappa}{p_0}dx^2=e^{b+2a}\gamma+(e^{b+c}-e^{b+2a})\frac B{p_0}dx^2$, and since $c=2a$ at the poles the last coefficient is analytic there, while $dx^2$ is analytic on $S^2$ (near the poles $x\,dx=-(X_1dX_1+X_2dX_2)$, $X_1^2+X_2^2=1-x^2$). So $g$ is analytic on $S^2$ for each $r$ and jointly in $r$. At $r=0$: $g_{vv}=g_{v\phi}=0$, $g_{vr}=B$, so $\det g\neq0$ there. $\mathrm{Ric}=\lambda g$ holds for $0<r<r_1$ and hence, by analyticity, on the connected domain. $K^2=g_{vv}=O(r^2)$ gives a degenerate horizon. At $r=0$: $K^\flat=B\,dr$, $\partial_rg_{v\phi}=-Xk_0$, $\partial_rg_{vv}=0$, $\partial_xg_{vr}=B_x$, all equal to those of $g_b$ because $\delta g_{vr}=O(r^{n_0})$, $\delta g_{v\phi}=O(r^{n_0+1})$; the induced metric is $\gamma$. By (F2) the data are (0.1). $\square$

The scaling $r\to\varepsilon' r$, $v\to v/\varepsilon'$, $\varepsilon'\to0$, sends all differences to $0$, so the near-horizon limit of $g$ is $g_{NH}$.

*Non-integer $\gamma$ (case N).* The same computation, with "analytic in $(r,x)$" replaced by "analytic in $(r^\gamma,x)$", gives $\delta g_{vv}=O(r^{\gamma+2})$, $\delta g_{v\phi}=O(r^{\gamma+1})$, $\delta g_{vr}=O(r^{\gamma})$, $\delta g_{r\phi}=O(r^{\gamma-1})$, $\delta g_{rr}=O(r^{\gamma-2})$ and the same form at the poles. So (5.1) is a real-analytic metric on $\mathbb R_v\times(0,r_1)\times S^2$, including the poles, and its difference from $g_{NH}$ is $O(r^\gamma)$ in the frame $r^{-1}\partial_v,r\partial_r,e_1,e_2$. In the coordinates $(v,r,x,\phi)$ themselves the difference need not tend to zero if $\gamma\le2$, because of $g_{rr}$.

### 5.2 Petrov type

Let $\mathsf I=\Psi_0\Psi_4-4\Psi_1\Psi_3+3\Psi_2^2$, $\mathsf J=\det\begin{pmatrix}\Psi_4&\Psi_3&\Psi_2\\\Psi_3&\Psi_2&\Psi_1\\\Psi_2&\Psi_1&\Psi_0\end{pmatrix}$; the Weyl tensor is algebraically special iff $\mathsf I^3=27\mathsf J^2$.

**Proposition 5.2.** *In case N (any $\gamma$) and in case K with $\varepsilon\ne0$, $\mathsf I^3-27\mathsf J^2\not\equiv0$ on $0<r<r_1$. So $g$ is of Petrov type I on an open dense set, and no open set meeting it is isometric to an open subset of a type D spacetime such as Kerr–(A)dS or $g_{NH}$.*

*Proof.* In the coordinates $(\log r,x)$, with the Killing frame $e^{-s}\partial_t,\partial_{\phi'}$, all metric functions are analytic in $(e^{\sigma s},x)$, so Weyl components in frames that are analytic in this sense ("scale-invariant frames") are analytic in $(e^{\sigma s},x)$ near $e^s=0$, $|x|<1$. Let $g_b$ be the base metric: $g=g_b+e^{\gamma s}(\mathsf h^{res}[\varepsilon]+o(1))$, with $\varepsilon\ne0$, and $\gamma=n_0$ in case K, where $\mathsf h^{res}[\varepsilon]$ is the metric perturbation of $g_{NH}$ given by $U^{res}_{\ell_0}[\varepsilon]$. Take the principal null frame of the type D metric $g_b$ (which tends to that of $g_{NH}$ as $s\to-\infty$) and correct it by $O(e^{\gamma s})$ to a null frame of $g$. Then $\Psi_2=\Psi_2^{b}+O(e^{\gamma s})$ with $\Psi_2^b\to-M/(1\mp iwx)^3\ne0$, $\Psi_1,\Psi_3=O(e^{\gamma s})$ and
$$\Psi_0=e^{\gamma s}(\psi_0(x)+o(1)),\qquad\Psi_4=e^{\gamma s}(\psi_4(x)+o(1)).$$
$\psi_0$ is the first variation at $g_{NH}$ of $\Psi_0$, which does not depend on the variation of the frame because $\Psi_0=\Psi_1=0$ for $g_{NH}$, and to which the Ricci part of the Riemann tensor does not contribute ($R_{abcd}-C_{abcd}=\frac\lambda3(g_{ac}g_{bd}-g_{ad}g_{bc})$ gives $\delta[g(l,l)g(m,m)-g(l,m)^2]=0$ at a null frame). By Proposition 3.1(b), $\psi_0=\frac12\gamma(\gamma-1)e^{2i\theta}\varepsilon y_{\ell_0}$ up to a non-zero normalisation (and, depending on the choice of $l$, complex conjugation). The reflection $(t,\phi')\to(-t,-\phi')$ is an orientation-preserving isometry of (2.1) which exchanges the two principal null directions and maps $m$ to $\bar m$; hence $\psi_4=\psi_0$ up to normalisation. Explicitly, take $l$ as in Proposition 3.1(b), its image $l'=\partial_r-\frac1{Er^2}\partial_t-\frac{k_0}{Er}\partial_{\phi'}$, for which $g_{NH}(l,l')=\frac{2B}{Er^2}$, and $m=(e_1+ie_2)/\sqrt2$. Then, up to complex conjugation,
$$\Psi_0\Psi_4=\frac{E^2\gamma^2(\gamma-1)^2}{16B^2}\,\big(\varepsilon\,e^{2i\theta}y_{\ell_0}\big)^2\,r^{2\gamma}\,(1+o(1)).\tag{5.2}$$
A direct expansion gives
$$\mathsf I^3-27\mathsf J^2=81\,\Psi_2^4\,\Psi_0\Psi_4+O(e^{3\gamma s})=81\,(\Psi_2^b)^4e^{2\gamma s}(\psi_0\psi_4+o(1)),$$
the terms $\Psi_1\Psi_3$ cancelling at second order. It is non-zero for small $r$ at every $x\in(-1,1)$ with $y_{\ell_0}(x)\ne0$, i.e. outside a finite set (recall $\gamma>1$). $\mathsf I^3-27\mathsf J^2$ is an analytic function on the connected set $\{0<r<r_1\}$ (on $\{|r|<r_1\}$ if $\gamma\in\mathbb N$), so its zero set has empty interior. $\square$

(`check_invariants.py` computes the Weyl tensor of the summed four-dimensional metrics for complex $\varepsilon$ and compares $\mathsf I^3-27\mathsf J^2$ with $81\Psi_2^4$ times (5.2), see §13 [not included].)

Parts 1–3 of Theorem A follow from §4, Propositions 5.1 and 5.2. In part 3, $g_\varepsilon-g_K$ is $O(r^{n_0})$ in scale-invariant frames and, by the formula for $\Psi_0$, not $o(r^{n_0})$. $\square$

*[Omitted from this document: §6 (almost every spin, Propositions 6.3, 6.5, Remarks 6.1, 6.2, 6.4; not part of this submission).]*

## 7. The arithmetic condition at concrete resonances

### 7.1 For large $k$ and $\tau<3$ only two explicit numbers matter

Let $\mathsf K,\mathsf E$ be the complete elliptic integrals of the first and second kind (parameter convention as in (0.2)). Let $\mathsf n$ be the nome
$$\mathsf n=\exp\Big(-\pi\frac{\mathsf K(1+q)}{\mathsf K(-q)}\Big)\ (z>1),\qquad\mathsf n=-\exp\Big(-\pi\frac{\mathsf K(\frac1{1+q})}{\sqrt{1+q}\;\mathsf K(-q)}\Big)\ (z<1),\qquad \mathsf n=0\ (z=1),$$
and $c_k=k\,\mathsf n^k/(1-\mathsf n^k)$.

**Lemma 7.1.** *Let $z\in(z_*,3)$. (a) The potential in (1.4) is*
$$Q=\bar R+\frac{15}4\,\frac{\alpha^2}{\sin^2(\alpha d)}-30\,\alpha^2\sum_{k\ge1}c_k\cos(2k\alpha d),\tag{7.1}$$
$$\bar R=\frac1E\Big[4-4q-3\lambda-\frac E4+\frac{15}4\Big(1+q-\frac{2\,\mathsf E(-q)}{\mathsf K(-q)}\Big)\Big].\tag{7.2}$$
*(b) Locally uniformly in $z$,*
$$\gamma_\ell+\tfrac12=\alpha(\ell+\tfrac12)+\frac{\bar R}{2\alpha(\ell+\frac12)}+O(\ell^{-3}).\tag{7.3}$$

*Proof.* (a) Let $u=d/\sqrt E$ and let all Jacobi functions have the parameter $-q$. Since $x=\mathrm{sn}(\mathsf K-u)=\mathrm{cn}\,u/\mathrm{dn}\,u$, one finds
$$\frac{(1+q)^2x^2}{p_0}=\frac{\mathrm{cn}^2u\,\mathrm{dn}^2u}{\mathrm{sn}^2u}=\mathsf P(u)-(1-q),\qquad\mathsf P(u)=\frac1{\mathrm{sn}^2u}-q\,\mathrm{sn}^2u .$$
Let $q<0$, $k^2=-q$, $\mathsf K'=\mathsf K(1+q)$. As $\mathrm{sn}(u+i\mathsf K')=1/(k\,\mathrm{sn}\,u)$, the two terms of $\mathsf P$ are exchanged by $u\mapsto u+i\mathsf K'$. So $\mathsf P$ has the periods $2\mathsf K$ and $i\mathsf K'$, and its only singularities are double poles with coefficient $1$ at $2\mathsf K\mathbb Z+i\mathsf K'\mathbb Z$. Hence $\mathsf P-(\frac\pi{2\mathsf K})^2\sum_{j\in\mathbb Z}\sin^{-2}\frac{\pi(u+ij\mathsf K')}{2\mathsf K}$ is constant. For $j\ne0$ insert $\sin^{-2}\theta=-4\sum_{k\ge1}k\,e^{\pm2ik\theta}$ ($\pm\mathrm{Im}\,\theta>0$) and sum over $j$; with (1.5) and $\frac{15}{4E}(\frac\pi{2\mathsf K})^2=\frac{15}4\alpha^2$ this gives (7.1) up to the value of the constant. $\mathsf n$ is the nome for the parameter $-q$; it is an analytic function of $q\in(-1,1)$ with a simple zero at $q=0$. So (7.1) continues analytically to $0\le q<1$. For $q>0$, $\sqrt{1+q}\,\mathsf K(1+q\pm i0)=\mathsf K(\frac1{1+q})\pm i\,\mathsf K(\frac q{1+q})$ and $\mathsf K(\frac q{1+q})=\sqrt{1+q}\,\mathsf K(-q)$ give the stated formula with the negative sign. The constant is the mean of $Q$ over a period on a line $\mathrm{Im}\,d=\epsilon>0$, because there $\sin^{-2}(\alpha d)$ has mean $0$. The mean of $-q\,\mathrm{sn}^2$ is $1-\mathsf E/\mathsf K$. As $\mathrm{sn}^{-2}u$ is the derivative of $u-\int_0^u\mathrm{dn}^2-\mathrm{cn}\,u\,\mathrm{dn}\,u/\mathrm{sn}\,u$, its mean is $1-\mathsf E/\mathsf K$, too. With (1.5) this gives (7.2).

(b) Let $L=\pi/\alpha=2\vartheta_0$, $\kappa=\gamma_\ell+\frac12$, and let $v$ be the corresponding eigenfunction of (1.4) as a function of $d\in(0,L)$.

*Quantisation condition.* The exponents of (1.4) at $d=0$ are $\frac52,-\frac32$, and $Q$ is even; so $v=d^{5/2}e(d^2)$ with $e$ analytic at $0$. By the symmetry $d\to L-d$ and the parity of $y_\ell$, $v(L-d)=(-1)^\ell v(d)$. Continue $v$ to a strip $0<\mathrm{Im}\,d<\delta_1$ in which $Q$ is holomorphic. If $d=L+d'$ with $d'$ in the upper half plane, then $L-d=-d'$ has argument $\arg d'-\pi$ (it is $0$ for real $d<L$), so $(L-d)^{5/2}=e^{-5\pi i/2}d'^{5/2}=-i\,d'^{5/2}$ and
$$v(d'+L)=-i(-1)^\ell\,v(d') .$$
Hence on the line $\mathrm{Im}\,d=\epsilon$, where $Q$ is smooth and $L$-periodic, (1.4) has a Floquet solution with multiplier $\mp i$. The product of the two multipliers is $1$, so their sum, the trace $\mathsf D(\kappa)$ of the monodromy matrix, is $0$ at $\kappa=\gamma_\ell+\frac12$.

*Asymptotics of $\mathsf D$.* On this line put $\Phi'=\kappa-Q/(2\kappa)$, $\Phi(i\epsilon)=0$. For large $\kappa$ the functions $v_\pm=(\Phi')^{-1/2}e^{\pm i\Phi}$ are exact Floquet solutions, with multipliers $e^{\pm i\Phi_L}$, $\Phi_L=\kappa L-\bar RL/(2\kappa)$, of
$$v''+\big[\Phi'^2-\Phi'^{1/2}(\Phi'^{-1/2})''\big]v=0,\qquad\Phi'^2-\Phi'^{1/2}(\Phi'^{-1/2})''=\kappa^2-Q+O(\kappa^{-2}).$$
$v_\pm=O(\kappa^{-1/2})$ on a period, and their Wronskian is $\pm2i$; so by variation of constants the monodromy matrix of (1.4) in the basis $v_\pm$ (and derivatives) differs from $\mathrm{diag}(e^{i\Phi_L},e^{-i\Phi_L})$ by $O(\kappa^{-1}\kappa^{-2})$. Thus $\mathsf D(\kappa)=2\cos\Phi_L+O(\kappa^{-3})$, and at $\kappa=\gamma_\ell+\frac12$ we get $\Phi_L\in\pi(\mathbb Z+\frac12)+O(\kappa^{-3})$. By Lemma 1.1(b) $\kappa L=\pi(\ell+\frac12)+O(\ell^{-1})$; so the integer is $\ell$, and $\kappa=\alpha(\ell+\frac12)+\bar R/(2\kappa)+O(\kappa^{-3})$. This is (7.3). $\square$

(`check_lame.py`: (1.5) symbolically; the mean value of $Q$ against (7.2), and (7.1), to about $36$ digits at five values of $z$; and (7.3) against the spectrum: the error times $(\ell+\frac12)^3$ tends to about $-0.411$ at $z_{2,3}$ and $0.2645$ at $z_{3,2}$.)

Let $\kappa_*=2\bar R/\alpha$, $p=2k\sigma+1$, $q'=2\ell+1$. By (7.3)
$$2(k\sigma-\gamma_\ell)=p-\alpha q'-\frac{\kappa_*}{q'}+O(q'^{-3}).\tag{7.4}$$
So, for $1\le\tau<3$, (H1) holds with the exponent $\tau$ and some $c_0>0$ if and only if (i) $k\sigma\ne\gamma_\ell$ for all pairs $(k,\ell)$ with $k\sigma\neq\gamma$, and (ii) $|p-\alpha q'-\kappa_*/q'|\ge c\,q'^{-\tau}$ for all sufficiently large $k,\ell$, with some $c>0$. Condition (ii), like (H2), only involves the numbers $\alpha(z)$ and $\kappa_*(z)$, which are explicit functions of $z$; $z$ itself is given by the equation $\gamma_{\ell_0}(z)=n_0$.

### 7.2 Explicit constants

Put $\theta=\alpha d$, $\hat Q(\theta)=\alpha^{-2}Q$, $\hat R=\bar R/\alpha^2$, $\hat\kappa_\ell=(\gamma_\ell+\frac12)/\alpha$ and $\mathsf w=30\sum_k|c_k|$.

**Lemma 7.2.** *(a) $|\hat\kappa_\ell^2-(\ell+\frac12)^2-\hat R|\le\mathsf w$ for all $\ell\ge2$. (b) Let $\beta>0$ with $|\mathsf n|e^{2\beta}<1$, let $M_i\ge\sup_{\mathrm{Im}\,\theta=\beta}|\partial_\theta^i\hat Q|$ for $i=0,1,2$, and let $\hat\kappa_1>0$ be such that $\zeta=1-M_0/(2\hat\kappa_1^2)>0$. Put*
$$\mathsf a=\Big[\frac{M_0^2}4+\frac{3M_1^2}{16\hat\kappa_1^2\zeta^2}+\frac{M_2}{4\zeta}\Big]\frac{e^{\pi M_0/\hat\kappa_1}}{\hat\kappa_1^3\zeta},\qquad C=\tfrac12\hat\kappa_1^3\,(e^{\pi\mathsf a}-1).$$
*If $(|\hat R|+\mathsf w)/\hat\kappa_1+C/\hat\kappa_1^3<\frac12$, then $\big|\hat\kappa_\ell-\hat R/(2\hat\kappa_\ell)-(\ell+\frac12)\big|\le C\,\hat\kappa_\ell^{-3}$ for all $\ell$ with $\hat\kappa_\ell\ge\hat\kappa_1$.*

*Proof.* (a) is the min-max principle, since by (7.1) the $\hat\kappa_\ell^2$ are the eigenvalues of the Pöschl–Teller operator (eigenvalues $(\ell+\frac12)^2$) plus $\hat R$ plus a function bounded by $\mathsf w$. (b) is the proof of Lemma 7.1(b) with constants: the potential of the comparison equation differs from the true one by at most $\hat\kappa^{-2}[\dots]$, with the square bracket above; $|v_\pm|^2\le e^{\pi M_0/\hat\kappa}/(\hat\kappa\zeta)$; by Gronwall's inequality the monodromy matrix in the basis $v_\pm$ is $\mathrm{diag}(e^{\pm i\Phi_L})(1+\mathsf R)$ with $\|\mathsf R\|\le e^{\pi\mathsf a}-1$. As $\Phi_L=\pi(\hat\kappa-\hat R/2\hat\kappa)$ is real and the trace vanishes at $\hat\kappa_\ell$, $|\cos\Phi_L|\le\|\mathsf R\|$ there, so $\hat\kappa_\ell-\hat R/(2\hat\kappa_\ell)$ has distance at most $\frac12\|\mathsf R\|$ from $\mathbb Z+\frac12$. The bound for $\hat\kappa^3\|\mathsf R\|$ obtained in this way decreases in $\hat\kappa$. By (a) the integer is $\ell$. $\square$

By (7.1) one can take $M_i$ to be the sum of the bounds for the three terms: $|\hat R|$ (for $i=0$); $\frac{15}4$ times $\mathrm{sh}^{-2}$, $2\,\mathrm{ch}\,\mathrm{sh}^{-3}$, $6\,\mathrm{sh}^{-4}+4\,\mathrm{sh}^{-2}$ with $\mathrm{sh}=\sinh\beta$, $\mathrm{ch}=\cosh\beta$; and $30\sum_k|c_k|(2k)^i\cosh2k\beta$.

### 7.3 A certified test at two resonances

**Proposition 7.3 (computer-assisted).** *Let $(\ell_0,n_0)=(2,3)$ or $(3,2)$. There is a number $z=z_{\ell_0,n_0}$ with $\gamma_{\ell_0}(z)=n_0$ whose distance from the 2000-digit number in `data/z23_digits.txt`, resp. `data/z32_digits.txt`, is at most $10^{-1985}$, and for this $z$ the lower bounds in the following table hold.*

| | $z_{2,3}$ (dS), $n_0=3$ | $z_{3,2}$ (AdS), $n_0=2$ |
|---|---|---|
| $z$ | $0.69682756988831176282173\ldots$ | $1.64210356614916428717628\ldots$ |
| $\alpha$ | $1.51029643288506292943\ldots$ | $0.65441209861148142059\ldots$ |
| $\kappa_*$ | $-2.43191034034443365880\ldots$ | $2.84747162728712592733\ldots$ |
| $n\cdot\mathrm{dist}(n,\{\gamma_\ell\})$, all $n\le10^{980}$, $n\neq n_0$ | $2.18\cdot10^{-4}$ | $1.46\cdot10^{-4}$ |
| $n\cdot\mathrm{dist}(n,\alpha\mathbb N)$, all $n\le10^{980}$ | $8.21\cdot10^{-4}$ | $2.03\cdot10^{-5}$ |
| $k\cdot\mathrm{dist}(kn_0,\{\gamma_\ell\})$, all $k\ge2$, $kn_0\le10^{980}$ | $7.28\cdot10^{-5}$ | $7.33\cdot10^{-5}$ |
| $k\cdot\mathrm{dist}(kn_0,\alpha\mathbb N)$, all $k\geq1$, $kn_0\le10^{980}$ | $2.43\cdot10^{-3}$ | $4.07\cdot10^{-5}$ |

*So the inequalities in $\mathrm{Dio}(n_0)$ and $\mathrm{Dio}(1)$ hold with $\tau=1$, $c_0=2\cdot10^{-5}$ for all $k$ with $kn_0\le10^{980}$, resp. $k\le10^{980}$. In particular $n_0$ is the only integer $\le10^{980}$ among the $\gamma_\ell(z)$, and Theorem B.2 applies with every $N\le10^{980}$.*

*Proof* (`certify.py`; ball arithmetic with Arb, all truncations and roundings enclosed; a few seconds). (i) *The resonance.* For each of the two end points $z_1$ of the interval take a polynomial in $1-x$ with exact coefficients on $[0,1]$, add a very small multiple of $(1-x)^2$ or $x(1-x)^2$ so that it, resp. its derivative, vanishes at $x=0$, and continue it to $[-1,1]$ by parity. This is an approximate eigenfunction in the domain of $H_{z_1}$, with a residual $<10^{-2015}$. By the residual theorem for self-adjoint operators there is an eigenvalue at this distance; it belongs to $\gamma_{\ell_0}(z_1)$ by (ii), and $\gamma_{\ell_0}(z_1)-n_0$ has opposite signs at the two end points. (ii) *$\ell\le400$.* In the orthonormal basis of Gegenbauer functions the operator of Lemma 7.2(a) is a diagonal matrix plus an exactly known band matrix plus a tail with small norm. Residuals of approximate eigenvectors give disjoint enclosures of $\gamma_2,\dots,\gamma_{400}$ with radii $<10^{-11}$; the labels follow from Lemma 7.2(a). This settles $n\le N_1$, $N_1=603$ resp. $260$. (iii) *$n>N_1$.* Let $p=2n+1$, $q'=2\ell+1$, $|n-\gamma_\ell|<\frac12$. Lemma 7.2(b) ($C=7.7$, resp. $38.8$) gives
$$n\,|n-\gamma_\ell|\ \ge\ \frac n{2p}\Big(\big|(p-\alpha q')p-2\bar R\big|-\frac{2\alpha pC}{(n/\alpha)^3}\Big)\Big(1+\frac{|\hat R|\alpha^2}{2n^2}\Big)^{-1}.$$
So only pairs with $|p-\alpha q'|\le c/q'$ matter, $c=1.02\,(|2\bar R|+1)/\alpha$: for all others $n|n-\gamma_\ell|>0.2$. The same is true for $n|n-\alpha m|$. (iv) *All such pairs.* Let $p_i/q_i$ be the convergents of $\alpha$, $e_i=p_i-\alpha q_i$, $q_i\le\mathsf Q<q_{i+1}$. If $\mathsf Q\le q<2\mathsf Q$ and $|p-\alpha q|\le c/\mathsf Q$, then $(p,q)=r(p_i,q_i)+s(p_{i-1},q_{i-1})$ with integers $r,s$ and $|s|=|(p-\alpha q)q_i-q\,e_i|\le c+2$. For $\mathsf Q=1,2,4,\dots$ and each $s$ this leaves few $r$; in total $23226$, resp. $31909$ pairs, for which the bounds are evaluated. $\square$

An independent computation without error bounds (`arithmetic.py`, `check_small_k.py`) gives the same minima. They are attained at $n\sim10^{464},10^{853}$, resp. $10^{529},10^{356}$; $1953$, resp. $1895$ partial quotients of $\alpha$ are determined by the digits, the largest being $1836$, resp. $32111$. `resonance_table.py` applies the certified test, with 120 digits, to a selection of 14 resonances with small $\ell_0,n_0$ (`data/resonance_table.txt`): in all cases the inequalities in $\mathrm{Dio}(n_0)$ hold with $\tau=1$, $c_0=1.8\cdot10^{-4}$ for $kn_0\le10^{45}$. The known partial quotients of $\alpha$ at the two resonances also look like those of a generic number (`gauss_kuzmin.py`). For almost every number they follow the Gauss–Kuzmin law, and their geometric mean tends to Khinchin's constant $2.685$ (classical facts, see §15 [not included]). The frequencies of $1,\dots,8$ and of larger values, compared with this law, give $\chi^2=7.8$ for both resonances together ($8$ degrees of freedom; a larger value has probability $0.45$), and separately $17.4$ at $z_{2,3}$ (probability $0.03$) and $6.1$ at $z_{3,2}$ (probability $0.64$); the geometric means are $2.65$ and $2.74$. For $\sqrt7$ and $e$ the same test gives $\chi^2>600$. Nothing suggests that these numbers are Liouville-like. But this is not a proof of $\mathrm{Dio}(\sigma)$, which concerns all $k$.

*[Omitted from this document: Corollary 7.5 and the remarks after it, and §§7.4-7.7 (Remark 7.4, Remark 7.6, Theorems G and H; not part of this submission).]*

# Run's Part II. Smooth and finitely differentiable metrics

## 8. The field equation in Gaussian null coordinates

### 8.1 The system

In this part all metrics are $K$-invariant and written in GNC,

$$g=2\,dv\,dr+2r\,\mathsf h_a\,dx^adv+r^2F\,dv^2+\mu_{ab}dx^adx^b ,\tag{8.1}$$

with coefficients depending on $(r,x)$, $x\in S^2$. Put $\delta=r\partial_r$, $\mathbf B_{ab}=\frac12\delta\mu_{ab}$, $\mathsf H=\mu^{ab}\mathbf B_{ab}$, $S=(\det\mu/\det\gamma)^{1/4}$, so that $\mathsf H=2\delta S/S$ and $\mu=S^2\hat\mu$ with $\det\hat\mu=\det\gamma$; $\hat{\mathbf B}=\mathbf B-\frac12\mathsf H\mu$,

$$f=F-|\mathsf h|^2,\qquad J_a=(\delta+1)\mathsf h_a-2\mathbf B_a{}^b\mathsf h_b,\qquad\mathbf P=(\delta+2)F-\mathsf h^a(\delta+1)\mathsf h_a .\tag{8.2}$$

Indices are raised with $\mu$; $\nabla,\mathrm{div}$ belong to $\mu(r)$, $\hat\nabla$ to $\hat\mu(r)$ and $\mathring\nabla$ to $\gamma$. "TF" is the trace-free symmetric part. The Ricci tensor is (`prove_gnc_ricci.py`, as polynomial identities in jet variables; `check_gnc_ricci.py`, independently against a direct four-dimensional computation)

* (R1) $r^2R_{rr}=-(\delta-1)\mathsf H-|\mathbf B|^2$,
* (R2) $rR_{ra}=\frac12(\delta+\mathsf H)J_a+\nabla_b\mathbf B^b{}_a-\partial_a\mathsf H$,
* (R3) $2R_{vr}=(\delta+1+\mathsf H)\mathbf P+\mathrm{div}((\delta+1)\mathsf h)$,
* (R4) $\mathrm{TF}\,R_{ab}=\mathrm{TF}\big\{\nabla_{(a}J_{b)}-\frac12J_aJ_b+2\mathsf h^c\nabla_c\mathbf B_{ab}+f\delta\mathbf B_{ab}+(f+\delta f+\mathrm{div}\,\mathsf h+\mathsf Hf)\mathbf B_{ab}+\mathsf H\nabla_{(a}\mathsf h_{b)}+2\mathbf B^c{}_{(a}(d\mathsf h)_{b)c}-2f(\mathbf B\mathbf B)_{ab}\big\}$.

**Lemma 8.1.** *(a) $R_{rr}=0$, $R_{ra}=0$, $R_{vr}=\Lambda$ are equivalent to*
$$\delta(\delta-1)S=-\tfrac12|\hat{\mathbf B}|^2S,\tag{8.3}$$
$$\delta\big(S^2J_a-\partial_aS^2\big)=-2\hat\nabla_b(S^2\hat{\mathbf B}^b{}_a)-\mathsf H\,\partial_aS^2,\tag{8.4}$$
$$(\delta+1)(S^2\mathbf P)=S^2\big(2\Lambda-\mathrm{div}((\delta+1)\mathsf h)\big).\tag{8.5}$$
*(b) Let the coefficients in (8.1) be $C^3$ for $0<r<r_1$, let $\mu,\mathsf h,F$ tend to near-horizon data as $r\to0$ (i.e. to the values of $\mu,\mathsf h,F$ of $g_{NH}$), and let all derivatives $\delta^i\mathring\nabla^j$, $1\le i$, $i+j\le2$, of them tend to $0$ and the derivatives $\mathring\nabla^j$ converge. If (8.3)–(8.5) hold and $\mathrm{TF}\,R_{ab}=0$, then $\mathrm{Ric}(g)=\Lambda g$ for $0<r<r_1$.*

*Proof.* (a) $(\delta-1)\mathsf H+\frac12\mathsf H^2=2\delta(\delta-1)S/S$ and $|\mathbf B|^2=|\hat{\mathbf B}|^2+\frac12\mathsf H^2$ give (8.3). In two dimensions $\nabla_bT^b{}_a=S^{-2}\hat\nabla_b(S^2T^b{}_a)$ for trace-free symmetric $T$; with $\delta S^2=\mathsf HS^2$ and $S^2\partial_a\mathsf H=\delta\partial_aS^2-\mathsf H\partial_aS^2$, $2S^2$ times (R2) becomes (8.4). (R3) gives (8.5). (These identities are checked in `check_structure.py`.)

(b) Put $\mathbf E=\mathrm{Ric}-\Lambda g$. By hypothesis $\mathbf E_{rr}=\mathbf E_{ra}=\mathbf E_{vr}=0$ and $\mathbf E_{ab}=\frac12e\,\mu_{ab}$. The inverse of (8.1) is $g^{vr}=1$, $g^{rr}=-r^2f$, $g^{ra}=-r\mathsf h^a$, $g^{ab}=\mu^{ab}$, $g^{vv}=g^{va}=0$, and
$$\Gamma^\lambda_{rr}=0,\quad\Gamma^v_{ra}=\Gamma^v_{rv}=0,\quad\Gamma^v_{ab}=-\tfrac1r\mathbf B_{ab},\quad\Gamma^b_{ra}=\tfrac1r\mathbf B^b{}_a,\quad g^{\alpha\beta}\Gamma^v_{\alpha\beta}=-\tfrac1r\mathsf H .$$
The trace of $\mathbf E$ is $e$, so the contracted Bianchi identity reads $\nabla^\alpha\mathbf E_{\alpha\beta}=\frac12\partial_\beta e$. For $\beta=r$ it gives $-\frac1re\,\frac12\mathsf H=\frac12\partial_re$, i.e. $\delta(S^2e)=0$. As $r\to0$, $e$ tends to its value for the near-horizon data, which is $0$; so $e\equiv0$. For $\beta=a$, the two terms with $\mathbf B$ cancel and $\delta(S^2\mathbf E_{va})=0$; since $R_{\alpha\beta}$ is bounded in the frame $r^{-1}\partial_v,r\partial_r,\partial_a$, $\mathbf E_{va}=O(r)$, hence $\mathbf E_{va}\equiv0$. Finally $\beta=v$ gives $\delta(S^2\mathbf E_{vv})=0$, $\mathbf E_{vv}=O(r^2)$, hence $\mathbf E_{vv}\equiv0$. $\square$

**The reduced equation.** Write $\mu=S^2\gamma e^{\mathbf q}$ with $\mathbf q$ a trace-free $\gamma$-symmetric endomorphism, $\mathbf q|_{r=0}=0$; then $\hat{\mathbf B}^a{}_b=\frac12(e^{-\mathbf q}\delta e^{\mathbf q})^a{}_b$. Given $\mathbf q$ and the function $\dot S:=\partial_rS|_{r=0}$ on $S^2$, the equations (8.3)–(8.5) and

$$(\delta+1)\mathsf h_a=J_a+2\mathbf B_a{}^b\mathsf h_b,\qquad(\delta+2)F=\mathbf P+\mathsf h^a(\delta+1)\mathsf h_a\tag{8.6}$$

determine $S,J,\mathsf h,\mathbf P,F$ one after the other by integration in $r$, if one requires regularity at $r=0$, $S(0)=1$ and $J_a(0)=\mathsf h_a(0)$ as in (0.1). What remains is one equation for $\mathbf q$:

$$\mathcal E[\mathbf q]:=e^{\mathbf q/2}\,\mathrm{TF}(\mu^{-1}\mathrm{Ric})\,e^{-\mathbf q/2}=0,\qquad(\mu^{-1}\mathrm{Ric})^a{}_b=\mu^{ac}R_{cb} .\tag{8.7}$$

(The endomorphism $\mathrm{TF}(\mu^{-1}\mathrm{Ric})$ is symmetric with respect to $\mu=S^2\gamma e^{\mathbf q}$. The conjugation makes it symmetric with respect to $\gamma$, so $\mathcal E$ maps trace-free $\gamma$-symmetric endomorphisms to trace-free $\gamma$-symmetric endomorphisms.) In mixed components the term $-2f\mathbf B\mathbf B$ of (R4) cancels: $f\delta\mathbf B_{ab}-2f(\mathbf B\mathbf B)_{ab}=f\mu_{ac}\,\delta(\mathbf B^c{}_b)$.

### 8.2 Structure of the reduced equation

For $c\in\mathbb R$ let $\mathcal I_c=(\delta+c)^{-1}$, $\mathcal I_cf(r)=r^{-c}\int_0^r\rho^{c-1}f(\rho)d\rho$, for $f=O(r^\nu)$ with $\nu>-c$. $\mathcal I_c$ commutes with $\delta$ and $\mathring\nabla$, $\mathcal I_c(rf)=r\,\mathcal I_{c+1}f$, and

$$\mathcal I_c(a\,\delta f)=af-\mathcal I_c\big((\delta a+ca)f\big).\tag{8.8}$$

Let $\mathfrak A$ be the algebra of operators generated by multiplication with (tensor-valued) functions smooth on $[0,r_1]\times S^2$, by the $\mathcal I_c$ with $c\ge0$, and by the inverses $(1+\mathcal K)^{-1}$ with $\mathcal K\in r\mathfrak A$ (small for small $r_1$); let $\mathfrak A\mathcal I\subset\mathfrak A$ be the ideal of sums of products containing at least one $\mathcal I_c$. Commutators with $\delta$ and $\mathring\nabla$ map $\mathfrak A$ to $\mathfrak A$ and $\mathfrak A\mathcal I$ to $\mathfrak A\mathcal I$. We write $r\mathfrak A\{u_1,u_2,\dots\}$ for any finite sum $\sum rA_iu_i$, $A_i\in\mathfrak A$.

**Lemma 8.2 (structure).** *Let $g_1,g_2$ be of the form (8.1) with coefficients smooth on $[0,r_1]\times S^2$, with the same $\gamma,\mathsf h(0),F(0)$ and the same $\dot S=\partial_rS|_{r=0}$, and satisfying (8.3)–(8.6). Indices $1,2$ on $\mathbf q,\mu,S,\mathsf h,\dots$ refer to $g_1,g_2$. Let $w=\mathbf q_1-\mathbf q_2=O(r^\nu)$, $\nu>1$, with all derivatives, and let $\hat N$ be the trace-free part of $1-e^{-\mathbf q_1/2}e^{\mathbf q_2}e^{-\mathbf q_1/2}$, a $\gamma$-symmetric endomorphism; so $\hat N=w+r\,a\,w$ with $a$ smooth. Then*

$$\mathcal E[\mathbf q_1]-\mathcal E[\mathbf q_2]=-\tfrac12\big[\Delta_{\mu_1}-2\mathsf h_1^e\nabla_e\delta-f_1\delta^2\big]\hat N+(C_1\mathring\nabla+C_2\delta+C_3)w+r\mathfrak A\{\mathring\nabla w,\delta w,w\}+r\mathfrak A\mathcal I\,\mathring\nabla^2w ,\tag{8.9}$$

*with smooth tensors $C_i$ on $S^2$ depending only on the near-horizon data. The linearisation $\mathcal L_b$ of $\mathcal E$ at a vacuum metric $g_b$ has the same form, with all coefficients taken from $g_b$, $w$ replaced by the variation $u$ and $\hat N$ by $\hat u=u+r^2a\,u$, $a$ smooth.*

*Proof.* Let $M_i=e^{\mathbf q_i}$, $N=1-M_1^{-1}M_2$, and let $N_0$ be the trace-free part of $N$. $N_0$ is symmetric with respect to $\mu_1$, $N_0=w+r\,a\,w$, and $\hat N=e^{\mathbf q_1/2}N_0e^{-\mathbf q_1/2}$. We first prove (8.9) for $\mathrm{TF}(\mu_1^{-1}\mathrm{Ric}_1)-\mathrm{TF}(\mu_2^{-1}\mathrm{Ric}_2)$ on the left and $N_0$ instead of $\hat N$ on the right. From $\delta N=-\delta(M_1^{-1})M_2-M_1^{-1}\delta M_2$,
$$M_1^{-1}\delta M_1-M_2^{-1}\delta M_2=\delta N-\delta(M_1^{-1})(M_1-M_2)+(M_1^{-1}-M_2^{-1})\delta M_2 .$$
The left side is trace-free and $\delta M_i=O(r)$; so $\hat{\mathbf B}_1-\hat{\mathbf B}_2=\frac12\delta N_0+r\,a\,w$ (here and below $a$ denotes various smooth coefficients).

*S.* Let $s=S_1-S_2$ (difference of the two functions $S$). By (8.3) and $\hat{\mathbf B}_i=O(r)$, $\delta(\delta-1)s=ra\,\delta N_0+ra\,w+r^2a\,s$. Apply $\mathcal I_0$ with (8.8), then $\mathcal I_{-1}$ (allowed because $\nu>1$), and use $\mathcal I_{-1}(rf)=r\mathcal I_0f$: $s\in r\mathfrak A\mathcal Iw$, $\delta s\in r\mathfrak Aw$, $\mathring\nabla s\in r\mathfrak A\mathcal I\{\mathring\nabla w,w\}$.

*J.* In the difference of (8.4) the leading term is $-\hat\nabla^{(1)}_b(S_1^2\,\delta (N_0)^b{}_a)$; all other terms contain $\hat{\mathbf B}_2$, $\mathsf H_i$ or $\delta M_i$, hence a factor $r$. With (8.8), $\mathcal I_0$ of the leading term is $-\hat\nabla_b^{(1)}(S_1^2(N_0)^b{}_a)+r\mathfrak A\mathcal I\{\mathring\nabla w,w\}$. Dividing by $S_1^2$ and using the conformal formula for the divergence,
$$J_1-J_2=-\mathrm{div}_{\mu_1}N_0+r\mathfrak A\mathcal I\{\mathring\nabla w,w\}+r\mathfrak A w .$$

*$\mathsf h$, $\mathbf P$, $F$.* From (8.6), $\mathsf h_1-\mathsf h_2\in\mathfrak A\mathcal I\{\mathring\nabla w,w\}+\mathfrak Aw$ (the term $\mathcal I_1(\delta N_0\cdot\mathsf h_1)$ is integrated by parts), and then $\delta(\mathsf h_1-\mathsf h_2)\in\mathfrak A\{\mathring\nabla w,\delta w,w\}$. In (8.5), $\mathcal I_1\mathrm{div}((\delta+1)(\mathsf h_1-\mathsf h_2))$ equals $\mathrm{div}(\mathsf h_1-\mathsf h_2)$ up to terms where $\delta$ falls on a coefficient. So $\mathbf P_1-\mathbf P_2$, $F_1-F_2$, $f_1-f_2$ and $\delta(f_1-f_2)$ lie in $\mathfrak A\mathcal I\mathring\nabla^2w+\mathfrak A\{\mathring\nabla w,\delta w,w\}$.

*$\mathcal E$.* Insert this in (R4) (mixed components). Every term except $\nabla J$, $JJ$, and those linear in $\hat{\mathbf B}_1-\hat{\mathbf B}_2$ carries a factor $\mathbf B_2$ or $\mathsf H_i$, i.e. a factor $r$, and contributes to the last two groups in (8.9). The terms linear in $\hat{\mathbf B}_1-\hat{\mathbf B}_2$ give $\mathsf h_1^c\nabla_c\delta N_0+\frac12f_1\delta^2N_0$, a term $C_2\delta w$ and $r\mathfrak A\{\mathring\nabla w,\delta w,w\}$. $\mathrm{TF}\nabla J$ gives $-\mathrm{TF}\nabla_{(a}\nabla^e(N_0)_{b)e}$ and terms $C_1\mathring\nabla w$, $C_3w$ (difference of the connections and of the inverse metrics acting on $J_2$); $JJ$ gives $C_1\mathring\nabla w+C_3w$. In two dimensions $\mathrm{TF}\nabla_{(a}\nabla^e(N_0)_{b)e}=\frac12\Delta (N_0)_{ab}-\mathscr K(N_0)_{ab}$ for trace-free symmetric $N_0$, $\mathscr K$ the Gauss curvature of $\mu_1$. 

*Conjugation.* Now apply $T\mapsto e^{\mathbf q_1/2}Te^{-\mathbf q_1/2}$. It commutes with the bracket in (8.9) up to a first-order operator in $(\delta,\mathring\nabla)$ with coefficients $O(r)$, and it turns $N_0$ into $\hat N$. For the second metric $\mathcal E[\mathbf q_2]$ is defined with $\mathbf q_2$ instead of $\mathbf q_1$ in the conjugation; the difference is $r\,a\,w$ because $\mathrm{TF}(\mu_2^{-1}\mathrm{Ric}_2)=O(r)$ (at $r=0$ it is the near-horizon equation for the data (0.1)). This proves (8.9). For $\mathcal L_b$ take $\mathbf q_1=\mathbf q_b$, $\mathbf q_2=\mathbf q_b-\tau u$, $\tau\to0$: then $\hat N/\tau\to\hat u=\int_{-1/2}^{1/2}e^{\tau'\mathbf q_b}u\,e^{-\tau'\mathbf q_b}d\tau'=u+\tfrac1{24}[\mathbf q_b,[\mathbf q_b,u]]+\dots$ $\square$

(`check_structure.py` verifies the algebraic identities used here. `check_difference.py` tests the linearised form of the statement about $\mathrm{TF}(\mu^{-1}\mathrm{Ric})$ exactly: random $r$-dependent base metrics, direction $N_0=r^nY(x)e^{im\phi}$ with *symbolic* $n$ and $m$; after subtraction of $-\frac12[\dots]N_0$ the remainder is a differential operator of first order at relative order $r^0$, and at relative order $r^1$ the second derivatives appear only with a factor $(n+c)^{-1}$, as claimed.)

**The near-horizon operator.** For $g_{NH}$ the coefficients $\mu,\mathsf h,F$ in GNC do not depend on $r$ (the coordinate $r$ of (1.1) is $\hat r:=r/B$ in terms of the GNC radius $r$; the other coordinates are the same). Let $e_1=\sqrt p\,\partial_x$, $e_2=(j\sqrt p)^{-1}\partial_\phi$, $p=p_0/B$. For an axisymmetric trace-free $u$ write

$$u_{11}+iu_{12}=e^{-2i\theta}\,y(\hat r,x),\qquad\theta=\arctan(wx).$$

Then, with $\hat\delta=\hat r\partial_{\hat r}$ (`prove_gnc_linear.py`, symbolic in $w,x$ and the exponent),

$$(\mathcal L_{NH}u)_{11}+i(\mathcal L_{NH}u)_{12}=\frac{e^{-2i\theta}}{2B}\big[H_z-E\,\hat\delta(\hat\delta+1)\big]y .\tag{8.10}$$

For a base metric $g_b\in\{g_{NH},g_K\}$ (or $g_K$ with the roles of the two sides exchanged), Lemma 8.2 gives

$$\begin{aligned}
&\mathcal L_bu=\mathcal L_{NH}u+\mathcal D_bu+r\mathfrak A\{\mathring\nabla u,\delta u,u\}+r\mathfrak A\mathcal I\,\mathring\nabla^2u ,\\
&\mathcal D_bu:=-\tfrac12\big[\Delta_{\mu_b}-2\mathsf h_b^e\nabla_e\delta-f_b\delta^2\big]\hat u+\tfrac12\big[\Delta_\gamma-2\mathsf h_{NH}^e\mathring\nabla_e\delta-f_{NH}\delta^2\big]u ,
\end{aligned}\tag{8.11}$$

where $\mathcal D_b$ is a second-order operator in $(\delta,\mathring\nabla)$ with coefficients $O(r)$.

### 8.3 Weighted spaces

For $k\in\mathbb N_0$, $\nu>0$, $0<r_1\le1$ let $H^k_\nu=H^k_\nu(r_1)$ be the space of sections over $(0,r_1)\times S^2$ with
$$\|u\|_{k,\nu}^2=\sum_{i+j\le k}\int_0^{r_1}\!\!\int_{S^2}r^{-2\nu}|\delta^i\mathring\nabla^ju|^2dA_\gamma\frac{dr}r<\infty,$$
i.e. $e^{-\nu s}u\in H^k((-\infty,\log r_1)\times S^2)$, $s=\log r$. For $k\ge2$, with constants independent of $r_1$: $|\delta^i\mathring\nabla^ju|\le C\|u\|_{k,\nu}r^\nu$ for $i+j\le k-2$; $H^k_\nu\cdot H^k_{\nu'}\subset H^k_{\nu+\nu'}$; $\|\mathcal I_c\|_{H^k_\nu\to H^k_\nu}\le(\nu+c)^{-1}$ if $\nu+c>0$ (convolution in $s$); multiplication by $r\,a$, $a$ smooth, is bounded $H^k_\nu\to H^k_{\nu+1}$; and $\|u\|_{k,\nu'}\le r_1^{\nu-\nu'}\|u\|_{k,\nu}$ for $\nu'\le\nu$.

**Lemma 8.3.** *Let $k\ge2$, $\nu>1$, and let $g_b$ be $g_{NH}$, or $g_K$ on one of its two sides. There is $r_0>0$ such that the following holds for all $0<r_1\le r_0$, with constants $C$ and with a neighbourhood of $u=0$ that do not depend on $r_1$.*

*(a) For $\mathbf q=\mathbf q_b+u$ with $u$ small in $H^{k+2}_\nu$, the solution of (8.3)–(8.6) with $\dot S=\partial_rS_b|_{r=0}$ satisfies $S-S_b\in H^{k+2}_\nu$; $J-J_b,\ \mathsf h-\mathsf h_b,\ \delta(\mathsf h-\mathsf h_b)\in H^{k+1}_\nu$; $\mathbf P-\mathbf P_b,\ F-F_b,\ \delta(F-F_b)\in H^k_\nu$, all depending analytically on $u$. Let $\mathcal E[\mathbf q_b+u]=\mathcal L_bu+\mathcal N[u]$. If $1<\nu'\le\nu$, $u$ and $u'$ are small in $H^{k+2}_{\nu'}$, and $u-u'\in H^{k+2}_\nu$, then*
$$\|\mathcal N[u]-\mathcal N[u']\|_{k,\nu+\nu'}\le C\big(\|u\|_{k+2,\nu'}+\|u'\|_{k+2,\nu'}\big)\|u-u'\|_{k+2,\nu} .\tag{8.12}$$
*(b) $\|(\mathcal L_b-\mathcal L_{NH})u\|_{k,\nu+1}\le C\|u\|_{k+2,\nu}$.*

*(c) If $z\in(z_*,3)$, $\nu>0$ (here $\nu\le1$ is allowed) and $\nu\notin\{\gamma_\ell\}$, $\mathcal L_{NH}$ has on axisymmetric sections a right inverse $\mathcal R_\nu:H^k_\nu(r_1)\to H^{k+2}_\nu(r_1)$ whose norm does not depend on $r_1$.*

*Proof.* The estimates for the spaces $H^k_\nu(r_1)$ quoted above are uniform in $r_1$, and the coefficients of $g_b$ are smooth on $[0,r_0]\times S^2$; so all constants below are uniform in $r_1\le r_0$. (a) $\hat{\mathbf B}-\hat{\mathbf B}_b\in H^{k+1}_\nu$. Write (8.3) as $S-S_b=\mathcal I_{-1}\mathcal I_0R$, $R=-\frac12(|\hat{\mathbf B}|^2S-|\hat{\mathbf B}_b|^2S_b)$, and solve by iteration in $H^{k+2}_\nu$. The only point to check is $\mathring\nabla^2\mathcal I_0R\in H^k_\nu$: the critical terms are $\mathcal I_0(c\,\delta\mathring\nabla^2u)$, where $c$ is a product of $\hat{\mathbf B}$ and functions of $\mathbf q,S$, so that $\delta c\in C^\infty+H^k_\nu$; by (8.8) they equal $c\mathring\nabla^2u-\mathcal I_0(\delta c\,\mathring\nabla^2u)\in H^k_\nu$. In (8.4) the critical terms are $\mathcal I_0(c\,\delta\mathring\nabla u)$ with $c$ a function of $\mathbf q,S$, treated in the same way; so $J-J_b\in H^{k+1}_\nu$. The rest follows from (8.6), (8.5) and (8.6) again without loss: $\mathsf h-\mathsf h_b=\mathcal I_1(\dots)$ with $(\dots)\in H^{k+1}_\nu$, hence $\delta(\mathsf h-\mathsf h_b)\in H^{k+1}_\nu$; $\mathrm{div}((\delta+1)\mathsf h)$ minus its base value is in $H^k_\nu$; $F-F_b=\mathcal I_2(\dots)$ with $(\dots)\in H^k_\nu$. In (R4) each term is a product of these quantities and their admissible derivatives. All maps are compositions of bounded linear maps, convergent power series in Banach algebras and solutions of small fixed-point equations, hence analytic. Every term of $\mathcal N$ contains at least two factors that vanish for $u=0$, weights add under multiplication, and $\mathcal I_c$ preserves them; this gives (8.12). (b) is (8.11).

(c) The change of variable $r\mapsto\hat r=r/B(x)$ is a diffeomorphism of the cylinder that preserves the spaces. With $u_{11}+iu_{12}=e^{-2i\theta}y$, $L^2(S^2)$-norms of $u$ are $L^2(dx)$-norms of $y$ (as $dA_\gamma=j\,dx\,d\phi$), and (8.10) at $\hat\delta=0$ shows that $H_z$ is the restriction to axisymmetric sections of a second-order elliptic operator on $S^2$; therefore $\|u\|_{H^{j+2}(S^2)}\le C(\|H_zy\|_{H^j(S^2)}+\|y\|)$. Consider first the full cylinder. By Mellin (Fourier) transform on $\mathrm{Re}\,\varsigma=\nu$, $\varsigma=\nu+i\xi$, (8.10) becomes multiplication on the $\ell$-th eigenspace by
$$E\big[\nu_\ell-\varsigma(\varsigma+1)\big]=E(\gamma_\ell-\nu-i\xi)(\gamma_\ell+1+\nu+i\xi),\tag{8.13}$$
whose modulus is $\ge c(1+\gamma_\ell+|\xi|)^2$ if $\nu\notin\{\gamma_\ell\}$. So $\mathcal L_{NH}:H^{2}_\nu\to H^0_\nu$ is an isomorphism, and commuting with $\partial_s$ and using the elliptic estimate on $S^2$ gives $H^{k+2}_\nu\to H^k_\nu$. For $(0,r_1)$, extend the right-hand side to $(0,\infty)$ (extension operator in $s$; by translation in $s$ its norm in the weighted spaces is independent of $r_1$), invert, restrict. $\square$

### 8.4 Real-analytic metrics are axisymmetric

This is part of [#5538, Theorem 1]; nothing in this section is new. The result, Lemma 8.4, is used below to drop the assumption of axisymmetry for real-analytic metrics (in Theorem E [not included], part 2, and for the last consequence in Theorem D [not included]); in Theorem F [not included] its induction is applied to the Taylor coefficients of a $C^\infty$ metric (§12.1). Formula (8.14), the statement that follows it, and the normalised cut are also used in §§10.5, 10.6 [not included] and 12. As #5538 is not refereed, I checked the statement on which it rests with independent code.

For a trace-free $u$ that depends on $\phi$ write $u_{11}+iu_{12}=e^{-2i\theta}\sum_{m\in\mathbb Z}y_m(\hat r,x)e^{im\phi}$. Then (8.10) becomes

$$(\mathcal L_{NH}u)_{11}+i(\mathcal L_{NH}u)_{12}=\frac{e^{-2i\theta}}{2B}\sum_me^{im\phi}\Big[H_z+V_m-E\hat\delta(\hat\delta+1)-\frac{2iwm}j(2\hat\delta+1)\Big]y_m,\tag{8.14}$$

$$V_m=\frac1{p_0}\Big[\frac{m^2B^2}{j^2}+\frac{2m}j\big(B\,p_{0,x}-2B_xp_0\big)\Big]\in\mathbb R$$

(`prove_gnc_modes.py`: linearisation of (R2), (R4) for arbitrary $m$, symbolic in $w,x,m$ and the exponent). *Let $n\ge1$ be an integer and $q$ a smooth trace-free tensor on $S^2$ with $\mathcal L_{NH}(r^nq)=0$. Then $q$ is axisymmetric.* Indeed $\big[H_z+V_m-En(n+1)\big]y_m=\frac{2iwm}j(2n+1)\,y_m$ for the components $y_m$ of $B^nq$. The differential operator on the left is real and symmetric on these functions, because $p_0\,y_m'\bar y_m\to0$ at $x=\pm1$ (near $x=\pm1$, $y_m$ is $(1\mp x)^{|m\mp2|/2}$ times a smooth function). So $m\,\|y_m\|^2=0$.

**Lemma 8.4** ([#5538, Theorem 1]). *Let $z\in(0,3)$ and let $g$ be a real-analytic vacuum metric with data $z$. In GNC relative to a suitable cut the coefficients of $g$ do not depend on $\phi$, so $\partial_\phi$ is a Killing field near $\mathcal H$ that commutes with $K$.*

*Proof.* $K$ and $\mathcal H$ are analytic ([#5538, Lemma 3.1]: $(K,\nabla K)$ is parallel for an analytic connection, and $\mathcal H$ is tangent to $K^\perp$), and so are GNC relative to an analytic cut. For the cut $v=f_*$ instead of $v=0$, $B\,\mathrm{tr}_\gamma\dot\mu$ changes by $-2A f_*$, $Af_*:=\mathrm{div}_\gamma(B\mathring\nabla f_*)+k_0\partial_\phi f_*$, see §11.1. $A$ is elliptic of index $0$; $A$ and its adjoint, in which $k_0$ is replaced by $-k_0$, have only the constants as kernel (multiply by $f_*$ and integrate). So the range of $A$ consists of the functions with integral $0$, and there is an analytic $f_*$ for which $\mathrm{tr}_\gamma\dot\mu$ is a constant $\bar c$. Use GNC relative to this cut. We show by induction that the Taylor coefficients of $\mathbf q,S,\mathsf h,F$ at $r=0$ are invariant under rotations. This holds at order $0$, and $S^{(1)}=\bar c/4$. At order $n\ge1$, (8.3) (for $n\ge2$) gives the invariance of $S^{(n)}$, and (8.7) becomes $\mathcal L_{NH}(r^n\mathbf q^{(n)})=r^n\mathbf s_n$ with an invariant $\mathbf s_n$. Hence $\mathcal L_{NH}(r^n\,\mathcal L_{\partial_\phi}\mathbf q^{(n)})=0$, so $\mathcal L_{\partial_\phi}\mathbf q^{(n)}$ is axisymmetric; as its average over the rotations is $0$, it vanishes. (8.4)–(8.6) give the invariance of $\mathsf h$ and $F$ at order $n$. So $\mathcal L_{\partial_\phi}g$ vanishes to infinite order at $r=0$, and by analyticity it is zero. $\square$

## 9. Proof of Theorem B

This section contains parts 1 and 2; part 3 [not included] is proved in §10.6 [not included].

Fix $z\in(z_*,3)$, $g_b\in\{g_{NH},g_K\}$ and $\ell$ with $\gamma_\ell>2$. Choose
$$\nu\in\big(\gamma_\ell,\ \min(\gamma_{\ell+1},\gamma_\ell+1,2\gamma_\ell)\big),\qquad\nu_0\in(1,\gamma_\ell)\ \text{ with }\ \nu_0+1>\nu,\ 2\nu_0>\nu,\qquad k=\lceil\gamma_\ell\rceil+2 .$$
Let $\mathfrak m_\ell$ be the trace-free tensor on $S^2$ with

$$(\mathfrak m_\ell)_{11}+i(\mathfrak m_\ell)_{12}=B^{-\gamma_\ell}e^{-2i\theta}y_\ell .\tag{9.1}$$

For $\varepsilon\in\mathbb C$ and a trace-free tensor $\mathfrak m$ we denote by $\varepsilon\mathfrak m$ the real trace-free tensor with $(\varepsilon\mathfrak m)_{11}+i(\varepsilon\mathfrak m)_{12}=\varepsilon(\mathfrak m_{11}+i\mathfrak m_{12})$. Let $u_0=\varepsilon r^{\gamma_\ell}\mathfrak m_\ell$; in the notation of (8.10), $y=\varepsilon\hat r^{\gamma_\ell}y_\ell$, $\hat r=r/B$. $\mathfrak m_\ell$ is a smooth trace-free tensor on $S^2$ because $y_\ell=(1-x^2)\cdot$analytic. By (8.10), $\mathcal L_{NH}u_0=0$, and $\|u_0\|_{k+2,\nu_0}\le C|\varepsilon|\,r_1^{\gamma_\ell-\nu_0}$.

**Existence for $r>0$.** We solve $\mathcal E[\mathbf q_b+u_0+\tilde u]=0$, $\tilde u\in H^{k+2}_\nu(r_1)$ axisymmetric, in the form
$$\tilde u=-\mathcal R_\nu\big[(\mathcal L_b-\mathcal L_{NH})(u_0+\tilde u)+\mathcal N[u_0+\tilde u]\big]=:\Phi(\tilde u).$$
By Lemma 8.3 and $\|\cdot\|_{k,\nu}\le r_1^{\nu'-\nu}\|\cdot\|_{k,\nu'}$ for $\nu'\ge\nu$,
$$\|(\mathcal L_b-\mathcal L_{NH})u_0\|_{k,\nu}\le Cr_1^{\nu_0+1-\nu}\|u_0\|_{k+2,\nu_0}\le C|\varepsilon|r_1^{\gamma_\ell+1-\nu},\qquad\|(\mathcal L_b-\mathcal L_{NH})\tilde u\|_{k,\nu}\le Cr_1\|\tilde u\|_{k+2,\nu},$$
$$\|\mathcal N[u_0+\tilde u]\|_{k,\nu}\le Cr_1^{2\nu_0-\nu}\|u_0+\tilde u\|^2_{k+2,\nu_0}\le C\big(|\varepsilon|^2r_1^{2\gamma_\ell-\nu}+r_1^{\nu}\|\tilde u\|_{k+2,\nu}^2\big),$$
and similarly for differences by (8.12). All exponents of $r_1$ are positive. So for $r_1$ small and all $|\varepsilon|\le1$, $\Phi$ is a contraction of the ball $\|\tilde u\|_{k+2,\nu}\le|\varepsilon|$. The fixed point gives $\mathcal E=0$, and with (8.3)–(8.6) and Lemma 8.1(b) (its hypotheses hold: the coefficients are $C^{k-2}$ in $r>0$, $k\ge5$, and the differences from $g_b$ and their derivatives $\delta^i\mathring\nabla^j$ are $O(r^{\nu_0})$) a metric $g_\varepsilon$ with $\mathrm{Ric}=\Lambda g$ on $0<r<r_1$.

**Regularity at $\mathcal H$.** $u=u_0+\tilde u$ satisfies $|\delta^i\mathring\nabla^ju|\le C|\varepsilon|r^{\gamma_\ell}$ for $i+j\le k$. Going through (8.3)–(8.6) once more in the spaces of functions with $|\delta^i\mathring\nabla^jf|\le Cr^{\gamma_\ell}$ (on which $\mathcal I_c$ is bounded), $S-S_b$, $\mathsf h-\mathsf h_b$ and $F-F_b$ satisfy the same bounds for $i+j\le k-2=\lceil\gamma_\ell\rceil$. Since $\partial_r^i=r^{-i}\delta(\delta-1)\cdots(\delta-i+1)$, the derivatives $\partial_r^i\mathring\nabla^j$ of all these differences are $O(r^{\gamma_\ell-i})$ and tend to $0$ for $i+j\le m=\lceil\gamma_\ell\rceil-1<\gamma_\ell$. So setting $g_\varepsilon=g_b$ for $r\le0$ defines a metric of class $C^m$ on $\{|r|<r_1\}$. As $m\ge2$, the Einstein equation holds everywhere by continuity; the data on $\mathcal H$ are those of $g_b$. Moreover $\mu_\varepsilon-\mu_b=\varepsilon r^{\gamma_\ell}\mathfrak m_\ell+O(r^{\gamma_\ell+\delta'})$, $\delta'=\min(\nu-\gamma_\ell,1)$, as claimed.

**$g_\varepsilon$ is not of Petrov type D.** For (8.1), $r^2R_{rarb}=-\frac12(\delta^2-\delta)\mu_{ab}+(\mathbf B\mu^{-1}\mathbf B)_{ab}$. At $g_{NH}$ its first variation in the direction $r^{\gamma_\ell}\mathfrak m_\ell$ is $-\frac12\gamma_\ell(\gamma_\ell-1)r^{\gamma_\ell}\mathfrak m_\ell$. Now take the principal null frame of the type D metric $g_b$ — for $g_{NH}$, $l\propto\partial_r$ — and correct it by $O(r^{\gamma_\ell})$ to a null frame of $g_\varepsilon$, everything measured in scale-invariant frames. As in the proof of Proposition 5.2,
$$\Psi_0=r^{\gamma_\ell}(\psi_0(x)+o(1)),\quad\Psi_1,\Psi_3,\Psi_4=O(r^{\gamma_\ell}),\quad\Psi_2\to-M/(1\mp iwx)^3\ne0,$$
where $|\psi_0|=c\,\gamma_\ell(\gamma_\ell-1)|\varepsilon||\mathfrak m_\ell|$, $c>0$, vanishes only at the finitely many zeros of $y_\ell$. Fix $x$ with $\psi_0(x)\neq0$ and suppose that $g_\varepsilon$ were of type D (or N or O) at points $(r_i,x)$, $r_i\to0$. Then $\Psi_0+4\Psi_1\zeta+6\Psi_2\zeta^2+4\Psi_3\zeta^3+\Psi_4\zeta^4=(\mathsf a\zeta^2+\mathsf b\zeta+\mathsf c)^2$, so $\mathsf c^2=\Psi_0$, $\mathsf b=2\Psi_1/\mathsf c=O(r_i^{\gamma_\ell/2})$, $2\mathsf a\mathsf c=6\Psi_2-\mathsf b^2\to6\Psi_2\ne0$, hence $|\mathsf a|\to\infty$, contradicting $\mathsf a^2=\Psi_4\to0$. So near every point of $\mathcal H$ there are points where $g_\varepsilon$ is not of type D, and no neighbourhood of a point of $\mathcal H$ is isometric to an open subset of $g_K$ or $g_{NH}$. $\square$

**Resonances: the coefficient of order $n_0$ is free in every class $C^N$.**

**Proposition 9.1.** *Let $z\in\mathcal R$, $\gamma_{\ell_0}(z)=n_0\in\mathbb N$, $g_b\in\{g_{NH},g_K\}$, and let $N\ge n_0$ be an integer such that no $\gamma_\ell(z)$ is an integer in $(n_0,N]$. For $\varepsilon\in\mathbb C$, $0<|\varepsilon|\le1$, there is an axisymmetric vacuum metric $g_\varepsilon$ with data $z$, of class $C^N$ on $|r|<r_1$ (both sides of $\mathcal H$), with*
$$\mu_\varepsilon=\mu_b+\varepsilon\,r^{n_0}\,\mathfrak m_{\ell_0}(x)+O(|r|^{n_0+\delta'}),\qquad\delta'>0,$$
*where $\delta'=1$ if $N>n_0$. Near no point of $\mathcal H$ is it isometric to $g_K$ or $g_{NH}$.*

*Proof.* We first solve $\mathcal E=0$ up to order $r^N$ by a polynomial $u_{app}=\varepsilon r^{n_0}\mathfrak m_{\ell_0}+\sum_{n_0<n\le N}r^nu_n(x)$: at order $r^{n_0}$ the only contribution to $\mathcal E[\mathbf q_b+u_{app}]$ is $\mathcal L_{NH}(\varepsilon r^{n_0}\mathfrak m_{\ell_0})=0$, and at order $r^n$, $n_0<n\le N$, we get $\mathcal L_{NH}(r^nu_n)=r^n\cdot$(smooth known section), i.e. by (8.10) an equation $[H_z-En(n+1)]y=\dots$, which is uniquely solvable because $n\notin\{\gamma_\ell\}$. $\mathbf q_b+u_{app}$ is smooth across $r=0$, and so are the functions $S,J,\mathsf h,\mathbf P,F$ defined from it by (8.3)–(8.6) (on power series $\mathcal I_cr^n=r^n/(n+c)$ on both sides). Let $\nu\in(N,N+1)$, $\nu\notin\{\gamma_\ell\}$, $k=N+3$. On each side of $\mathcal H$ we have $\|\mathcal E[\mathbf q_b+u_{app}]\|_{k,\nu}\le Cr_1^{N+1-\nu}$, and we solve
$$\tilde u=-\mathcal R_\nu\big[\mathcal E[\mathbf q_b+u_{app}]+(\mathcal L_b-\mathcal L_{NH})\tilde u+\mathcal N[u_{app}+\tilde u]-\mathcal N[u_{app}]\big]$$
in the ball $\|\tilde u\|_{k+2,\nu}\le1$: by Lemma 8.3(b) and (8.12) with $1<\nu'<n_0$ the right-hand side is a contraction for small $r_1$. As in the proof of Theorem B, $\mathcal E[\mathbf q_b+u_{app}+\tilde u]=0$ gives a vacuum metric on each side, whose coefficients differ from those defined by $\mathbf q_b+u_{app}$ by functions $f$ with $|\delta^i\mathring\nabla^jf|\le C|r|^\nu$, $i+j\le k-2$. Since $\nu>N\ge n_0$, $g_\varepsilon$ is of class $C^N$ across $r=0$, and $\tilde u=O(|r|^\nu)$ is of higher order than $r^{n_0}$. The last statement is proved as for Theorem B (with $\gamma_\ell$ replaced by $n_0\ge2$). $\square$

So at $z\in\mathcal R$ no argument that uses only finitely many transversal derivatives can restore uniqueness (as long as no second exponent $\gamma_\ell(z)$ is an integer). If $n_0$ is the only integer among the $\gamma_\ell(z)$, the polynomials $u_{app}$ are the partial sums of a formal power series, which solves $\mathcal E=0$ to all orders. By Theorem E [not included] a $C^\infty$ axisymmetric metric with this expansion exists if and only if the series *converges*. This is the small-divisor problem of Part I. (At $z_{2,3}$ and $z_{3,2}$, $n_0$ is the only integer $\le10^{980}$ among the $\gamma_\ell$, by Proposition 7.3.)

*[Omitted from this document: the remarks at the end of §9 (prior work is discussed in Part I), §10 (Theorem C, Theorem B part 3, Propositions 10.3, 10.5, 10.6, Corollary 10.7; not part of this submission).]*

## 11. Proofs of Theorems D and E

*[Omitted from this document: the introduction of §11 (Theorem D).]*

### 11.1 Normalisation of the cut

Let $\mathsf m$ be the axial Killing field: tangent to $\mathcal H$, commuting with $K$, with $2\pi$-periodic flow $\Phi_\varphi$. It induces a Killing field of $(S^2,\gamma)$, $S^2=\mathcal H/\mathbb R$, which is not zero, because otherwise $\mathsf m=f_0K$ on $\mathcal H$ and the flow would not be periodic. For $z>0$ the only Killing fields of $\gamma$ are the multiples of $\partial_\phi$, so $\mathsf m$ induces $n\partial_\phi$ with an integer $n\ne0$. Divide $\mathsf m$ by $n$; then it induces $\partial_\phi$, and its flow $\Phi_\varphi$ is still periodic, with a period $T\in2\pi\mathbb N$. If $\bar v$ is a function on $\mathcal H$ with $K\bar v=1$, its average $T^{-1}\int_0^T\bar v\circ\Phi_\varphi\,d\varphi$ has the same property and is invariant; its zero set is an invariant cut. In GNC relative to an invariant cut $\mathsf m=\partial_\phi$, and the coefficients (8.1) do not depend on $\phi$.

Let $\dot\mu=\partial_r\mu|_{r=0}$ in such coordinates. For the cut $v=f_*$, $f_*\in C^\infty(S^2)$, instead of $v=0$, $\mathrm{tr}_\gamma\dot\mu$ changes to
$$\mathrm{tr}_\gamma\dot\mu-2(\Delta_\gamma f_*-\mathsf h\cdot\mathring\nabla f_*)\ \ \Big(=\mathrm{tr}_\gamma\dot\mu-\frac2B\,(p_0f_*')'\ \text{ if }f_*=f_*(x)\Big)\tag{11.1}$$
(verified for an arbitrary metric in GNC and an arbitrary $f_*$ in `check_compact.py`, item 5, and for $g_K$ and $g_{NH}$ also in `check_trace_mode.py`: the new null normal is $N'=\partial_r-\mathring\nabla f_*-\frac12|\mathring\nabla f_*|^2K$, and $\mathcal L_{N'}g$ on the tangent vectors $\partial_a+\partial_af_*K$ of the new cut equals $\dot\mu-2\mathring\nabla\mathring\nabla f_*+2\mathsf h_{(a}\partial_{b)}f_*$, terms quadratic in $f_*$ being absent because on $\mathcal H$ the field $K$ is orthogonal to $T\mathcal H$ and $\nabla_KK=0$). The functions $(p_0f_*')'$, $f_*$ smooth and axisymmetric, are all smooth functions of $x$ with integral $0$ over $[-1,1]$. So there is a cut, unique up to $v\to v+$ const, with
$$\mathrm{tr}_\gamma\dot\mu=\bar c:=\frac{\int_{-1}^1B\,\mathrm{tr}_\gamma\dot\mu\,dx}{\int_{-1}^1B\,dx}=\text{const}.\tag{11.2}$$
It is also unique among all cuts: since $\mathsf h^\phi=-k_0/B$, one has $B(\Delta_\gamma f_*-\mathsf h\cdot\mathring\nabla f_*)=\mathrm{div}_\gamma(B\mathring\nabla f_*)+k_0\partial_\phi f_*$; if this equals $cB$ with a constant $c$, integration over $S^2$ gives $c=0$, and multiplication by $f_*$ and integration gives $\int B|\mathring\nabla f_*|^2=0$. From now on GNC are relative to this *normalised cut*. Then $\dot S=\partial_rS|_{r=0}=\bar c/4$ is a constant.

*[Omitted from this document: §§11.2-11.5 (the proof of Theorem D).]*

### 11.6 Consequences

*[Omitted from this document: the first three paragraphs of §11.6 (consequences of Theorem D for $C^\infty$ metrics; among them the rescaling $(v,r)\to(v/\epsilon',\epsilon'r)$ and the reflection $(v,r)\to(-v,-r)$, which change $\bar c$ to $\epsilon'^{\pm1}\bar c$ and $-\bar c$; these are the transformations meant by "as above" below).]*

*Petrov type, every $z\in(z_*,3)$.* Let $g$ be as in Theorem D [not included] and not isometric to $g_K$ or $g_{NH}$ near $\mathcal H$. After a transformation as above, $g$ has the same $\bar c$ as $g_b\in\{g_{NH},g_K\}$. The Taylor series of $\mathbf q$ and $\mathbf q_b$ are different; let $n$ be the lowest order at which they differ. (8.7) at order $n$ gives $\mathcal L_{NH}\big(r^n(\mathbf q^{(n)}-\mathbf q_b^{(n)})\big)=0$. By (8.10), $n=\gamma_\ell(z)$ for some $\ell\ge2$, and $\mathbf q^{(n)}-\mathbf q_b^{(n)}=\varepsilon\,\mathfrak m_\ell$ with $\varepsilon\in\mathbb C\setminus\{0\}$, in the notation of §9. In scale-invariant frames $g-g_b=O(r^n)$.

The metric $g$ is circular. Indeed, let $\xi_1=K$, $\xi_2=\partial_\phi$. The functions $\star(\xi_1^\flat\wedge\xi_2^\flat\wedge d\xi_i^\flat)$ are constant, because $d\star d\xi_i^\flat$ is a multiple of $\star\mathrm{Ric}(\xi_i)=\Lambda\star\xi_i^\flat$ and $\xi_1,\xi_2$ commute, and they vanish at $x=\pm1$. So for small $r\neq0$, $|x|<1$, where $W=\mathrm{span}(\xi_1,\xi_2)$ is a Lorentzian plane, the planes $W^\perp$ are tangent to surfaces, and for each point $p$ there is an isometry of a neighbourhood which fixes $p$ and acts on the tangent space as $\varrho=-1$ on $W$, $\varrho=+1$ on $W^\perp$. The same holds for $g_b$ with $\varrho_b=\varrho+O(r^n)$. The principal null directions of $g_b$ are not contained in $W$ or in $W^\perp$; so $\varrho_b$ interchanges them. Now let $l$ be a null vector of $g$ that differs by $O(r^n)$ from a principal null vector of $g_b$, let $l'$ be a multiple of $\varrho l$, and complete $l,l'$ to a null frame $(l,l',m,\bar m)$ with $\varrho m=-\bar m$. It differs by $O(r^n)$ from a principal null frame of $g_b$. The Weyl tensor of $g$ is invariant under $\varrho$, hence $\Psi_4=\Psi_0$ up to a positive factor. As in §9, $\Psi_0=r^n(\psi_0(x)+o(1))$, where $\psi_0(x)\ne0$ if $y_\ell(x)\neq0$, further $\Psi_1,\Psi_3=O(r^n)$ and $\Psi_2\to-M(1\mp iwx)^{-3}$, and so, as in Proposition 5.2,
$$\mathsf I^3-27\mathsf J^2=81\Psi_2^4\Psi_0\Psi_4+O(r^{3n})=r^{2n}G(r,x),\qquad G(0,x)\neq0\ \text{ if }\ y_\ell(x)\neq0 .$$
By Theorem D [not included] the left-hand side is analytic in $(r,x)$ for small $|r|$ and $|x|<1$ (frame $r^{-1}\partial_v,r\partial_r,e_1,e_2$), hence so is $G$. So $g$ is of type I at all points with $r\ne0$ small enough and $x$ in any given compact set without zeros of $y_\ell$, and by analyticity on an open dense subset of a neighbourhood of $\mathcal H$. $\square$

*[Omitted from this document: §11.7 (Theorem E) and §11.8.]*

## 12. Theorems F and P: smooth metrics without axisymmetry

*[Omitted from this document: the introduction of §12 (Theorem F).]*

### 12.1 The family $g_c$ and the gauge

For $c\in\mathbb R$ let $\hat r=1+c\rho$, $\varrho^2=\hat r^2+zx^2$, $\hat E(y)=E-\frac\lambda3(4y+y^2)$, $\mathsf D(\rho)=\rho^2\hat E(c\rho)$ and

$$g_c=-\frac{\mathsf D}{\varrho^2}\varpi^2+2\varpi\,d\rho+\frac{\varrho^2}{p_0}dx^2+\frac{p_0}{\varrho^2}\chi^2,\qquad\varpi=B\,dv+\frac{cwj}{1+z}(1-x^2)d\phi,\quad\chi=\frac{j(\hat r^2+z)}{1+z}d\phi-w\rho(2+c\rho)dv .\tag{12.1}$$

$g_0$ is $g_{NH}$ in the form (1.1) with $r=\rho$. For $c\ne0$ (12.1) arises from (1.2) by $\hat r=1+c\rho$ and $v\to v/c$, because $\Delta=(\hat r-1)^2\hat E(\hat r-1)$. So the $g_c$ are vacuum metrics with data $z$, $K=\partial_v$, and $(v,\rho,x,\phi)\mapsto(-v,-\rho,x,\phi)$ is an isometry of $g_c$ onto $g_{-c}$. *For $c<0$ the side $\rho\ge0$ is the side $\hat r\le1$ of $g_K$.* The sign of $c$ matters only in (12.9) [not included]: $c\le0$ is assumed in Lemma 12.3 [not included] and in the proof of parts 1 and 2 of Theorem F [not included], $c>0$ in Lemma 12.4 [not included] and in the proof of part 4. All other statements in §§12.1–12.4 hold for every $c$. Further $0\le\rho\le\rho_1$, and $\rho_1\le1$ is so small that $\hat r\ge\frac12$ and $\frac E2\le\hat E(c\rho)\le2E$.

*[Omitted from this document: Lemma 12.1 and its proof (Theorem F).]*

*For $z\notin\mathcal R$ the hypothesis of Lemma 12.1 [not included] holds automatically*, with $c=\frac1{12}(1+z)(3+z)\,\bar c$, where
$$\bar c=\frac{\int_{S^2}B\,\mathrm{tr}_\gamma\partial_r\mu|_{r=0}\,dA_\gamma}{\int_{S^2}B\,dA_\gamma}\tag{12.2}$$
does not depend on the cut (see the proof of Lemma 8.4). Indeed, as in that proof there is a smooth cut (by elliptic regularity) with $\mathrm{tr}_\gamma\dot\mu=\bar c$ constant, and the induction there uses only the Taylor coefficients at $r=0$; so these are invariant under rotations. By (8.10) the coefficient $\mathbf q^{(n)}$ is then a solution of $(H_z-En(n+1))y=s_n$, with $s_n$ determined by the coefficients of lower order, and the solution is unique because $n\ne\gamma_\ell$ for all $\ell$. So all Taylor coefficients of $g$ are determined by $\bar c$. For $g_c$ we have $\bar c=12c/((1+z)(3+z))$ (`check_trace_mode.py` for $c=1$, and scaling).

### 12.2 Teukolsky's equation with a source

Let $n=\partial_\rho$, $\zeta=\hat r-iwx$, $\beta=c/\zeta=\partial_\rho\log\zeta$, and
$$Z=\partial_x+\frac{iB}{jp_0}\partial_\phi-\frac{icw(1-x^2)}{(1+z)p_0}\partial_v,\qquad L=\frac1{\varrho^2}\Big(\frac{\hat r^2+z}{1+z}\partial_v+\frac{w\rho(2+c\rho)}j\partial_\phi\Big).$$
Then $\varpi(Z)=0$, $g_c(Z,Z)=0$, $g_c(Z,\bar Z)=2\varrho^2/p_0$, $\varpi(L)=1$, $\chi(L)=0$. The coefficients of $Z$ do not depend on $\rho$. The planes $\Pi=\ker\varpi\cap\ker d\rho$, spanned by $\mathrm{Re}\,Z$ and $\mathrm{Im}\,Z$ away from the poles, form a smooth plane field, also at the poles, and $T\mathcal M=\mathbb Rn\oplus\mathbb RL\oplus\Pi$. On $v$-independent functions $\bar Z$ acts as $\partial_x-\frac{iB}{jp_0}\partial_\phi$.

*[Omitted from this document: the rest of §12.2 (Lemma 12.2, Teukolsky's equation), and §§12.3-12.5 (Theorem F, Proposition 12.5).]*

### 12.6 Algebraically special metrics: all spins, both sides (Theorem P)

For algebraically special metrics there is a different and much shorter method. It needs no condition on the spin, on the side or on the symmetry, and no estimate (with one exception: for $z=z_*$, $\bar c=0$ part 2 [not included] uses Proposition 10.6 [not included]). Along a repeated principal null direction $\ell$ that is transversal to $\mathcal H$ the Einstein equation can be integrated in closed form, so that $g$ is determined by data of first order on $\mathcal H$, and these are unique at every spin. If the repeated direction tends to $K$ at $\mathcal H$, a reflection reduces this case to the first one.

**Theorem P.** *Let $z\in(0,3)$ and let $g$ be a vacuum metric with data $z$ on the side $0\le r<r_1$ of $\mathcal H$. No symmetry besides $K$ is assumed. Let $c=\frac1{12}(1+z)(3+z)\,\bar c$ with $\bar c$ from (12.2), and $g_c$ as in (12.1).*

1. *(Class $C^6$; the condition on the Weyl tensor is local.) Let the coefficients of $g$ in GNC be of class $C^6$, let $U$ be a one-sided neighbourhood of a point $p\in\mathcal H$, and suppose that at every point of $U\setminus\mathcal H$ a repeated principal null direction of the Weyl tensor can be chosen such that the chosen directions stay away from the direction of $K$ as the point approaches $\mathcal H$. Then $g$ is isometric near $p$ to $g_c$ on the side $\rho\ge0$, i.e. to $g_{NH}$ if $\bar c=0$, and to $g_K$ on its side $\hat r\ge1$ if $\bar c>0$ and on its side $\hat r\le1$ if $\bar c<0$. The hypothesis is satisfied if $g$ is of Petrov type D on $U\setminus\mathcal H$; and also if $z\neq z_*$ and $g$ is axisymmetric and algebraically special on $U\setminus\mathcal H$.*

*[Omitted from this document: part 2 of Theorem P (class $C^{28}$; not part of this submission).]*

In both parts only the condition on the Weyl tensor is local. The metric itself is a vacuum metric of the stated class near all of $\mathcal H$; Steps 4 and 6 [Step 6 not included] use this, and it cannot be dispensed with (Remark 4 [not included]). The numbers $6$, $20$ and $28$ are not optimal.

*For real-analytic metrics, the class of PC-5860, Steps 1–5 of the proof are sufficient.* Such a metric is axisymmetric (Lemma 8.4; [#5538, Theorem 1]). If it is algebraically special on an open set close to $\mathcal H$, it is so everywhere near $\mathcal H$ on the same side, because $\mathsf I^3-27\mathsf J^2$ is real-analytic. So for $z\ne z_*$ part 1 applies at every point of $\mathcal H$; for $z=z_*$ real-analytic metrics are unique without this condition (§0.3 [not included]). Hence at every spin a counterexample to the uniqueness asked for in PC-5860 is of type I on an open dense set. This proof does not use Theorem D [not included].

*[Omitted from this document: a paragraph on the consequences of part 2 of Theorem P, and Corollary 12.6 with its proof (not part of this submission).]*

*Proof of Theorem P. Step 1: principal null directions near $\mathcal H$.* Let $\hat n=\partial_r$, $\hat l=K-r\mathsf h^a\partial_a-\frac12r^2f\partial_r$ with $f=F-|\mathsf h|^2$, and let $\hat m$ be a complex null vector tangent to the spheres, independent of $v$, with $g(\hat m,\bar{\hat m})=1$ (locally on $S^2$). This is a null frame with $g(\hat l,\hat n)=1$. The null directions other than $[\hat l]$ are spanned by $\hat n+\bar\zeta\hat m+\zeta\bar{\hat m}-|\zeta|^2\hat l$, $\zeta\in\mathbb C$. Those among them which are principal are the zeros of
$$P(\zeta)=\hat\Psi_4+4\hat\Psi_3\zeta+6\hat\Psi_2\zeta^2+4\hat\Psi_1\zeta^3+\hat\Psi_0\zeta^4,$$
with their multiplicities, and $[\hat l]$ is a zero $\zeta=\infty$ of multiplicity $4-\deg P$. If $g$ is of class $C^k$, the Weyl scalars $\hat\Psi_i$ are of class $C^{k-2}$ up to $r=0$. *On $\mathcal H$ we have $\hat\Psi_0=\hat\Psi_1=0$; $\hat\Psi_2$ depends only on $(\gamma,\mathsf h)$, so it is $-M(1\mp iwx)^{-3}\ne0$ as for $g_{NH}$; and $\hat\Psi_3$ depends only on $(\gamma,\mathsf h,\mu^{(1)})$, $\mu^{(1)}:=\partial_r\mu|_{r=0}$* (`prove_algspecial.py data`).

Hence, if $r$ is small, two zeros of $P$ lie in a fixed compact subset of $\mathbb C$ and the other two are close to $\infty$. I call them the *transversal pair* and the *$K$-pair*, and write $P=P_TP_K$ with $P_T$ monic of degree $2$. The coefficients of both factors are as smooth as the $\hat\Psi_i$. Let $\mathsf d_T,\mathsf d_K$ be the discriminants of $P_T$ and $P_K$ (as binary quadratic forms). Since the two pairs are disjoint, near $\mathcal H$ the metric is algebraically special at a point iff $\mathsf d_T=0$ or $\mathsf d_K=0$ there, and of type D iff both vanish; the types III, N and O do not occur.

Under the hypothesis of part 1, $\mathsf d_T=0$ on $U$ if $U$ is small, by continuity also on $\mathcal H\cap U$. The double zero $\zeta_T$ of $P_T$ is the zero of $P_T'$, so it is of class $C^{k-2}$ up to $r=0$; on $\mathcal H$ it is $\zeta_T=-\hat\Psi_3/(3\hat\Psi_2)$. Let $\ell$ be the multiple of $\hat n+\bar\zeta_T\hat m+\zeta_T\bar{\hat m}-|\zeta_T|^2\hat l$ with $g(\ell,K)=1$. It is a $K$-invariant field of repeated principal null directions, of class $C^{k-2}$ up to $\mathcal H$ and transversal to $\mathcal H$.

*Step 2: the closed form.* In a null frame $(\ell,n,m)$, $g(\ell,n)=g(m,\bar m)=1$, we have $\Psi_0=\Psi_1=0\ne\Psi_2$, where $\Psi_2=C(\ell,m,n,\bar m)$ with the sign of the curvature for which $R_{ikik}>0$ on spheres. The Bianchi identities of Newman and Penrose for $\mathrm{Ric}=\Lambda g$ then contain $\kappa\Psi_2=0$ and $\sigma\Psi_2=0$. So $\ell$ is geodesic and free of shear (this is the elementary half of the Goldberg–Sachs theorem). From $\nabla_\ell\ell=f_0\ell$ we get $f_0=\ell(g(\ell,K))-g(\ell,\nabla_\ell K)=0$. Let $\mathsf e=g(\nabla_{\bar m}\ell,m)$ be the complex expansion of $\ell$; its real and imaginary parts are half of the divergence of $\ell$ and, up to sign, its twist. The third identity and Sachs' equation are
$$\ell\,\Psi_2=-3\mathsf e\Psi_2,\qquad\ell\,\mathsf e=-\mathsf e^2.\tag{12.18}$$
Let $\Sigma$ be a hypersurface transversal to $\ell$ with coordinates $y^i$, and let $(\tau,y)$ be the point that is reached from $y\in\Sigma$ on the integral curve of $\ell=\partial_\tau$ after the time $\tau$. The fields $\partial_i$ commute with $\ell$; so $\alpha_i:=g(\ell,\partial_i)$ is constant along $\ell$, and $\nabla_\ell\nabla_\ell\partial_i=\mathrm R(\ell,\partial_i)\ell$. Because of $\Psi_0=\Psi_1=0$ and $\mathrm{Ric}=\Lambda g$
$$g(\mathrm R(\ell,X)\ell,Y)=\big(\tfrac\Lambda3-2\,\mathrm{Re}\,\Psi_2\big)\,g(\ell,X)\,g(\ell,Y).$$
Hence, if the frame is chosen parallel along $\ell$, $g(\partial_i,m)$ is a linear function of $\tau$ and $\partial_\tau^2g(\partial_i,n)=(\frac\Lambda3-2\,\mathrm{Re}\,\Psi_2)\alpha_i$. Put $\beta_{ij}=g(\nabla_{\partial_i}\ell,\partial_j)$. By (12.18) $\mathsf e$ and $\Psi_2$ become $\mathsf e/(1+\tau\mathsf e)$ and $\Psi_2/(1+\tau\mathsf e)^3$ after the time $\tau$, and $\partial_\tau^2\frac{\tau^2}{1+\tau\mathsf e}=\frac2{(1+\tau\mathsf e)^3}$. So $g(\ell,\ell)=0$, $g(\ell,\partial_i)=\alpha_i$ and
$$g_{ij}(\tau,y)=g_{ij}+\tau(\beta_{ij}+\beta_{ji})+\tau^2\Big[g(\nabla_{\partial_i}\ell,\nabla_{\partial_j}\ell)+\alpha_i\alpha_j\Big(\frac\Lambda3-2\,\mathrm{Re}\,\frac{\Psi_2}{1+\tau\mathsf e}\Big)\Big],\tag{12.19}$$
where all quantities on the right are taken at $y\in\Sigma$, $\tau=0$. The vectors $\nabla_{\partial_i}\ell$ are orthogonal to $\ell$, so they are determined by $\beta,\alpha$ and $g_{ij}$, and $\mathsf e$ is determined by $\beta$ on the kernel of $\alpha$. *So near $\Sigma$ the metric is determined by the functions $g_{ij},\alpha_i,\beta_{ij},\Psi_2$ on $\Sigma$, and it is a rational function of $\tau$ for fixed $y$.* (`prove_algspecial.py closed` compares (12.19) with $g_c$ for all $z,c$, with the Kerr–NUT–(A)dS metrics for all values of their parameters, and with the Robinson–Trautman metrics with $\Lambda$, which are of type II in general.)

*Step 3: the data on $\mathcal H$.* Take $\Sigma=\mathcal H$ with coordinates $(v,y^a)$ relative to some cut, $N=\partial_r|_{\mathcal H}$, and $b^a\partial_a=\bar\zeta_T\hat m+\zeta_T\bar{\hat m}$; so $\ell=N+b^a\partial_a-\frac12|b|^2K$ on $\mathcal H$. As $\nabla_XK=-\frac12\mathsf h(X)K$ for $X\in T\mathcal H$ and $\nabla_K\ell=\nabla_\ell K$,
$$\alpha_v=1,\quad\alpha_a=b_a,\quad g_{vv}=g_{va}=0,\quad g_{ab}=\gamma_{ab},\quad\beta_{vv}=0,\quad\beta_{va}=\beta_{av}=\tfrac12\mathsf h_a,\quad\beta_{ab}=\tfrac12\mu^{(1)}_{ab}+\mathring\nabla_ab_b .\tag{12.20}$$
By Step 1 $b$ and $\Psi_2|_{\mathcal H}$ depend only on $(\gamma,\mathsf h,\mu^{(1)})$. *Therefore two vacuum metrics which satisfy the hypothesis of part 1 near $p$, and for which $(\gamma,\mathsf h,\mu^{(1)})$ agree relative to suitable cuts, are isometric near $p$*: the isometry identifies the points with the same coordinates $(\tau,v,y)$. (For $g\in C^6$ the field $\ell$ and these coordinates are of class $C^4$.)

*Step 4: the data of first order are unique at every spin.* Relative to the normalised cut (proof of Lemma 8.4) $\mathrm{tr}_\gamma\mu^{(1)}=\bar c$ is constant. (For $g\in C^6$ this cut is of class $C^6$, and $g$ is of class $C^4$ in the new GNC.) At the order $r$ the equations of §8.1 give $\mathcal L_{NH}(r\mathbf q^{(1)})=r\,\mathbf s_1$, where $\mathbf q^{(1)}$ is the trace-free part of $\mu^{(1)}$ and $\mathbf s_1$ is determined by $(\gamma,\mathsf h)$ and $\bar c$. The difference of two solutions is smooth by elliptic regularity and axisymmetric by the statement after (8.14), and for the corresponding function in (8.10) $(H_z-2E)y=0$. The potential of $H_z-2E$ is positive on $[-1,1]$ for every $z\in(0,3)$: this is the elementary estimate of $V_z-2E$ in the proof of Lemma 1.1(a), which does not use $z>z_*$. So $y=0$: *at every $z\in(0,3)$, $\mu^{(1)}$ relative to the normalised cut is determined by $\bar c$.* Hence it is the same for $g$ and for $g_c$, for which $\bar c=\frac{12c}{(1+z)(3+z)}$. As $\partial_\rho$ is a repeated principal null direction of $g_c$ transversal to $\mathcal H$, Step 3 shows that $g$ is isometric to $g_c$ near $p$.

*Step 5: type D and axisymmetric metrics.* For type D both $\mathsf d_T$ and $\mathsf d_K$ vanish on $U\setminus\mathcal H$, so the hypothesis of part 1 holds. Let now $g$ be axisymmetric and $E\neq0$. Such a metric is circular: the argument for this in §11.6 uses only the field equation, the axis and that $W=\mathrm{span}(K,\partial_\phi)$ is not degenerate, neither analyticity nor the sign of $E$. So for a point with $r>0$, $|x|<1$, at which $W$ is not degenerate, there is an isometry $\iota$ of a neighbourhood which fixes the point, with $d\iota=-1$ on $W$ and $d\iota=1$ on $W^\perp$. If $\ell$ is a repeated principal null direction at this point, so is $d\iota(\ell)$. If the two are different, $g$ is of type D there. Otherwise $\ell\in W$ or $\ell\in W^\perp$, hence $dr(\ell)=0$ or $g(\ell,K)=0$. But for small $r$ this does not happen. Indeed, in the frame $(r^{-1}\partial_v,r\partial_r,\partial_a)$ the components of $g$ and of its Weyl tensor converge for $r\to0$, uniformly on $S^2$, to those of $g_{NH}$, which do not depend on $r$. So the principal null directions converge to those of $g_{NH}$, which are spanned by $\ell_1=\rho\,\partial_\rho$ and $\ell_2=\rho^{-1}l$, $l=L+\frac{E\rho^2}{2B}\partial_\rho$ ($c=0$ in §12.2). They have $\frac1\rho d\rho(\ell_1)=1$, $g_{NH}(\ell_1,\rho^{-1}K)=B$, and $\frac1\rho d\rho(\ell_2)=\frac E{2B}$, $g_{NH}(\ell_2,\rho^{-1}K)=-\frac E2$, and all four numbers are different from $0$. Likewise the Gram determinant of $r^{-1}K$ and $\partial_\phi/|\partial_\phi|$ tends uniformly to $-\frac EB\ne0$, so $W$ is not degenerate. Hence $\mathsf d_T=0$ at all points of $U$ with small $r>0$ and $|x|<1$, and by continuity also for $|x|=1$. This completes the proof of part 1.

*[Omitted from this document: Steps 6-8 of the proof of Theorem P (part 2) and Remarks 1-4 after it (not part of this submission).]*

**Proposition 12.7 (further Killing fields).** *Let $z\in(0,3)$, and let $g$ be a vacuum metric with data $z$ on the side $0\le r<r_1$ of $\mathcal H$, of class $C^6$ in GNC ($C^{18}$ if $z=z_*$). Suppose that for small $r>0$ $g$ has a Killing field $\xi$ that is not a multiple of $K$. Then $g$ is isometric to $g_{NH}$ near $\mathcal H$, or $\xi$ is a linear combination of $K$ and an axial Killing field.*

*In particular, let $g$ be a real-analytic metric with data $z$ that is not isometric to $g_{NH}$ near $\mathcal H$. Then near every point of a neighbourhood of $\mathcal H$ the only Killing fields of $g$ are the linear combinations of $K$ and $\partial_\phi$.* So a counterexample to uniqueness has exactly two independent Killing fields, also locally.

*Proof.* A Killing field and its first derivatives satisfy a linear system of ordinary differential equations along every curve. So $\xi$ and $\nabla\xi$ extend to $\mathcal H$, and $\xi$ vanishes identically if it vanishes on $\mathcal H$ (then $\nabla_X\xi=0$ for $X\in T\mathcal H$, and $\nabla\xi=0$ because $\nabla\xi$ is antisymmetric). Let $\mathfrak g$ be the Lie algebra of all Killing fields of $g$ for small $r>0$, and suppose that $g$ is not isometric to $g_{NH}$ near $\mathcal H$.

*A remark on isometries.* Let $\psi$ be an isometry of $g$ near a cut which maps every generator of $\mathcal H$ to itself and satisfies $\psi_*K=e^sK$ with a constant $s$. (By this relation $\psi$ extends to all $v$: $\psi\circ\Phi_t=\Phi_{e^st}\circ\psi$ for the flow $\Phi_t$ of $K$.) *Then $s=0$.* Suppose that $s\neq0$; replacing $\psi$ by $\psi^{-1}$ we may assume $s>0$. In coordinates belonging to a cut, $\psi$ is $(v,y)\mapsto(e^sv+k(y),y)$ on $\mathcal H$. The fixed points $v=k/(1-e^s)$ form a cut. In GNC relative to this cut $\psi$ is $(v,r,y)\mapsto(e^sv,e^{-s}r,y)$, because it maps the null normal $N$ with $g(N,K)=1$ to $e^{-s}N$; it maps the side $r\ge0$ into itself. So $F(r,y)=F(e^{-s}r,y)=\dots=F(0,y)$, and likewise for $\mathsf h$ and $\mu$. Hence $g$ is the near-horizon geometry of its data, $g_{NH}$, which was excluded.

(i) *Fields that are tangent to $\mathcal H$.* The flow of such a field $\xi\in\mathfrak g$ preserves $\gamma$ and the direction of $K$ on $\mathcal H$. As $\gamma$ has no Killing fields besides the multiples of $\partial_\phi$, we have $\xi=fK+b\,\partial_\phi$ on $\mathcal H$, in coordinates $(v,y)$ belonging to a cut, with a function $f$ and a constant $b$.

Let $b=0$. At every point the second covariant derivative of a Killing field is a linear function of its value; so $\nabla^2_{X,Y}(fK)=f\,\nabla^2_{X,Y}K$ on $\mathcal H$ for $X,Y$ tangent to $\mathcal H$. Since $\nabla_XK=-\frac12\mathsf h(X)K$, $\mathcal H$ is totally geodesic, i.e. $\nabla_XY$ is tangent to $\mathcal H$, and we get
$$X(Yf)-(\nabla_XY)f=\tfrac12\big[\mathsf h(X)\,Yf+\mathsf h(Y)\,Xf\big].\tag{12.26}$$
For $X=Y=K$ and for $X=K$, $Y=\partial_a$ it says $K(Kf)=0$ and $\partial_a(Kf)=0$; so $f=\kappa'v+f_0(y)$ with a constant $\kappa'$. Then $[K,\xi]=\kappa'K$ on $\mathcal H$, hence everywhere, and the flow of $\xi$ multiplies $K$ by constants. By the remark $\kappa'=0$. The trace of (12.26) over the sphere is $\Delta_\gamma f=\mathsf h\cdot\mathring\nabla f$, so $f$ is constant by the maximum principle, and $\xi=fK$ everywhere.

Let $b\ne0$, without loss of generality $b=1$. $[K,\xi]$ is a multiple of $K$ on $\mathcal H$, so $[K,\xi]=\chi K$ with a constant $\chi$ by the case $b=0$. Hence $f=\chi v+f_0(y)$, and the flow of $\xi$ on $\mathcal H$ is complete. So near every compact part of $\mathcal H$ the flow at the time $2\pi$ is defined; call it $\Phi$. It maps every generator of $\mathcal H$ to itself and multiplies $K$ by $e^{2\pi\chi}$ or $e^{-2\pi\chi}$. By the remark $\chi=0$, and $\Phi$ is $(v,y)\mapsto(v+h_0(y),y)$ on $\mathcal H$. It maps the cut $v=0$ to the cut $v=h_0$; so (11.1) gives $\Delta_\gamma h_0=\mathsf h\cdot\mathring\nabla h_0$, and $h_0$ is constant. The flow of $\xi-\frac{h_0}{2\pi}K$ at the time $2\pi$ is the identity on $\mathcal H$ and preserves $K$; so it is the identity, and $\xi-\frac{h_0}{2\pi}K$ is an axial Killing field.

(ii) *Fields that are not tangent to $\mathcal H$ do not exist.* Let $\xi\in\mathfrak g$ and $\eta=g(\xi,K)|_{\mathcal H}\not\equiv0$. For $X$ tangent to $\mathcal H$ we have $X\eta=-g(\nabla_K\xi,X)-\frac12\mathsf h(X)\eta$ and $g([K,\xi],X)=g(\nabla_K\xi,X)-\frac12\mathsf h(X)\eta$, hence
$$g([K,\xi],X)=-d\eta(X)-\eta\,\mathsf h(X).\tag{12.27}$$
We have $\mathsf h(K)=0$ and $K\eta=-g(\nabla_K\xi,K)=0$; so $[K,\xi]$ is tangent to $\mathcal H$, and by (i) it is $fK+b\,\partial_\phi$ there. So $\eta$ is a function on $S^2$ with $d\eta+\eta\,\mathsf h=-b\,(\partial_\phi)^\flat$. By (0.1) also $dB+B\,\mathsf h=-k_0(\partial_\phi)^\flat$. So $u=\eta-\frac b{k_0}B$ satisfies $du=-u\,\mathsf h$, and $u=0$, because otherwise $u$ would have no zeros and $\mathsf h=-d\log|u|$ would be closed. Hence $\eta=\frac b{k_0}B$ with $b\ne0$; it has no zeros, i.e. $\xi$ is transversal to $\mathcal H$ everywhere. By (i) $[K,\xi]=\mathsf cK+b\,\mathsf m$ with a constant $\mathsf c$ and an axial Killing field $\mathsf m$ that induces $\partial_\phi$ on $S^2$. We may replace $\xi$ by its average over the flow of $\mathsf m$; this does not change $\eta$ and $[K,\xi]$, and now $[\mathsf m,\xi]=0$.

*Let $z\neq z_*$.* In GNC relative to an invariant cut (§11.1) $\mathsf m=\partial_\phi$. It vanishes on the axis $\{x=1\}$, so $\xi$ is tangent to this surface, and there $\xi\big(g(K,K)\big)=2g([\xi,K],K)=-2\mathsf c\,g(K,K)$. As $g(K,K)=0$ on $\mathcal H$ and $\xi$ is transversal to $\mathcal H$, it follows that $g(K,K)=0$ on the axis for small $r$. But $g(K,K)=r^2F$, and by (8.5), (8.6) $F|_{r=0}=\Lambda-\frac12\mathrm{div}_\gamma\mathsf h+\frac12|\mathsf h|^2$ is the same function as for $g_{NH}$, with the value $-\frac E{1+z}\neq0$ at $x=1$. This is a contradiction.

*Let $z=z_*$.* On $\mathcal H$ the components of $\mathcal L_\xi g=0$ along a cut $v=$ const are $\eta\,\partial_r\mu_{ab}+(\mathcal L_{\xi^\top}\gamma)_{ab}=0$, where $\xi^\top$ is the $S^2$-part of $\xi$. Take the trace with $\gamma$ and integrate over $S^2$: as $\eta$ is a multiple of $B$, this gives $\bar c=0$ in (12.2). By Proposition 10.6 [not included], for which $C^{18}$ is enough if $\bar c=0$, $g$ is isometric to $g_{NH}$ near $\mathcal H$, a contradiction.

So all fields in $\mathfrak g$ are tangent to $\mathcal H$, and (i) proves the first claim.

*Real-analytic metrics.* By §8.4 $g$ has the axial Killing field $\partial_\phi$. By analyticity it is on neither side of $\mathcal H$ isometric to $g_{NH}$. A Killing field given near one point extends to a neighbourhood $\mathbb R\times(-r_2,r_2)\times S^2$ of $\mathcal H$, which is simply connected (Nomizu's theorem). By what was proved it is tangent to $\mathcal H$, and by (i), case $b=0$, applied to $\xi-b\,\partial_\phi$, it is a linear combination of $K$ and $\partial_\phi$. $\square$

*Remarks.* (a) The argument for (ii) is due to reader (y), see §14 [not included]. My first proof was different: the flow of a field $\xi$ that is transversal to $\mathcal H$ carries $\mathcal H$, on which $K$ spans a repeated principal null direction ($\hat\Psi_0=\hat\Psi_1=0$, Step 1), over a neighbourhood. So $g$ is algebraically special there, and by Theorem P it is $g_K$ or $g_{NH}$; but all Killing fields of $g_K$ are tangent to $\mathcal H$, because the invariant $\Psi_2=-M(\hat r\mp iwx)^{-3}$ determines $\hat r$ locally. This needs the class of Theorem P. (b) $g_{NH}$ has, with the coordinate $r$ of (1.1), the additional Killing field $v\partial_v-r\partial_r$, for which $\kappa'=1$. It also has $\frac12v^2\partial_v-(vr+\frac1E)\partial_r-\frac{k_0}Ev\,\partial_\phi$, with $\eta=-B/E$ and $b=-k_0/E$, if $E\ne0$, and $\partial_r+k_0v\,\partial_\phi$, with $\eta=B$ and $b=k_0$, if $E=0$. (c) `check_compact.py` verifies the identities behind (12.26), (12.27) and the formula for $\mathcal L_\xi g$ for an arbitrary metric in GNC, and the statements in (b).

*[Omitted from this document: §§12.7, 12.8 (Propositions 12.8, 12.9), §13 (list of computations; see Part I §I.6 and verify/), §14 (self-review; see Part I §I.5), §15 (relation to earlier work; see Part I §I.4) and the references of the write-up (see the references of Part I, which contain every work cited in Part II).]*
