# PC-3937, partial result: a proposed proof of the ALH Riemannian Penrose inequality with Kottler rigidity for toroidal and higher-genus conformal infinity ($k=0,-1$; smooth $g$; outermost in the sense of (H3))

**Status.** Partial result. A proposed proof (status: argued; unrefereed; some analytic estimates only sketched), written by an AI system. The sketched estimates lie on its critical path (Section I.3). The spherical case $k=1$ is **not** proved here.

**How this document is built.** Part I was written while this submission was prepared, by Claude Code agents (Claude Opus 5.5) supervised by the human. It states the claimed results and the status of each step, and it lists what is not claimed, prior work and how the work was checked. Appendix A, at the end of Part I, was added in revision 1, after the AI verification report on the issue, by a further review agent (Claude Opus 5.5), not by the solver (§I.8). It writes out the estimates of step S4 that §3 only sketches. Revision 1 does not change Part II. Part II copies, verbatim, the sections of the solver's write-up on which the claimed results depend. The solver was GPT-6.2 Astra in the Codex CLI, in an autonomous 24-hour run. In Part I, "§2", "(8)" and "the Appendix" refer to Part II. `verify/` is the check script folder of this package.

---

# Part I. Claimed results, status and context

## I.1 Setting

The hypotheses are those of PC-3937, with two readings made explicit ((H1) and (H3)).

- **(H1)** $(M^3,g)$ is a smooth Riemannian 3-manifold (time-symmetric initial data). It is complete, including its compact boundary $\Sigma$, and it has one end.
- **(H2)** $\Sigma$ is connected and minimal, and $\operatorname{genus}(\Sigma)=\operatorname{genus}(N)$. This hypothesis was added to the problem after challenge #2090 (Section I.7).
- **(H3)** $\Sigma$ is *outermost* in this sense: no compact smooth embedded minimal frontier in the interior encloses $\Sigma$, and this includes a frontier with several components (Part II, Statement). The problem also assumes that $\Sigma$ is outer-area-minimizing. §1 shows that (H3) already implies *strict* outer area minimization.
- **(H4)** In an end chart, $b=dr^2/(r^2+k)+r^2\hat g$, where $(N,\hat g)$ is a closed oriented surface of constant Gauss curvature $k\in\{-1,0,1\}$ and area $w$. Also $\sum_{j=0}^{2}|\nabla_b^j(g-b)|_b=O(r^{-\alpha})$ for some $\alpha>3/2$.
- **(H5)** $R_g\ge-6$, and $\int_{\rm end}\sqrt{r^2+k}\,|R_g+6|\,d\mathrm{vol}_g<\infty$.

$m$ is the Chruściel–Herzlich mass, normalized to the Kottler parameter by the flux (9) of §3. For $k=1$ it is the Lorentz norm of the future-timelike mass covector. Write $a=(|\Sigma|/w)^{1/2}$ and $F_k(a)=(ka+a^3)/2$.

**On (H1) and (H3).** The problem says only "outermost" and states decay only for two derivatives at infinity. The proof uses the reading (H3), which excludes disconnected minimal enclosures. This is the Huisken–Ilmanen-type convention, and the run states it in its Statement. If only *connected* enclosing minimal surfaces were excluded, the exclusion steps of §1 and of the Appendix would not apply, and no claim is made under that reading. The proof also uses smoothness of $g$, so (H1) assumes it.

## I.2 Claimed results

**Theorem A (product exteriors; $k=0$ or $-1$).** Assume (H1)–(H5) with $k\in\{0,-1\}$, and that $M$ is diffeomorphic to $\Sigma\times[0,\infty)$. Then
$$m\ \ge\ F_k(a)=\tfrac12\,(ka+a^3),\qquad a=(|\Sigma|/w)^{1/2}.$$
Equality holds if and only if $(M,g)$ is isometric to the Kottler exterior (1) of Part II, with cross-section $(N,\hat g)$ and $m=F_k(a)$.

**Theorem B (arbitrary compact topology; $k=0$ or $-1$).** The conclusion of Theorem A holds without the product assumption, that is, under (H1)–(H5) with $k\in\{0,-1\}$.

**Corollary C ($k=-1$).** Under the hypotheses of Theorem B with $k=-1$, one has $a>1/\sqrt3$, and hence $m>F_{-1}(1/\sqrt3)=-1/(3\sqrt3)$. The bound is not attained. Kottler exteriors with $a\downarrow1/\sqrt3$ approach it.

**Conditional statement D ($k=1$).** *If Theorem 1.3 of the October 2026 preprint [OpenAI] holds*, then the following is true. Let $(M,g)$ satisfy (H1)–(H5) with $k=1$, and let $M$ be orientable. Then the Chruściel–Herzlich mass covector is future timelike, and its Lorentz norm satisfies $m\ge F_1(a)$. Equality holds only for the Schwarzschild–anti-de Sitter exterior with horizon radius $a$. The inequality is the preprint's, transferred to the problem's pointwise decay in §3. Only the rigidity part is new, and it is conditional.

**Status of each result.**

| Result | Proof (Part II) | Status |
|---|---|---|
| Theorem A, inequality | §1 (with the degree-one remark in its second paragraph), §§2–3 | **Argued, with sketched steps on its critical path.** The argument is complete in outline and was re-derived by the review agent, which found no error. One input is only sketched: the uniform-in-$L$ estimates behind the end approximation of §3. Revision 1 writes them out in Appendix A; only AI agents have checked it. The extension of Räde's regularity and contact results to several faces with mixed prescribed phases is argued, not written out (I.3). Not refereed. |
| Theorem A, equality | §§4–6 | **Argued.** Most steps are written out. §4 uses the inequality for the perturbed metrics $g_t$ (S3–S4) and estimates for (16) of the kind sketched in S4, which Appendix A does not treat. The mass identity (19) at decay $\alpha>3/2$ and the global extension in §6 are terse. Not refereed. |
| Theorem B | as Theorem A, plus the Appendix | As Theorem A, and in addition it depends on the **topological reduction of the Appendix, which is dense and argued**. That reduction is on the critical path of Theorem B. |
| Corollary C, $a>1/\sqrt3$ | §1, last paragraph | Proved in the run (analytic). It uses only stability, Gauss–Bonnet, outer area minimization, outermostness and a one-sided CMC foliation, not the comparison. Not refereed. |
| Corollary C, $m>-1/(3\sqrt3)$ | Theorem B and $a>1/\sqrt3$ | Same status as Theorem B. |
| Statement D | §3 (last two paragraphs), §§4–6 with $k=1$ | **Conditional on Theorem 1.3 of [OpenAI]**, an unrefereed preprint (I.5). The reduction to that theorem and the rigidity argument are argued in the run. |

The split into Theorem A and Theorem B follows the review. Its mathematics is the run's own: Part II §1 says that "Sections 2 and 3 alone prove the lower bound for every metric in the question on a product exterior when $k\le0$". On a product one takes the exterior $X$ of §1 to be $M$ itself, with $j=1$. Strict outward minimization of $\Sigma$ is then the first paragraph of §1. The run gets the two remaining topological facts that Theorem A needs, separation and (3), in one sentence ("moving loops to a boundary collar and projecting a separator to the base with degree one"). This is a standard degree argument, and it is argued, not written out.

The finite-band inequality (2) in Part II's Statement is the compact step (8) of the proof. It has the status of that step and is not submitted as a separate result.

## I.3 Critical path

The step names follow the review. A referee should start with **S2, S3 and S6** and with the estimates of **S4**, which §3 sketches and Appendix A (revision 1) writes out.

| Step | Part II | Content | Status |
|---|---|---|---|
| S1 | §1 | Outermostness (H3) implies strict outer area minimization. Stability gives $3+k/a^2\ge0$. For $k=-1$, $a>1/\sqrt3$ by a one-sided CMC foliation. | Proved in the run (analytic). |
| S2 | Appendix | A finite $\mathbb F_2$-homology cover and least-volume perimeter minimizers attached to the outer lifts give the exterior $X$. In $X$ every closed connected two-sided surface in the interior separates, every separator $S$ has $\chi(S)\le\chi(\Sigma)$, which is (3), and the joint inner boundary is strictly outward minimizing. | **Argued; dense.** Needed for Theorem B only. |
| S3 | §2 | Minimizers $E_h$ of $P-h\,\mathrm{Vol}$ for $0<h<\min(H_+,2)$: nesting, a connected free boundary $S_h$ of the horizon component, (5), the stability bound (6), the barrier estimate (7), and monotonicity of $D(h,r)=\frac12(kr+(1-h^2/4)r^3)$ through jumps ((7a) and the paragraph before it). These give (8). | Proved in the run (analytic), except the regularity and contact input (external input 1), whose extension is argued. |
| S4 | §3 | End approximation (10)–(12), mass convergence, the graph cut (13), and the limits $T\to\infty$ and then $L\to\infty$. | (12), (13) and $D(H_+,b_T)\to8\bar f=m_0$ are checked by computer algebra and high-precision numerics (`verify/`). **Sketched in §3; written out in Appendix A (revision 1):** the $W^{2,q}$ and $C^1$ bounds for $u$ in (11), uniform in $L$, and the dyadic estimate of the quadratic error behind mass convergence. These are on the critical path of the inequality. Appendix A found no step that fails; only AI agents have checked it (§I.8). |
| S5 | §3, $k=1$ | The spherical inequality. | **External** (Theorem 1.3 of [OpenAI], unrefereed). Used only in Statement D. |
| S6 | §4 | At equality: the area derivative (14), the first variation (17), a static potential $V$ with $V\,\mathrm{II}=0$ and $V=0$ on the horizon, $j=1$ and $\kappa>0$. | Argued in the run for $k\le0$. It uses the inequality for the perturbed metrics $g_t$ (S3–S4) and estimates for (16) of the kind sketched in S4, which Appendix A does not treat. Conditional for $k=1$. |
| S7 | §5 | The integral identity (20) with the mass identity (19) gives $C=0$ and $K_\Sigma=k/a^2$. | Argued in the run; it starts from the potential $V$ of S6. Its computations are written out, except (19) at decay $\alpha>3/2$ for the static $V$ of (15), which is **terse**. Conditional for $k=1$, through S6. |
| S8 | §6 | The conformal Killing field $Z$ gives a warped product, then the Kottler radial equation, then Kottler with cross-section $\hat g$. | Argued in the run; it starts from S6–S7. The global extension and the identification of the cross-section are **terse**. Conditional for $k=1$, through S6. |

**One step that is not needed.** In §2 the paragraph "Two-sided local minimality strengthens (6) to $C(h,r(h))>0$ …" uses $\partial_\nu R=0$, so it needs a $C^3$ metric. The proof does not depend on it. Part II §2 says: "Using $\lambda>0$ also gives a proof from second variation alone", and (7a) "uses stability alone for the signs at singular pressures".

**External inputs.** These are cited, not reproved.

1. Räde, arXiv:2104.10120. **Lemma 4.2**: in a band $X$ with $n\le7$ and $H(\partial_\pm X)>\pm h$ there is a smooth $\mu$-bubble. **Proposition 4.6**: for constant $h\ge0$ and $H(\partial_\pm X)\ge\pm h$, every component of the boundary of a minimizer lies in the interior or agrees with a component of $\partial_-X$ or $\partial_+X$ (the contact alternative). **Lemma 4.7**: for constant $h$ a smooth minimizer exists. These are used in §1, §2 and the Appendix. The run uses them with several faces, with mixed prescribed phases on added collars, and in finite covers. It argues that these extensions are local (§2, second paragraph; Appendix, "These are local statements for perimeter …"). The review accepts this argument but asks for it to be written out.
2. Compactness and lower semicontinuity for sets of finite perimeter, and interior regularity of minimizers of $P-h\,\mathrm{Vol}$ in dimension 3 (§§1, 2 and 4, and the Appendix).
3. Local $W^{2,q}$ ($q>3$) and Schauder estimates and the maximum principle, for (11), (15) and (16).
4. Poincaré–Lefschetz duality and cup products with $\mathbb F_2$ coefficients, and covering-space theory (Appendix).
5. [OpenAI] **Proposition 6.1** (end approximation by $\phi_j^4b$ with $\phi_j=1+\alpha_j(\omega)r^{-3}+O(r^{-3-\xi})$). It is credited here, but no statement of it is used. §3, equations (10)–(12), proves its own linear version of it for the problem's pointwise two-derivative decay; Part II calls this "related to Proposition 6.1". The estimates for (11) and (12) and the mass convergence are written out in Appendix A (revision 1). The expansion (10) beyond $2L$ is argued in §3 itself. So the results for $k\le0$ (Theorems A and B and Corollary C) use no statement of [OpenAI]. [OpenAI] **Lemma 2.2** (cuts and perimeter enclosures) is used in §4 for $k=1$ only.
6. [OpenAI] **Theorem 1.3**, for $k=1$ only (I.5).
7. The Chruściel–Herzlich mass [CH], with the normalization of [GWWX, (1.6)].

## I.4 Genus matching

Genus matching (H2) enters the proof at the steps that the counterexample of challenge #2090 would break. That example is a point blow-up of a Horowitz–Myers soliton: it has toroidal infinity, a small spherical outermost horizon and negative mass. The hypothesis enters through (3), and hence (6). It also enters the stability bound $3+k/a^2\ge0$ of §1 and the Gauss–Bonnet value $\int_\Sigma K_\Sigma=kw$ in §5. For Theorem B it enters through the cup-product argument of the Appendix.

## I.5 The spherical case $k=1$

**The source.** "The Penrose inequality for maximal asymptotically hyperbolic initial data", author line "OpenAI", dated October 5, 2026. It is posted only as a PDF in the GitHub repository `openai/math` (the problem's [progress] source). It is not on arXiv and, as far as we know, has not been refereed. Its Theorem 1.3 (time-symmetric time-component inequality) assumes a smooth, connected, orientable manifold with compact boundary $S$ and one end, $g-b\in C^{2,\alpha}_\tau$ with $3/2<\tau<3$, finite fluxes, $R_g\ge-6$, $H_g(S)\le0$ and $\int_{\rm end}V_0(R_g+6)<\infty$. It concludes $p_0(g)\ge\frac12(a+a^3)$ with $a=(A_{\min}(S;g)/4\pi)^{1/2}$, in every fixed end chart. The preprint states: "We make no assertion about nonmaximal initial data or equality rigidity."

**How the run uses it.** The problem gives only pointwise two-derivative decay. §3 therefore applies Theorem 1.3 to the approximants $\tilde g_L$, which are $U^4b$ with $(-\Delta_b+3)u=0$ for $r>2L$ and are smooth elsewhere, and then passes to the limit. It obtains future timelikeness and the Lorentz-norm bound from the $p_0$ bound in every boosted chart. The review checked that the approximants satisfy the theorem's hypotheses and that the boost argument is correct. It did not audit the preprint's proof. The rigidity argument of §§4–6 then applies the same inequality to perturbed metrics $g_t$, so Statement D needs Theorem 1.3 for those metrics as well.

**Why the method of §2 does not give $k=1$.** The run does not explain this. A separate review agent makes a remark, which is not the run's and is not part of the claim: at the outer cut of §3, $C(H_+,b)=3(1-H_+^2/4)+k/b^2$ has leading term $-2k/b^2$, which is negative for $k=1$. So the sign that drives the monotonicity of $D$ in §2 would fail near the barrier. `verify/check_identities.py` prints this leading coefficient. The audit agent names the failing step: for $k=1$, $C(h,\cdot)$ is decreasing in $r$, so the step $D(h,b)\ge D(h,r(h))$ in the proof of (8) fails, and by (6) no minimizing leaf can approach the cut.

## I.6 What is not claimed

- The spherical inequality ($k=1$). It is Theorem 1.3 of [OpenAI].
- Spherical rigidity, except as the conditional Statement D. Also the case of a nonorientable $M$ when $k=1$, which the run treats only in a remark.
- The finite-band inequality (2) as a separate result. The sharp pressure-dependent bound on $D_r$ mentioned at the end of §2 ("(PA7)").
- The run's alternative proofs: the restarted comparison and direct nonspherical rigidity (`comparison_rigidity.md`, Statement and end of §3), the circle-exchange proof of the toroidal inequality (`circle_exchange.md`), and the alternative topological reduction and isotopy route (`topological_reduction.md`).
- Static uniqueness for hyperbolic horizons with $m\ge0$, obtained by combining Theorem B with Harvie–Wang's Theorem 1.11 (a remark in the omitted last section of Part II).
- All other side documents of the run. There are 115 of them in its `solution/` folder, besides `solution.md`. They include Steklov spectral formulas, Yamabe-flow mass transport, conformal means and Dirichlet problems, capacities, harmonic and spinorial comparisons, Ricci-flux identities, null barriers and null cones, a polar master energy, static boundary lapse families, Einstein orbit metrics, the genus-mismatch construction and a fixed-volume profile argument, together with their certified numerical intervals. None of them was reviewed, and none is in this package.
- The run's verification statistics (numbers of links, equation tags and transcripts) as evidence for the theorem. The scripts check identities and examples. The theorem is analytic and unrefereed.
- An explanation of why the method does not give $k=1$ (I.5).

## I.7 Prior and related work

**Physics Commons.** There are no earlier solution submissions on PC-3937. **Challenge #2090** (upheld and closed on 2026-12-24) added the genus hypothesis (H2). Its counterexample is a point blow-up of the negative-mass Horowitz–Myers soliton with a small spherical horizon (I.4). Two accepted submissions on related problems have the titles "[PC-5104] Solution: An angular criterion for the sharp AdS scalar Penrose inequality" (#4992) and "[PC-3939] Solution: Existence of static 3D AdS vacuum exteriors with spherical horizon(s) and flat toroidal infinity" (#4483). Both concern other problems. #4483 fits with the need for genus matching.

| Work | What it proves | Overlap with the claimed results | Relation of the argument here |
|---|---|---|---|
| Ge–Wang–Wu–Xia [GWWX], arXiv:1309.6248 (the problem's posed source) | Poses the conjecture (Conjecture 1). Proves the inequality for graphs over Kottler space. | Graphs form a special class of product exteriors; the hypotheses differ in detail. | A different method (a graph mass identity). The mass normalization (9) follows their (1.6). |
| de Lima–Girão [dLG], arXiv:1304.7887 | A sharp Penrose inequality for ALH graphs in every dimension $n\ge3$, by inverse mean curvature flow. | As for [GWWX]. | A different method. |
| Lee–Neves [LN], arXiv:1310.3002 | Theorem 1.1: by inverse mean curvature flow, the inequality with $\bar m=\sup\mu$ (the supremum of the mass aspect) in place of $m$, assuming $\bar m\le0$, $R\ge-6$, an outermost boundary and a boundary component of matching genus; equality only for Kottler. Corollary 1.2: $\bar m>-1/(3\sqrt3)$ for genus $>1$. | Theorems A and B bound the mass $m$ itself, which is at most $\bar m$, with no sign condition, but for a connected horizon. [LN] allow a disconnected outermost boundary. Corollary C bounds $m$ where [LN] Corollary 1.2 bounds $\bar m$. | A different method. Inverse mean curvature flow reaches only $\bar m$ at infinity. Here an outer cut whose mean curvature is constant to order $T^{-3}$ (§3) reaches $m$. |
| Alaee–Hung–Khuri [AHK], arXiv:2201.04327 | For 3-dimensional asymptotically hyperboloidal initial data sets with toroidal infinity and the dominant energy condition, with a nonempty weakly outer trapped boundary, the homotopy condition with respect to conformal infinity and $H_2(M,\partial M;\mathbb Z)=0$: the positive energy theorem $E\ge0$ (Theorem 1.1), with rigidity when $E=0$ (Theorem 1.2; in the umbilic case, second fundamental form $-g$, the data are the zero-mass toroidal Kottler slice). In the umbilic case with minimal boundary, a Penrose-type inequality (1.8): $E\ge C\,|\partial_1M|/|T^2|$ with $C=4\min_{\partial_1M}\partial_\upsilon u>0$, where $u$ is a spacetime harmonic function. The method uses level sets of spacetime harmonic functions. | Toroidal infinity ($k=0$), umbilic data with a minimal horizon. | For $k=0$, Theorems A and B give the sharp bound $m\ge a^3/2$, which implies $m>0$. The constant $C$ in (1.8) depends on $u$. The hypotheses differ. [AHK] allow general initial data and assume the homotopy condition and $H_2(M,\partial M;\mathbb Z)=0$. Here the data are time-symmetric and the horizon is connected, outermost and of matching genus, and Theorem B assumes nothing about the topology of $M$ beyond (H1). A different method. |
| Chruściel–Galloway–Nguyen–Paetz [CGNP], arXiv:1801.03442 | Theorem 1.1: an ALH manifold of dimension $4\le n\le7$ that is diffeomorphic to $[r_0,\infty)\times N^{n-1}$, with compact boundary of mean curvature $H<n-1$ (minimal boundaries included), with $R\ge-n(n-1)$, and with $N$ a flat torus or a nontrivial quotient of a round sphere, has $m\ge0$. By Remark 1.2 this extends to $n=3$ if the mass aspect function has a sign. Rigidity is not addressed. | For $n=3$: toroidal infinity, product topology and a minimal boundary, but only when the mass aspect has a sign. | For $k=0$, Theorems A and B give $m\ge a^3/2>0$ with no sign condition on the mass aspect. The method there deforms the mass aspect. In the torus case it then uses marginally outer trapped surfaces. In the case of spherical space forms (§6) it minimizes the "brane action" $A-(n-1)V$, following Andersson–Cai–Galloway (as cited there). This is the functional $P-h\,\mathrm{Vol}$ of §2 with $h=n-1$; for $n=3$ that is the endpoint $h=2$ of the range used in §2. |
| Bray, thesis [Bray], arXiv:0902.3241 | The Penrose inequality for two classes of 3-manifolds, by minimal-surface techniques. [Ambrozio] credits it with the observation that, if $R\ge-6$, the Hawking mass is nondecreasing along foliations by weakly stable CMC spheres. | None. | The idea behind §2. $D(h,r)$ in §2 is the Hawking mass of a surface of area $wr^2$ and mean curvature $h$. Its monotonicity is proved along minimizers of $P-h\,\mathrm{Vol}$, which may jump and have extra components, instead of along a smooth CMC or isoperimetric foliation. |
| Ambrozio [Ambrozio], arXiv:1402.4317 | The Penrose inequality ($k=1$) for small perturbations of Schwarzschild–AdS of positive mass, via a global foliation by weakly stable CMC spheres and the monotonicity of the Hawking mass. | None (spherical and perturbative). | The same monotone quantity. It is used here non-perturbatively for $k\le0$, along prescribed-mean-curvature minimizers. |
| Chodosh [Chodosh], arXiv:1403.6108 | Existence of large isoperimetric regions in asymptotically hyperbolic 3-manifolds with $R\ge-6$. Large coordinate spheres are uniquely isoperimetric in compact perturbations of Schwarzschild–AdS. | None. | The isoperimetric (fixed-volume) route to the Hawking mass. Not used here. The run tried a fixed-volume argument in a side document, which is not part of this submission. |
| Ji–Shi–Zhu [JSZ], arXiv:1512.02732 | Connected isoperimetric regions of volume bounded below cannot slide off to infinity in 3-manifolds asymptotic to AdS–Schwarzschild with $R\ge-6$. Regions with spherical boundary and bounded Hawking mass exhaust the manifold. | None. | As for [Chodosh]. |
| Brendle–Hung [BH], arXiv:2406.04283 | For compact $n$-manifolds with boundary ($3\le n\le7$), scalar curvature at least $-n(n-1)$ and a topological assumption: an inequality between the infimum of the boundary mean curvature and the systole of the boundary. It gives a positive energy theorem with equality for the Horowitz–Myers metrics. The proof uses free-boundary minimal slicings and weighted length functionals. | None. | A related compact comparison for toroidal-type ends, in which the infimum of the outer mean curvature enters, as $H_+$ enters (2) and (8). The method and the geometric quantity differ (systole there, horizon area here). |
| Räde [Räde], arXiv:2104.10120 | $\mu$-bubble comparison for bands with lower scalar curvature bounds. | None. | External input 1 (I.3). |
| Cruz [Cruz], arXiv:2606.25132 | Band width estimates and rigidity in 3-manifolds with Ricci curvature bounded below, by $\mu$-bubbles. The method handles higher-genus boundary components. | None. | A precedent for $\mu$-bubbles with higher-genus boundary. The solver read its Section 2 (the prescribed mean curvature functional) while it was finding the comparison (`trace/`, seq 70–71). The write-up does not cite it. |
| [OpenAI] (the problem's progress source) | The maximal AH Penrose inequality with spherical infinity (Theorem 1.2), the time-component inequality (Theorem 1.3) and an end approximation (Proposition 6.1). No rigidity claim. | The $k=1$ inequality is imported from it. | §3 adapts Proposition 6.1. Theorem 1.3 is an external input for Statement D (I.5). |
| Nunes [Nunes], arXiv:1103.4805 | Locally area-minimizing two-sided surfaces of genus $>1$ in 3-manifolds with $R\ge-2$ have area $\ge4\pi(g-1)$, with rigidity. | None. | §1 proves its own one-sided version of this local rigidity argument, to get $a>1/\sqrt3$. |
| Fogagnolo–Pinamonti [FP], arXiv:2105.04672; Borghini–Fogagnolo–Pinamonti [BFP], arXiv:2307.04253 | The substatic Heintze–Karcher inequality with an $L^2$ deficit ([FP], Theorem 3.6), and its equality case with a ratio-of-potentials splitting ([BFP], Lemma 3.3). | None. | §5 uses the same trace-free Hessian identity, with the coefficient $c$ derived directly. §6 continues the ratio of potentials from the horizon to the whole exterior. |
| Harvie–Wang [HW], arXiv:2509.18026 | ALH static uniqueness results. Lemma 8.3 (§8.2): for an ALH static system with decay $q=O_2(\rho^{-\alpha})$, $V=f+O_1(\rho^{1-\alpha})$, $\alpha>n/2$, an upper bound for $m$ in terms of the surface gravities and areas of the horizon components. Its proof integrates a slice identity for $(n-1)V/H-\partial_\nu V$, uses Herzlich's mass formula, and applies a Heintze–Karcher inequality to the coordinate slices. Theorem 1.11: a reverse Penrose inequality $m\le F_{-1}(a)$ for ALH static systems with $k=-1$, connected boundary with $\chi(\partial M)\le\chi(N)$ and $m\ge0$, with equality only for Kottler. It restates the conjecture as (1.16) and records it as known for $m\le0$ [LN] and for graphs [GWWX]. | The static equality step. | The mass identity (19) and the slice Heintze–Karcher step of §5 follow the argument of [HW] Lemma 8.3 and §8.2, which is stated there at the same decay ($\alpha>3/2$ for $n=3$). §5 cites [HW] §§3 and 8.2. §5 derives the deficit form (20) of that argument and uses it at equality. For $k=-1$ and $m\ge0$, [HW] Theorem 1.11 with its equality statement could replace §§5–6 once §4 has produced the static potential, provided the static system meets [HW] Definition 1.1 (decay $\alpha>2$ with three derivatives, and a horizon that is a regular level set of $V$). §5 avoids that stronger decay. |
| Gravel [Gravel], arXiv:2611.31474 | Uniqueness results for static ALH manifolds, and examples of one-ended hyperbolic manifolds with boundary that are not optimal for the positive mass theorem or the Riemannian Penrose inequality. | None. | The problem lists it as restating the question as open. |

**Search at drafting time (2026-12-26).** The problem's literature date is 2026-12-01. Three searches were run:
- arXiv API, "Penrose inequality" in abstracts, submitted 2026-12-01 to 2026-12-26: one hit, arXiv:2612.04138 (inverse mean curvature flow and an isoperimetric Penrose inequality for continuous metrics with nonnegative scalar curvature; not ALH).
- arXiv API, "locally hyperbolic", Kottler, toroidal or "higher genus" together with Penrose or mass, December 2026: seven hits, none on this problem.
- INSPIRE, titles containing "Penrose" since November 2026: three hits, all on the Penrose process.

The review's eight arXiv queries and one INSPIRE query (all dates, 2026-12-26) found no proof of the general $k=0,-1$ case. The run's own December searches (up to December 25) found none either. As far as these searches show, the claimed $k=0,-1$ inequality with rigidity is new. The spherical rigidity statement is new but conditional.

## I.8 How this was checked

- **The solver.** It ran 157 check scripts (`solution/verify.py` in the run), which check algebraic identities, asymptotic expansions and toy examples. They do not check the proof. The coordinator's offline rerun of the run's README command exited 0 in 628 s. The "adversarial reviews" and "independent" checks in `log.md` were done by the same model in the same session.
- **The deep review.** A separate Claude Code agent (Claude Opus 5.5) re-derived steps S1–S4 and S6–S8 by hand and found no error. For the external step S5 it checked the statement and hypotheses of Theorem 1.3 against their use. It did not audit the proof of [OpenAI] and did not read the run's side documents. It wrote two of the scripts in `verify/`:
  - `check_identities.py`, exact SymPy: $D_r=r^2C/2$, $D_h=-hr^3/4$, the identity (12), the flux $m_0=8\bar f$, the slice expansion $H=2+k/r^2-16f/r^3+\dots$, $D(H_+,b_T)\to8\bar f$, the constants of §5, the first integral of §6, (19) on Kottler and $F_{-1}(1/\sqrt3)=-1/(3\sqrt3)$;
  - `check_graph_H_num.py`, 60-digit mpmath: (13) for $k=0,-1,1$, with residual $O(1/T)$.

  These two scripts were written by a separate review agent of the same model family (Claude) as the agents that prepared this package, not by the solver. They are therefore not independent of us.
- **The other scripts.** `verify/` also contains the solver's `check_comparison.py`, `check_end.py` and `check_rigidity.py`, unchanged. They check the identities of §2, the end calculation of §3 and the static identities of §§5–6. Before revision 1, `bash verify/run.sh` ran these five scripts in 17–33 s. They gave identical output under Python 3.12.16 (pinned environment and a fresh virtual environment) and Python 3.10.12, with the same package versions. Revision 1 adds a sixth script (next item).
- **This document.** It was assembled by a further Claude Code agent (Claude Opus 5.5). Part II is copied by a script and checked to be verbatim. The drafting agent did not re-derive the proof. A separate audit agent checks the package before it is posted.
- **Revision 1: Appendix A.** After the AI verification report on the issue (#8612), a further review agent (Claude Opus 5.5; not the solver, and not the agents above; same model family) wrote Appendix A. It answers the report's Section 3 item, the estimates of S4, one lemma per item.
  - It worked from Part II §3 and from the run's notes `cutoff_hessian.md` and `first_derivative_end.md` (not included), three passages of which it quotes verbatim. It opened no other source and cites none; the standard results it uses are listed in Appendix A, §A.R.
  - It found no step that fails, and no change of hypothesis or exponent (Appendix A, "Outcome"). It uses no pointwise Hessian bound for $u$, and it claims no rate for the mass convergence.
  - Its script `verify/appendix_a/check_appendix_a.py` (51 checks) is the sixth script of `verify/run.sh`. It checks identities, constants and examples, not the proof. It shares no code with the run.
  - `bash verify/run.sh`, now with six scripts, was run again from empty copies of `verify/` in the pinned environment (57 s), a fresh virtual environment (76 s) and Python 3.10.12 (87 s). All three exited 0, with identical output apart from the version line and the run time. The output of the five earlier scripts is unchanged. The output is `check_output.txt`.
  - It did not change Part II.
- **Audit of Appendix A.** A separate audit agent (Claude Opus 5.5; same model family, not the author of Appendix A) re-derived each estimate of A1–A6 by hand against Part II §3 and the hypotheses (H4)–(H5). It checked the structure and bound of $d_L$, the barrier constant, the weak maximum principle with the Neumann boundary, the hyperbolic unit-ball charts and the independence of the $W^{2,q}$ constants from $L$, the quadratic remainder, the divergence identity, the dyadic sum and the order of limits in A6. It read every citation of [OpenAI] in Parts I and II and confirmed that the results for $k\le0$ use none of its statements. It reran `bash verify/run.sh` from an empty copy of `verify/` in the pinned environment (exit 0; output identical to `check_output.txt` apart from the run time) and reran the verbatim checks of Part II and of the three quotations. It also confirmed that Part II and the References are byte-identical to the version posted before revision 1. It found no step that fails and no gap; its corrections, of wording and precision only, were applied.
- **No human has read the proof, and it has not been refereed.**

## Appendix A (revision 1). The end-approximation estimates of §3, written out

*[Added in revision 1, after the AI verification report on the issue: written by a review agent (Claude Opus 5.5), not by the solver. Part II is unchanged. The report asks for two things in Section 3: the $W^{2,q}$ and $C^1$ bounds for the solution $u$ of (11), uniform in the cutoff $L$, and the dyadic estimate of the quadratic error behind the mass convergence $m_0(\tilde g_L)\to m_0(g)$. Part II §3 states both in a few sentences, and §I.3 marks them as sketched (step S4). This appendix writes them out in the run's notation, one lemma per item. Three passages of the run's notes `cutoff_hessian.md` and `first_derivative_end.md`, which are not in this package, are quoted verbatim as block quotes; the run's Markdown writes mathematics between `\(` `\)`. Everything else is the review agent's text. Only AI agents have checked this appendix (§I.8).]*

**Where each item is answered.**

| Item | Part II §3 | Here |
|---|---|---|
| the defect $d_L$, and $\lvert d_L\rvert\le CL^{-\alpha}$ uniformly in $L$ | paragraph "Choose $3/2<\beta<\min(2,\alpha)$ …" | A1 |
| existence for (11), the maximum principle, the barrier $r^{-\beta}$ | same paragraph, up to "give uniqueness" | A2 |
| (a) $W^{2,q}$ and $C^1$ bounds for $u$, uniform in $L$ | same paragraph, last five sentences | A3 |
| the properties of $\tilde g_L$ used later | "End approximation"; the paragraph after (12); the sentence on the weighted scalar integrals in "For mass convergence" | A4 |
| (b) the quadratic error and its dyadic estimate | paragraph "For mass convergence …", first seven sentences | A5 |
| $m_0(\tilde g_L)\to m_0(g)$, and the order of limits | the rest of that paragraph | A6 |

**Outcome.** No step fails. No extra hypothesis is needed, and the exponents are those of Part II: for $3/2<\beta<\min(2,\alpha)$ one has $\lvert u\rvert\le CL^{\beta-\alpha}r^{-\beta}$, the same weighted bound for the $W^{2,q}$ and $C^1$ norms of $u$ on background unit balls, and a quadratic-error tail $O(D^{3-2\beta})$, all with constants independent of $L$. Points of detail:
- Second derivatives. Pointwise bounds are used only for $e$ and $\chi e$, where (H4) gives them. For $u$, and hence for $\tilde g_L-b$, the second derivatives are controlled only in $L^q$ on unit balls, uniformly in $L$. No pointwise Hessian bound for $u$ is used anywhere. The run's note says that such bounds fail in an example (remark after A3).
- No rate. A6 proves $m_0(\tilde g_L)\to m_0(g)$ and claims no rate of convergence. The run's note says that the convergence can be slower than any prescribed rate (remark after A6).
- Where $r<L$, the approximant is $g_L=g$ and $d_L=0$. In the core, (11) is therefore one fixed equation, $(-8\Delta_g+24)u=0$ with Neumann data, for every $L$ (A3).
- The maximum principle is used in its weak (truncation) form. The Neumann boundary then needs no Hopf lemma (A2).
- In the weighted scalar tail of $\tilde g_L$ on $r>D$, the term beyond a constant times the original scalar tail is $O(L^{2(\beta-\alpha)}D^{3-2\beta})$, slightly better than the $O(D^{3-2\beta})$ that Part II states (A4(e)).

Not treated here: the expansion (10) and the regularity beyond $2L$ (Part II's paragraph "Beyond \(2L\)"), the graph cut (13), and the estimates for (15) and (16) in §4.

### A0. Setting and conventions

*[added in revision 1, after the AI verification report on the issue: written by a review agent]*

- On the end chart $r>r_0$: $b=dr^2/(r^2+k)+r^2\hat g$, $V_b=\sqrt{r^2+k}$ and $ds=dr/V_b$, so that $b=ds^2+r^2\hat g$. The metric $b$ has constant sectional curvature $-1$; hence $\mathrm{Ric}_b=-2b$ and $R_b=-6$. Norms, $\nabla$, $\Delta$, $\operatorname{div}$, $\operatorname{tr}$ and $d\mathrm{vol}$ are those of $b$ unless a subscript says otherwise. $B(p,\rho)$ is the $b$-ball and $S_\rho=\{r=\rho\}$.
- $e=g-b$. By (H4), $\lvert e\rvert+\lvert\nabla e\rvert+\lvert\nabla^2e\rvert\le C_0r^{-\alpha}$ on the end.
- $\chi=\chi_0(r/L)$ for a fixed smooth $\chi_0$ with $0\le\chi_0\le1$, $\chi_0=1$ on $(0,1]$ and $\chi_0=0$ on $[2,\infty)$. Put $h_L=\chi e$. Then $g_L=b+h_L$ on the end and $g_L=g$ on the core. Thus $g_L=g$ wherever $r<L$, and $g_L=b$ where $r>2L$.
- $\beta$ is fixed as in Part II, $3/2<\beta<\min(2,\alpha)$. $q>3$ is fixed, and $\mu=1-3/q$.
- "The inner boundary" is the whole compact boundary: the faces $N_1,\dots,N_j$ of $X$, or $\Sigma$. Each face is minimal for $g$, and $\nu$ is its unit normal.
- $C$ denotes a constant that depends only on $g$ (through $C_0$, $r_0$, $(N,\hat g)$ and the core), on $\chi_0$, $\beta$ and $q$. It never depends on $L$, $D$, $T$, or on a point or a ball, and it may change from line to line. The thresholds $r_1\le r_2$ and $L_1$ are fixed in A2 and A3, and $L\ge L_1$ throughout.

Radial formulas, for functions of $r$ (checked by the script of §A.R):
$$\Delta f=(r^2+k)f''+\Big(3r+\frac{2k}{r}\Big)f',\qquad (-8\Delta+24)\,r^{-\beta}=8r^{-\beta}\Big(3+2\beta-\beta^2-\frac{k\beta(\beta-1)}{r^2}\Big);\tag{A0.1}$$
$$\lvert\nabla f\rvert=V_b\lvert f'\rvert,\qquad \nabla^2f=f_{ss}\,ds^2+\frac{V_bf_s}{r}\,r^2\hat g\quad(f_s=V_bf'),\qquad\text{so}\quad \nabla^2V_b=V_b\,b,\quad \nabla^2r=r\,ds^2+\frac{V_b^2}{r}\,r^2\hat g .\tag{A0.2}$$
(A0.3) If $r(p)\ge\max(20,8r_0)$ and $q$ is at $b$-distance less than 2 from $p$, then $r(q)/r(p)\in(1/8,8)$. Indeed $\lvert s(q)-s(p)\rvert<2$, and $s=\operatorname{arsinh}r$, $\log r$, $\operatorname{arcosh}r$ for $k=1,0,-1$.

### A1. The defect $d_L$

*[added in revision 1, after the AI verification report on the issue: written by a review agent]*

**Lemma A1.** (a) On the end, $\lvert\nabla\chi\rvert=\lvert\chi_0'(r/L)\rvert\,V_b/L$, and $\lvert\nabla\chi\rvert+\lvert\nabla^2\chi\rvert\le C$, uniformly in $L$. On $L<r<2L$ these derivatives are of order one, not small. In a $b$-orthonormal frame, with $\rho=r/L$,
$$\lvert\nabla\chi\rvert^2=\chi_0'(\rho)^2\Big(\rho^2+\frac k{L^2}\Big),\qquad \nabla^2\chi=\operatorname{diag}\Big(\chi_0''(\rho)\big(\rho^2+\tfrac k{L^2}\big)+\chi_0'(\rho)\rho,\ \ \chi_0'(\rho)\frac{\rho^2+k/L^2}{\rho},\ \ \chi_0'(\rho)\frac{\rho^2+k/L^2}{\rho}\Big),$$
which tend to functions of $\rho$ alone as $L\to\infty$. Consequently $\lvert h_L\rvert+\lvert\nabla h_L\rvert+\lvert\nabla^2h_L\rvert\le Cr^{-\alpha}$ pointwise.

(b) $d_L=0$ outside $\{L\le r\le2L\}$. On that annulus, with $Q$ as in A5(a),
$$d_L=[DR,\chi]\,e+Q(\chi e)-\chi\,Q(e),\qquad [DR,\chi]\,e=2(\operatorname{div}e)(\nabla\chi)-2\langle d\chi,d\operatorname{tr}e\rangle+\langle\nabla^2\chi,e\rangle-(\Delta\chi)\operatorname{tr}e .$$
So the second derivatives of $e$ enter $d_L$ only quadratically, through $Q$.

(c) $\lvert d_L\rvert\le C_1L^{-\alpha}$, with $C_1$ independent of $L$.

*Proof.* (a) $d\chi=L^{-1}\chi_0'(r/L)\,dr$ with $\lvert dr\rvert=V_b$, and $\nabla^2\chi=L^{-2}\chi_0''\,dr\otimes dr+L^{-1}\chi_0'\,\nabla^2r$. With (A0.2) this gives the frame components. On the support of $\chi_0'$ one has $1\le\rho\le2$. The bound on $h_L$ follows from the pointwise bounds of (H4) by the Leibniz rule.
(b) Off the annulus $\chi$ is locally constant. Where $r<L$ and on the core, $g_L=g$ and $\chi=1$, so $d_L=0$. Where $r>2L$, $g_L=b$ and $\chi=0$, so $d_L=R_b+6=0$. On the annulus write $R_{b+h}+6=(DR)_bh+Q(h)$ for $h=\chi e$ and for $h=e$ (A5(a), with $R_b=-6$). This needs $\lvert e\rvert\le\frac12$, which holds for $r\ge L_1$. The commutator is the Leibniz rule applied to $\operatorname{div}\operatorname{div}(\chi e)$ and to $\Delta(\chi\operatorname{tr}e)$.
(c) By (a), $\lvert[DR,\chi]e\rvert\le C(\lvert\nabla\chi\rvert\lvert\nabla e\rvert+\lvert\nabla^2\chi\rvert\lvert e\rvert)\le Cr^{-\alpha}$. By A5(a) and (a), $\lvert Q(\chi e)\rvert+\lvert Q(e)\rvert\le Cr^{-2\alpha}$. On the annulus $r^{-\alpha}\le L^{-\alpha}$. $\square$

*Remark.* In an asymptotically flat end $\lvert\nabla\chi\rvert$ would be $O(L^{-1})$, and the commutator would be smaller than $e$. Here, measured by $b$, the annulus $L<r<2L$ has width $\log2$. The cutoff derivatives are of order one, and the commutator has the same size $L^{-\alpha}$ as $e$. So $d_L$ is $O(L^{-\alpha})$, as Part II states, and no smaller.

### A2. Existence, the maximum principle and the barrier

*[added in revision 1, after the AI verification report on the issue: written by a review agent]*

Let $\delta_L=\sup\lvert d_L\rvert\le C_1L^{-\alpha}$. Fix $L_1$ with $C_1L_1^{-\alpha}\le1$. Then $24+d_L\ge23$, and $K_L:=\delta_L/(24-\delta_L)\le\delta_L/12\le\frac1{12}$. Further conditions on $r_1$ and $L_1$ are added below and in A3.

**Lemma A2.** For $L\ge L_1$, (11) with $\partial_\nu u=0$ on the inner boundary has exactly one solution with $u\to0$ at infinity. It is smooth, and
$$\lvert u\rvert\le K_L\le\frac{C_1}{12}\,L^{-\alpha}\quad\text{on }M,\tag{A2.1}$$
$$\lvert u\rvert\le C_3\,L^{\beta-\alpha}\,r^{-\beta}\quad\text{for }r\ge r_1,\qquad C_3=\frac{2^\beta C_1}{12}.\tag{A2.2}$$
Here $r_1$ depends only on $g$, $\chi_0$ and $\beta$.

*Proof.* Write $P_L=-8\Delta_{g_L}+24+d_L$. In this proof, inner products, gradients and integrals are those of $g_L$.

*Step 1 (exhaustion).* For $\rho>2L$ let $\Omega_\rho$ be the core together with $\{r<\rho\}$. Let $H_\rho$ be the space of $\varphi\in H^1(\Omega_\rho)$ with $\varphi=0$ on $S_\rho$. The form $B(v,\varphi)=\int_{\Omega_\rho}8\langle dv,d\varphi\rangle+(24+d_L)v\varphi$ is bounded on $H_\rho$, and coercive because $24+d_L\ge23$. By Lax–Milgram there is a unique $u_\rho\in H_\rho$ with $B(u_\rho,\varphi)=-\int d_L\varphi$ for all $\varphi\in H_\rho$. For fixed $L$ all data are smooth, and the Dirichlet part $S_\rho$ of the boundary is disjoint from the Neumann part. So $u_\rho$ is smooth up to $\partial\Omega_\rho$ (R1). It solves (11), with $u_\rho=0$ on $S_\rho$ and with $\partial_\nu u_\rho=0$ on the inner boundary, which is the natural boundary condition of this weak formulation.

*Step 2 (maximum principle with the Neumann boundary).* The function $\varphi=(u_\rho-K_L)_+$ lies in $H_\rho$, since $u_\rho=0<K_L$ on $S_\rho$, and $d\varphi=\mathbf 1_{\{u_\rho>K_L\}}\,du_\rho$ (R2). Then
$$0=B(u_\rho,\varphi)+\int d_L\varphi=\int8\lvert d\varphi\rvert^2+\int\big[(24+d_L)u_\rho+d_L\big]\varphi .$$
Where $\varphi>0$, $(24+d_L)u_\rho+d_L\ge(24-\delta_L)u_\rho-\delta_L>(24-\delta_L)K_L-\delta_L=0$. Both integrands are nonnegative, and the second is positive where $\varphi>0$. Hence $\varphi=0$. The function $-u_\rho$ solves $P_L(-u_\rho)=d_L$, and the same argument with $(-u_\rho-K_L)_+$ gives $-u_\rho\le K_L$. Thus $\lvert u_\rho\rvert\le K_L$. The test functions are free on the inner boundary; this is how the Neumann condition enters. No boundary term appears, and no Hopf lemma is used. Classically, the same bound follows from the interior maximum principle and the Hopf lemma at the Neumann boundary.

*Step 3 (the barrier).* Let $\psi=Ar^{-\beta}$ with $A>0$. By (A0.2), $\lvert\nabla\psi\rvert+\lvert\nabla^2\psi\rvert\le C\psi$. Write $\Delta_{g_L}\psi-\Delta\psi=(g_L^{ij}-b^{ij})\nabla_{ij}\psi-g_L^{ij}(\Gamma(g_L)-\Gamma(b))^l_{ij}\nabla_l\psi$; the difference of Christoffel symbols is $\frac12g_L^{-1}*\nabla h_L$. Hence A1(a) gives $\lvert\Delta_{g_L}\psi-\Delta\psi\rvert\le C_2r^{-\alpha}\psi$. With (A0.1) and $\lvert d_L\rvert\le C_1L^{-\alpha}$,
$$P_L\psi\ \ge\ 8\psi\Big(3+2\beta-\beta^2-\frac{\lvert k\rvert\beta(\beta-1)}{r^2}-C_2r^{-\alpha}-\frac{C_1L^{-\alpha}}8\Big)\ \ge\ c_\beta\,\psi,\qquad c_\beta=4\,(3+2\beta-\beta^2),$$
on $r\ge r_1$, provided $r_1$ and $L_1$ are so large that the three error terms add up to at most $\frac12(3+2\beta-\beta^2)$ (and $\lvert h_L\rvert\le\frac12$ there). Here $3+2\beta-\beta^2=(3-\beta)(1+\beta)$ decreases from $15/4$ to $3$ on $[3/2,2]$, so $c_\beta\ge12$. Take $A=C_3L^{\beta-\alpha}$, and require $L_1\ge r_1$.
- On the cutoff annulus, $P_L\psi\ge12A(2L)^{-\beta}=C_1L^{-\alpha}\ge\lvert d_L\rvert$. Elsewhere $d_L=0\le P_L\psi$.
- On $S_{r_1}$, $\psi=(2L/r_1)^\beta\,C_1L^{-\alpha}/12\ge K_L\ge\lvert u_\rho\rvert$. On $S_\rho$, $\psi>0=u_\rho$.

So $w=u_\rho-\psi$ satisfies $P_Lw=-d_L-P_L\psi\le0$ on $\{r_1<r<\rho\}$, and $w\le0$ on the boundary of this annulus. Testing with $w_+$, which vanishes on that boundary, gives $\int8\lvert dw_+\rvert^2+(24+d_L)w_+^2\le0$, so $w\le0$. The same holds for $-u_\rho-\psi$. Hence $\lvert u_\rho\rvert\le\psi$ on $r_1\le r\le\rho$.

*Step 4 (the limit, and uniqueness).* The bound $\lvert u_\rho\rvert\le K_L$ and the local $W^{2,q}$ estimates of A3 (interior estimates on unit balls, and the Neumann estimate near the inner boundary, where the operator is fixed) bound $u_\rho$ in $W^{2,q}$ on each compact subset of $M$, uniformly in $\rho$. These estimates need no smoothness of $d_L$ beyond boundedness. By the compact embedding of $W^{2,q}$ in $C^1$ (R4) and a diagonal argument, a subsequence converges in $C^1$ on compact sets, up to the inner boundary, and weakly in $W^{2,q}$, to a strong solution $u$ of (11) with $\partial_\nu u=0$. The bounds (A2.1) and (A2.2) pass to the limit. For fixed $L$ the data are smooth, so $u$ is smooth by elliptic regularity (R1); this is qualitative, and no bound on the Hessian of $u$ is taken from it. Let $u'$ be another solution with $u'\to0$ at infinity. Then $v=u-u'$ solves $P_Lv=0$ with Neumann data. Step 2 on $\Omega_\rho$, with $K_L$ replaced by $m_\rho=\max_{S_\rho}\lvert v\rvert$ and the test functions $(\pm v-m_\rho)_+$, gives $\lvert v\rvert\le m_\rho$, and $m_\rho\to0$. So $v=0$, and the whole family $u_\rho$ converges to $u$. $\square$

Beyond $2L$, $g_L=b$ and $d_L=0$, so (11) reads $(-\Delta_b+3)u=0$ there, as Part II says.

### A3. Uniform $W^{2,q}$ and $C^1$ bounds

*[added in revision 1, after the AI verification report on the issue: written by a review agent]*

**Charts.** There is $r_2\ge\max(8r_1,20)$ with this property. For every $p$ with $r(p)\ge r_2$, the ball $B(p,2)$ lies in $\{r(p)/8<r<8r(p)\}$, and it is isometric to the ball of radius 2 in hyperbolic space $\mathbb H^3$.

*Proof.* The radial bounds are (A0.3). A geodesic of $b$ from $p$ of length less than 2 stays in the compact region $\{r(p)/8\le r\le8r(p)\}$ of the end, where $b$ is smooth with curvature $-1$. So $\exp_p$ is defined on the ball of radius 2 in $T_pM$, and in geodesic polar coordinates it pulls $b$ back to the hyperbolic metric $dt^2+\sinh^2t\,g_{S^2}$. It is injective there. Indeed, suppose two distinct geodesic segments from $p$, of length less than 2, end at the same point. Together they form a loop through $p$, of length less than 4, in $\{r>r(p)/8\}$. Since $b\ge r^2\hat g$ in the tangential directions, the projection of the loop to $N$ has $\hat g$-length less than $32/r(p)$. Take $r_2$ so large that $32/r_2$ is below the systole of $(N,\hat g)$; for $k=1$ no condition is needed, since $N=S^2$. Then the projection is null-homotopic in $N$. So is the loop in the end, which retracts onto $N$. The loop therefore lifts to the universal cover of the end. The developing map, a local isometry to $\mathbb H^3$, would then give two distinct geodesic segments of $\mathbb H^3$ with common endpoints, or a geodesic segment from a point to itself. Neither exists. Finally, $\exp_p$ maps the ball isometrically onto an open set $W$. A curve from $p$ that leaves $W$ has length at least 2, so $W=B(p,2)$. $\square$

Identify $B(p,2)$ with the Poincaré ball. This gives a chart $\phi_p:\{\lvert x\rvert<\tanh1\}\to B(p,2)$ with $\phi_p(0)=p$, in which $b_{ij}=4\delta_{ij}/(1-\lvert x\rvert^2)^2$ for every $p$; and $B(p,1)=\phi_p(\{\lvert x\rvert<\tanh\frac12\})$. In these charts the coordinate norms of a tensor and of its partial derivatives are equivalent to the $b$-norms of the tensor and of its covariant derivatives, with constants independent of $p$.

**Lemma A3.** For $L\ge L_1$ and every $p$ with $r(p)\ge r_2$, in $b$-norms,
$$\lVert u\rVert_{W^{2,q}(B(p,1))}+\lVert u\rVert_{C^{1,\mu}(B(p,1))}\ \le\ C_4\,L^{\beta-\alpha}\,r(p)^{-\beta}.\tag{A3.1}$$
Let $K$ be the compact set formed by the core and $\{r\le2r_2\}$. If also $L_1\ge8r_2$, then in $g$-norms
$$\lVert u\rVert_{W^{2,q}(K)}+\lVert u\rVert_{C^{1,\mu}(K)}\ \le\ C_5\,L^{-\alpha}.\tag{A3.2}$$
$C_4$ and $C_5$ do not depend on $L$ or $p$. In particular, $\lvert u\rvert+\lvert\nabla u\rvert\le CL^{\beta-\alpha}r^{-\beta}$ for $r\ge r_2$, and $\lvert u\rvert+\lvert\nabla u\rvert\le CL^{-\alpha}$ on $K$.

*Proof in the end.* In the chart $\phi_p$, (11) multiplied by $-1$ reads $a^{ij}\partial_{ij}u+b^i\partial_iu+cu=f$, with $a^{ij}=8g_L^{ij}$, $b^i=-8g_L^{jl}\Gamma(g_L)^i_{jl}$, $c=-(24+d_L)$ and $f=d_L$. The interior $L^q$ estimate (R3) needs the following bounds.
- (i) Uniform ellipticity of $g_L^{ij}$. It follows from $\lvert h_L\rvert\le Cr^{-\alpha}\le\frac12$ (A1(a)) and the fixed form of $b_{ij}$.
- (ii) A uniform modulus of continuity of $g_L^{ij}$. A Lipschitz bound suffices. It follows from $\lvert\nabla h_L\rvert\le Cr^{-\alpha}$, that is, from the first-derivative decay in (H4) together with $\lvert\nabla\chi\rvert\le C$ (A1(a)).
- (iii) $\lvert b^i\rvert\le C$. This follows from the same first-derivative bound.
- (iv) $\lvert c\rvert\le24+C_1$. This is A1(c), the only place where the second derivatives of $e$ and of $\chi$ enter.
- (v) $\lvert f\rvert\le C_1L^{-\alpha}\mathbf 1_{\{L\le r\le2L\}}\le2^\beta C_1L^{\beta-\alpha}r^{-\beta}$.

No derivative of $d_L$, no modulus of continuity of $\nabla^2e$ and no third derivative of $g$ is used. All five bounds hold with the same constants for every $p$ with $r(p)\ge r_2$ and every $L\ge L_1$. On $B(p,2)$ one has $r\ge r(p)/8\ge r_1$ and $r^{-\beta}\le8^\beta r(p)^{-\beta}$. The interior estimate on $\{\lvert x\rvert<\tanh\frac12\}\subset\subset\{\lvert x\rvert<\tanh1\}$, with (A2.2) and (v), gives
$$\lVert u\rVert_{W^{2,q}(B(p,1))}\le C\big(\lVert u\rVert_{L^q(B(p,2))}+\lVert d_L\rVert_{L^q(B(p,2))}\big)\le CL^{\beta-\alpha}r(p)^{-\beta}.$$
Morrey's embedding (R4) on the Euclidean ball $\{\lvert x\rvert<\tanh\frac12\}$ bounds $\lVert u\rVert_{C^{1,\mu}}$ by $C\lVert u\rVert_{W^{2,q}}$. The chart constants translate both bounds into $b$-norms.

*Proof in the core.* For $L\ge L_1\ge8r_2$ the set $K'$ formed by the core and $\{r<4r_2\}$ lies where $g_L=g$ and $d_L=0$. There $u$ solves the fixed equation $(-8\Delta_g+24)u=0$ with $\partial_\nu u=0$ on the inner boundary. The operator, the domain and the boundary condition do not depend on $L$. The interior $L^q$ estimate and the $L^q$ estimate up to the boundary for this Neumann problem (R3) give $\lVert u\rVert_{W^{2,q}(K)}\le C\lVert u\rVert_{L^q(K')}\le CK_L$, and Morrey's embedding (R4) gives the $C^{1,\mu}$ bound. With (A2.1) this is (A3.2). $\square$

**Remark (what is not claimed).** Uniformly in $L$, the second derivatives of $u$ are controlled only in $L^q$ on unit balls. The Schauder estimates, the standard route to a pointwise bound, would need a Hölder modulus of continuity of $d_L$, hence of $\nabla^2e$, uniformly in $L$, and (H4) gives none. The run's note `cutoff_hessian.md` (not included) states that this is a real obstruction. Its opening paragraph (line 3), without the closing link, reads:

> There is a single smooth toroidal exterior satisfying all the assumptions of PC-003937, with two-derivative decay of order three, on which the conformal repairs \(u_{L_j}\) in (11) have unbounded Hessians. In fact at points of end radius \(\rho_j=3L_j/2\) one Hessian component divided by \(\rho_j^3\) tends to a nonzero constant. The metric before cutting has uniformly decaying curvature perturbation. The \(W^{2,q}\) estimate used for mass convergence still holds on all the cutoff balls.

We have not checked that construction, and nothing in this appendix depends on it. It is consistent with A3, which bounds $u$ in $W^{2,q}$ and claims no pointwise bound for its Hessian.

### A4. The approximants

*[added in revision 1, after the AI verification report on the issue: written by a review agent]*

**Lemma A4.** For $L\ge L_1$ let $U=1+u$ and $\tilde g_L=U^4g_L$. Then:
- (a) $\tilde g_L$ is smooth, and $\lvert U-1\rvert\le C_1L^{-\alpha}/12\to0$ uniformly.
- (b) $(1-\epsilon_L)\,g\le\tilde g_L\le(1+\epsilon_L)\,g$ as quadratic forms, with $\epsilon_L\le CL^{-\alpha}\to0$.
- (c) (12) holds, and $R_{\tilde g_L}\ge-6$.
- (d) Every face of the inner boundary is minimal for $\tilde g_L$.
- (e) Let $S(D)=\int_{r>D}V_b\lvert R_g+6\rvert\,d\mathrm{vol}_g$, which is finite by (H5). For $D\ge2r_2$,
$$\int_{r>D}V_b\,\lvert R_{\tilde g_L}+6\rvert\,d\mathrm{vol}_b\ \le\ C\,S(D)+C\,L^{2(\beta-\alpha)}D^{3-2\beta}.$$
In particular $\int_{\rm end}V_b\lvert R_{\tilde g_L}+6\rvert\,d\mathrm{vol}_{\tilde g_L}<\infty$.

*Proof.* (a) This is A2. (b) Where $r<L$ and on the core, $g_L=g$. Where $r\ge L$, $g_L-g=(\chi-1)e$, and $\lvert e\rvert_g\le2\lvert e\rvert\le2C_0L^{-\alpha}$ because $g\ge b/2$ there. So $(1-CL^{-\alpha})g\le g_L\le(1+CL^{-\alpha})g$. Multiply by $U^4\in[(1-K_L)^4,(1+K_L)^4]$.
(c) The conformal law $R_{U^4g_L}=U^{-5}(-8\Delta_{g_L}U+R_{g_L}U)$, equation (11) for $-8\Delta_{g_L}u$, and $R_{g_L}=\chi(R_g+6)-6+d_L$ (the definition of $d_L$) give (12) exactly. This algebra is checked in `verify/check_identities.py`. The right side of (12) is nonnegative: $\chi\ge0$, $R_g+6\ge0$ by (H5), $U>0$, and $(1+u)^5-1-5u=u^2(10+10u+5u^2+u^3)\ge0$ for $u>-1$.
(d) Near the inner boundary $g_L=g$, and each face has $H_g=0$. The conformal law $H_{U^4g}=U^{-2}(H_g+4U^{-1}\partial_\nu U)$, with $\partial_\nu U=\partial_\nu u=0$, gives $H_{\tilde g_L}=0$.
(e) By (12), $R_{\tilde g_L}+6=U^{-4}\chi(R_g+6)+6U^{-5}[(1+u)^5-1-5u]$, a sum of two nonnegative terms. The first is at most $2\lvert R_g+6\rvert$, since $\lvert u\rvert\le\frac1{12}$. The cubic above is at most $131/8$ on $[-\frac12,\frac12]$, so by (A2.2) the second term is at most $Cu^2\le CL^{2(\beta-\alpha)}r^{-2\beta}$. On $r\ge r_2$, $d\mathrm{vol}_b\le C\,d\mathrm{vol}_g$, and $V_b\,d\mathrm{vol}_b=r^2\,dr\,dA_{\hat g}$. Hence the integral is at most $C\,S(D)+CL^{2(\beta-\alpha)}w\int_D^\infty r^{2-2\beta}dr$. Here $\int_D^\infty r^{2-2\beta}dr=D^{3-2\beta}/(2\beta-3)$ is finite because $\beta>3/2$. On the rest of the end the integrand is smooth and the region has compact closure in $M$. $\square$

### A5. The quadratic error and the dyadic estimate

*[added in revision 1, after the AI verification report on the issue: written by a review agent]*

**Lemma A5.** (a) *Pointwise remainder.* There is a universal constant $C_Q$ with this property. Let $h$ be a $C^2$ symmetric 2-tensor on the end. At every point where $\lvert h\rvert\le\frac12$, the remainder
$$Q(h):=R_{b+h}+6-(DR)_bh,\qquad (DR)_bh=\operatorname{div}\operatorname{div}h-\Delta\operatorname{tr}h+2\operatorname{tr}h,$$
satisfies $\lvert Q(h)\rvert\le C_Q\big(\lvert h\rvert\lvert\nabla^2h\rvert+\lvert\nabla h\rvert^2+\lvert h\rvert^2\big)$. This is an algebraic inequality between the values of $h$, $\nabla h$ and $\nabla^2h$ at the point; no smallness of $\nabla h$ is needed.

(b) *Divergence identity.* For every $C^2$ symmetric $h$ and every function $V$ with $\nabla^2V=V\,b$,
$$\operatorname{div}\mathbb U_b(V,h)=V\,(DR)_bh,\qquad \mathbb U_b(V,h)=V(\operatorname{div}h-d\operatorname{tr}h)+(\operatorname{tr}h)\,dV-h(\nabla V,\cdot).$$
By (A0.2), $V=V_b$ qualifies, and $\mathbb U_b(V_b,e)$ is the one-form of (9).

(c) *Dyadic estimate.* Let $D_0=2r_2$ and $\tilde e_L=\tilde g_L-b$. For all $L\ge L_1$ and $D\ge D_0$,
$$\int_{r>D}V_b\big(\lvert Q(e)\rvert+\lvert Q(\tilde e_L)\rvert\big)\,d\mathrm{vol}_b\ \le\ C\,D^{3-2\beta}.$$

*Proof.* (a) Write $g=b+h$ and let $A=\Gamma_g-\Gamma_b$, a tensor: $A^k_{ij}=\frac12(g^{-1})^{kl}(\nabla_ih_{jl}+\nabla_jh_{il}-\nabla_lh_{ij})$. Then $(\mathrm{Ric}_g)_{ij}=(\mathrm{Ric}_b)_{ij}+\nabla_kA^k_{ij}-\nabla_jA^k_{ik}+A^k_{kl}A^l_{ij}-A^k_{jl}A^l_{ik}$, and $R_g=(g^{-1})^{ij}(\mathrm{Ric}_g)_{ij}$. Since $\nabla(g^{-1})=-g^{-1}(\nabla h)g^{-1}$, $\nabla A$ is $g^{-1}*\nabla^2h$ plus $g^{-1}*g^{-1}*\nabla h*\nabla h$; no term is linear in $\nabla h$ alone. Hence
$$R_g=F_0(h)+F_1(h)*\nabla^2h+F_2(h)*\nabla h*\nabla h,\qquad F_0(h)=(g^{-1})^{ij}(\mathrm{Ric}_b)_{ij}=-2\operatorname{tr}_gb,$$
where, in $b$-orthonormal frames, $F_0,F_1,F_2$ are smooth functions of $h$ on $\lvert h\rvert\le\frac12$ that depend only on the dimension. The part of $R_g$ of order zero in $h$ is $R_b=-6$. The part of order one is $(DR)_bh$: the linear part of $F_0$ is $2\operatorname{tr}h$, and $F_1(0)*\nabla^2h=\operatorname{div}\operatorname{div}h-\Delta\operatorname{tr}h$. What remains is $F_0(h)-F_0(0)-F_0'(0)h=O(\lvert h\rvert^2)$, $(F_1(h)-F_1(0))*\nabla^2h=O(\lvert h\rvert\lvert\nabla^2h\rvert)$ and $F_2(h)*\nabla h*\nabla h=O(\lvert\nabla h\rvert^2)$.

(b) Expanding, $\operatorname{div}\mathbb U_b(V,h)=V(\operatorname{div}\operatorname{div}h-\Delta\operatorname{tr}h)+(\Delta V)\operatorname{tr}h-\langle\nabla^2V,h\rangle$; the terms with one derivative on $V$ and one on $h$ cancel in pairs. With $\nabla^2V=Vb$ and $\Delta V=3V$, the last two terms are $2V\operatorname{tr}h$.

(c) Let $r(p)=T\ge r_2$ and $B=B(p,1)$. Since $\tilde e_L=(U^4-1)\,b+U^4h_L$, the bounds A1(a) and (A3.1) give
$$\sup_B\big(\lvert\tilde e_L\rvert+\lvert\nabla\tilde e_L\rvert\big)+\lVert\nabla^2\tilde e_L\rVert_{L^q(B)}\ \le\ CT^{-\beta}.$$
Here $L^{\beta-\alpha}\le1$ and $T^{-\alpha}\le T^{-\beta}$. For $\nabla^2\tilde e_L$ one uses $\nabla^2U^4=4U^3\nabla^2u+12U^2\,du\otimes du$ and the Leibniz rule; the only second derivatives of $u$ that occur are bounded in $L^q(B)$, and $\nabla^2h_L$ is bounded pointwise by A1(a). For $e$ the same bound holds pointwise by (H4). Enlarging $r_2$ if necessary (and $L_1$ with it, so that $L_1\ge8r_2$), $\lvert e\rvert,\lvert\tilde e_L\rvert\le\frac12$ on $B$, so (a) applies. By Hölder's inequality, $\int_B\lvert\nabla^2h\rvert\le\lvert B\rvert^{1-1/q}\lVert\nabla^2h\rVert_{L^q(B)}$, where $\lvert B\rvert=\mathrm{vol}_{\mathbb H^3}(B_1)$. Also $V_b\le CT$ on $B$. Hence, for $h=e$ and $h=\tilde e_L$,
$$\int_BV_b\,\lvert Q(h)\rvert\ \le\ C_Q\,CT\Big(\sup_B\lvert h\rvert\int_B\lvert\nabla^2h\rvert+\lvert B\rvert\sup_B\big(\lvert\nabla h\rvert^2+\lvert h\rvert^2\big)\Big)\ \le\ CT^{1-2\beta}.$$
Now let $T\ge D_0$ and cover the shell $A_T=\{T\le r<2T\}$ by the balls $B(p_i,1)$ about a maximal set of points $p_i\in A_T$ with pairwise distances at least 1. The balls $B(p_i,\frac12)$ are disjoint, and each has volume $\mathrm{vol}_{\mathbb H^3}(B_{1/2})$ by the chart lemma. By (A0.3) they lie in $\{T/8<r<16T\}$, whose volume is $w\int_{T/8}^{16T}r^2V_b^{-1}\,dr\le CT^2$. So there are at most $CT^2$ balls, and $\int_{A_T}V_b\lvert Q(h)\rvert\le CT^{3-2\beta}$. Summing over $T=2^jD$, $j\ge0$, gives $C\sum_j(2^jD)^{3-2\beta}=CD^{3-2\beta}/(1-2^{3-2\beta})$, which is finite because $\beta>3/2$. $\square$

This is the run's own argument. Its note states it as follows (`cutoff_hessian.md`, line 84):

> For the mass passage fix \(3/2<\beta<\min(2,\alpha)\). If on each bounded-geometry unit ball at radius \(T\) the \(C^1\) and normalized \(W^{2,q}\) bounds on the metric error are \(CT^{-\beta}\), then Hölder bounds \(\int |e||\nabla^2e|\) there by \(C T^{-2\beta}\). A shell of volume \(O(T^2)\) needs \(O(T^2)\) such balls of bounded overlap. Multiplying by \(V_b=O(T)\) costs at most \(C T^{3-2\beta}\) for the shell. The dyadic sum converges. The logarithmic singularities in (CH5) are compatible with precisely this argument.

The proof of A5(c) uses the "bounded overlap" of this passage in the form it needs: a count of $O(T^2)$ unit balls per shell.

### A6. Mass convergence

*[added in revision 1, after the AI verification report on the issue: written by a review agent]*

**Proposition A6.** The limit (9) exists for $g$ and for every $\tilde g_L$ with $L\ge L_1$, and $m_0(\tilde g_L)\to m_0(g)$ as $L\to\infty$.

*Proof.* For $h\in\{e,\tilde e_L\}$ and $\rho>D\ge D_0$ put $\Phi_\rho(h)=\int_{S_\rho}\mathbb U_b(V_b,h)(\nu_b)\,dA_b$. Integrate A5(b) over $\{D<r<\rho\}$; $e$ is $C^2$, and $\tilde e_L$ is smooth for fixed $L$. This gives
$$\Phi_\rho(h)-\Phi_D(h)=\int_{D<r<\rho}V_b\,(R_{b+h}+6)\,d\mathrm{vol}_b-\int_{D<r<\rho}V_b\,Q(h)\,d\mathrm{vol}_b .$$
Both integrands are absolutely integrable on $\{r>D\}$: for $h=e$ by (H5), with $d\mathrm{vol}_b\le C\,d\mathrm{vol}_g$, and by A5(c); for $h=\tilde e_L$ by A4(e) and A5(c). So $\Phi_\rho(h)$ converges as $\rho\to\infty$, and
$$4w\,m_0=\Phi_D(h)+\int_{r>D}V_b\,(R_{b+h}+6)\,d\mathrm{vol}_b-\int_{r>D}V_b\,Q(h)\,d\mathrm{vol}_b .$$
Subtract the two identities. By A4(e) and A5(c),
$$4w\,\lvert m_0(\tilde g_L)-m_0(g)\rvert\ \le\ \lvert\Phi_D(\tilde e_L)-\Phi_D(e)\rvert+C\,S(D)+C\,D^{3-2\beta},$$
with $C$ independent of $L$ and $D$. Fix $D$ and let $L\to\infty$. For $L>8D$, $g_L=g$ near $S_D$, so there $\tilde e_L-e=(U^4-1)\,g$. The form $\mathbb U_b(V_b,\cdot)$ is linear and involves only its argument and the argument's first derivatives. So (A3.1) gives $\lvert\Phi_D(\tilde e_L)-\Phi_D(e)\rvert\le C(D)\sup_{S_D}(\lvert u\rvert+\lvert\nabla u\rvert)\le C(D)\,L^{\beta-\alpha}\to0$. Hence
$$\limsup_{L\to\infty}\,4w\,\lvert m_0(\tilde g_L)-m_0(g)\rvert\ \le\ C\,S(D)+C\,D^{3-2\beta}.$$
Now let $D\to\infty$. Then $S(D)\to0$ by (H5), and $D^{3-2\beta}\to0$ because $\beta>3/2$. $\square$

**The order of limits.** The limit $L\to\infty$ is taken first, at fixed $D$, because the flux on $S_D$ converges only once the cutoff annulus has moved beyond $S_D$. The tails are bounded uniformly in $L$ (A4(e), A5(c)), and $D\to\infty$ then makes them small. This is Part II's order: "first let \(L\to\infty\) and then \(D\to\infty\)". The threshold $2\beta>3$ enters only through the tails, and a $\beta$ with $3/2<\beta<\alpha$ exists because $\alpha>3/2$.

**No rate.** A6 gives no rate for $m_0(\tilde g_L)\to m_0(g)$, and none is claimed. The bound contains the scalar tail $S(D)$, which (H5) makes finite but not small at any prescribed rate. Indeed, by (12), beyond $2L$ the approximant keeps only the quadratic part $6U^{-5}[(1+u)^5-1-5u]$ of the scalar excess, so the scalar tail of $g$ beyond the cutoff is in effect dropped from its mass. The run's note `first_derivative_end.md` (not included), in its §7 on the repair (11)–(12) itself, states in the first sentence of one paragraph (line 265):

> More strongly, for every specified positive rate \(\omega(L)\to0\) there is a single smooth exterior with \(\limsup_{L\to\infty}(m-\widetilde m_L)/\omega(L)=\infty\).

We have not checked that construction. A6 is consistent with it, and the proof of the inequality (Part II §3) takes the limit $L\to\infty$ for each metric separately and uses no rate.

**Other static potentials.** A5(b) holds for every $V$ with $\nabla^2V=V\,b$. A5(c) and A6 hold, with the same proofs, when $V_b$ is replaced by such a $V$ with $\lvert V\rvert+\lvert\nabla V\rvert\le Cr$ on the end; for $k=1$ these are $\sqrt{1+r^2}$ and the functions $r\,x^i$, where $x^i$ are the Cartesian coordinates restricted to the round $S^2$. This covers the "absolutely integrable scalar and quadratic tails" to which the second paragraph of §3, on boosted charts, appeals. The rest of that paragraph is not re-checked here.

### A.R. Results used, and checks

*[added in revision 1, after the AI verification report on the issue: written by a review agent]*

**Standard results, used without proof.** These are known results. This appendix did not re-check them and cites no source for them.
- (R1) Lax–Milgram. Elliptic regularity at fixed $L$, where all data are smooth: a weak or strong solution of (11) on $\Omega_\rho$ or on $M$ is smooth up to the boundary, near the Dirichlet part and near the Neumann part; the two parts are disjoint. This is used only qualitatively.
- (R2) Truncation: for $\varphi\in H^1$, $\varphi_+\in H^1$ and $d\varphi_+=\mathbf 1_{\{\varphi>0\}}\,d\varphi$. It gives the weak maximum principle of A2. The Hopf lemma is not used.
- (R3) The interior $L^q$ estimate. Let $B_\sigma\subset\subset B_{\sigma'}$ be Euclidean balls in $\mathbb R^3$, let $\lambda\lvert\xi\rvert^2\le a^{ij}\xi_i\xi_j\le\lambda^{-1}\lvert\xi\rvert^2$, let $a^{ij}$ have modulus of continuity $\omega$, and let $\lvert b^i\rvert,\lvert c\rvert\le\Lambda$. Then for $1<q<\infty$ and $u\in W^{2,q}(B_{\sigma'})$,
$$\lVert u\rVert_{W^{2,q}(B_\sigma)}\le C\big(\lVert u\rVert_{L^q(B_{\sigma'})}+\lVert a^{ij}\partial_{ij}u+b^i\partial_iu+cu\rVert_{L^q(B_{\sigma'})}\big),$$
with $C$ depending only on $q,\sigma,\sigma',\lambda,\Lambda,\omega$. Also the $L^q$ estimate up to the boundary for the Neumann problem of a fixed smooth operator near a fixed smooth compact boundary, used in the core (A2, Step 4, and A3).
- (R4) Morrey's embedding: for $q>3$, $\lVert v\rVert_{C^{0,1-3/q}(\bar B_\sigma)}\le C\lVert v\rVert_{W^{1,q}(B_\sigma)}$ on a Euclidean ball in $\mathbb R^3$, applied to $u$ and to $\partial u$; and the compactness of $W^{2,q}\subset C^1$ on compact domains.
- (R5) The divergence theorem; the conformal laws for scalar and mean curvature in dimension 3, as used in Part II.
- (R6) Facts on curvature $-1$: geodesic polar coordinates, the developing map to $\mathbb H^3$, uniqueness of geodesics in $\mathbb H^3$, and that a loop shorter than the systole of $(N,\hat g)$ is null-homotopic.

**Taken from Part II and the Statement.** The hypotheses (H4) and (H5); the definitions of $\chi$, $g_L$ and $d_L$; (9), (11) and (12).

**Checks.** `verify/appendix_a/check_appendix_a.py` was written by the same review agent and shares no code with the run. It is the last script of `verify/run.sh`, and its 51 checks all pass. They cover:
- constant curvature $-1$ of $b$, and (A0.1)–(A0.3), for $k=1,0,-1$; the barrier constant; $\nabla^2V_b=V_b\,b$;
- the frame components of $\nabla\chi$ and $\nabla^2\chi$ in A1(a), and their $L$-independent size for a fixed profile;
- $(DR)_b$ as the derivative of $R_{b+te}$, the commutator of A1(b), and the divergence identity A5(b), also with the potential $r\cos x$ for $k=1$, on nonradial test perturbations;
- the form of the bound A5(a), on 240 random 2-jets. The ratio stays below 3.1. Dropping either of its first two terms fails by more than eight orders of magnitude;
- the constants of A2 and A4, and the conformal law behind (12) on a nonradial test function;
- the exponent bookkeeping of A5(c) and A6;
- a toy radial solution of (11) for $k=0$, which satisfies both bounds of A2 with their explicit constants.

These are checks of identities, constants and examples. They are not part of the proof.

---

# Part II. The proof: excerpts of the run's write-up, verbatim

*This part copies, verbatim, the sections of the solver's write-up `solution/solution.md` on which the claimed results depend: the Statement, Sections 1–6 and the Appendix (topological reduction). Section and equation numbers (1)–(20a), (7a) are the solver's own; Part I cites them. The only editorial changes are these: omitted lines are marked "Omitted from this document", and links to the solver's side documents, which are not in this package, are tagged "[not included]". Text in Part II that asserts more than Part I claims (the spherical inequality as part of the Theorem, the remarks on side results behind the tagged links, the finite-band inequality (2) as a separate result) is not claimed; see Part I, Sections I.2 and I.6. Steps of Part II that Part I labels "sketched" or "argued" are listed in Part I, Section I.3. The solver's Markdown writes mathematics between `\(` `\)` and `\[` `\]`.*

*[Omitted from this document: the run's title line (line 1 of solution.md).]*

## Statement

*[Omitted from this document: the run's claim-type line (line 5: "Claim type — proposed full solution, awaiting independent mathematical review"); this submission claims a partial result, see Part I.]*

Let \((M^3,g)\) be a smooth complete time-symmetric exterior with one end and a connected compact outermost, outer-area-minimizing minimal boundary \(\Sigma\). Completeness includes the boundary. In the end chart suppose \(b=dr^2/(r^2+k)+r^2\hat g\), where \(N\) is a closed oriented surface with constant Gauss curvature \(k\in\{-1,0,1\}\) and the same genus as \(\Sigma\). Assume \(\sum_{j=0}^2|\nabla_b^j(g-b)|_b=O(r^{-\alpha})\) for some \(\alpha>3/2\), \(R_g\ge-6\), and \(\int_{\rm end}\sqrt{r^2+k}\,|R_g+6|\,d\mathrm{vol}_g<\infty\). Let \(m\) be the Chruściel–Herzlich mass normalized to the Kottler parameter, using the Lorentz norm of the future-timelike mass covector for the round sphere. Outermostness excludes any compact smooth embedded minimal frontier in the interior enclosing the horizon, including a frontier with several components.

Write \(w=|N|_{\hat g}\), \(kw=2\pi\chi(N)\), \(a=\sqrt{|\Sigma|/w}\), and
\[
 F_k(a)=\frac{ka+a^3}{2}.
\]
**Theorem.** Under these assumptions, \(m\ge F_k(a)\). Equality holds precisely for the Kottler exterior
\[
 g=\frac{dr^2}{r^2+k-2m/r}+r^2\hat g,\qquad a\le r<\infty,\qquad m=F_k(a),
 \tag{1}
\]
with a simple horizon at \(a\), in the usual smooth proper-distance completion. The orientability of the horizon follows from the orientability of the end and outermostness, even when the compact exterior is nonorientable. The appendix proves this before using the genus hypothesis.

The new comparison is for \(k=0,-1\). It also gives a sharp finite-boundary inequality. For example, consider a compact band diffeomorphic to \([0,1]\times N\), with \(k\le0\) and \(R_g\ge-6\). If the inner boundary is minimal and outer-area-minimizing with area \(wa^2\), and the outer boundary has area \(wb^2\) and minimum outward mean curvature \(H_+>0\), then
\[
             \frac{kb+(1-H_+^2/4)b^3}{2}\ \ge\ F_k(a).
 \tag{2}
\]

The proof of the spherical **inequality** uses Theorem 1.3 of the October 2026 OpenAI preprint. For toroidal and hyperbolic infinity, restarting the comparison also bounds the mass cost of jumps of the horizon-enclosing component and gives a direct equality proof by a global foliation. [Quasi-local bound and direct rigidity](comparison_rigidity.md) [not included]

The static equality argument below applies to all three curvatures. It uses a first variation at the minimizing horizon and an integral identity for a static potential. All charges in the proof are Riemannian metric charges. Our Laplacian is \(\operatorname{div}\nabla\), our mean curvature is the sum of the principal curvatures, and an inner surface is oriented toward the end. [OpenAI, Theorem 1.3](https://raw.githubusercontent.com/openai/math/main/preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/paper.pdf)

Sections 1–6 and the topological appendix give the proof of the stated conjecture. On a product exterior, the lower bound for a toroidal or hyperbolic end uses just the separating-surface observation in Section 1 and the comparisons in Sections 2–3. A second proof of the toroidal inequality for every exterior with an effective isometric circle translating the marked toroidal end uses a capacitary circle exchange and a planar free boundary. [Circle-exchange proof](circle_exchange.md) [not included]

## 1. Topology, outer area, and stable separating surfaces

For a connected minimal boundary the enclosing-frontier definition of outermostness already implies strict outer area minimization. The orientation argument in the appendix needs only outermostness and allows the horizon to be capped afterwards. Equivalently, at this step one can attach just a short interior collar, require phase one throughout that added collar and use perimeter relative to its far face. To see strict minimization, take a compact truncation beyond a given bounded cap enclosure and minimize its perimeter among all enclosures of the inner cap, keeping the exterior collar empty. A minimum exists by perimeter compactness. At the outer face strict mean convexity excludes contact, and at the minimal horizon the contact alternative is coincidence on the whole face or disjointness. A minimizer missing the horizon as a boundary component therefore has a smooth compact minimal frontier enclosing it, excluded by outermostness. A minimizer with the horizon as a boundary component already contributes its entire area, and equality precludes additional frontier. Since the cap itself is admissible, it is the unique minimizer up to null sets. This argument also applies to a bounded competitor of equal perimeter, which must itself be minimizing. [Räde, Proposition 4.6 and Lemma 4.7](https://arxiv.org/abs/2104.10120)

The proof uses a connected orientable exterior \(X\) preserving the original end and a full collar of the marked horizon \(N_1=\Sigma\). Its compact boundary consists of minimal components \(N_1,\ldots,N_j\). Their union is strictly outward minimizing, including among bounded finite-perimeter enclosures after capping. Every closed connected two-sided surface in its interior separates, and any such surface \(S\) separating \(N_1\) from infinity satisfies
\[
                         \chi(S)\le\chi(N_1)=\chi(N).
 \tag{3}
\]
If \(j=1\), the reduction has removed no part of the original exterior. The appendix proves these assertions by choosing an end region in one finite homology cover and applying relative duality. The separation and genus assertions persist under changes of the metric. In a product they also follow by moving loops to a boundary collar and projecting a separator to the base with degree one. In particular Sections 2 and 3 alone prove the lower bound for every metric in the question on a product exterior when \(k\le0\). This special case permits arbitrary interior geometry and all signs of the hyperbolic mass term. [Finite-cover proof and alternative isotopy argument](topological_reduction.md) [not included]

Call a connected smooth free boundary \(S\) an enclosure of \(N_1\) if it bounds a connected region with \(N_1\) and possibly some other inner boundaries, on the bounded side of \(S\). Allow \(N_1\) itself. Let \(\mathcal A(g')\) be the infimum of their areas for a metric \(g'\) on \(X\). Joint outward area minimization of the boundary of \(X\) in the original metric gives
\[
                 |S|_g\ \ge\ \sum_{i\in I}|N_i|_g,\qquad
                 \mathcal A(g)=|N_1|_g ,
 \tag{4}
\]
where \(I\) consists of the components inside. Add the untouched \(N_i\) to \(S\) to see this. A minimal outer-area-minimizing boundary is stable on each component. A negative first Jacobi eigenvalue would give an area-decreasing outward variation by its positive eigenfunction. At \(N_1\), stability tested on 1 and the Gauss equation give \(3+k/a^2\ge0\).

In fact a compact outermost hyperbolic horizon has \(a>1/\sqrt3\). Here is a one-sided version of the CMC argument for local area rigidity. If \(a=1/\sqrt3\), the stability and Gauss inequalities above give \(Q(1,1)=0\), hence \(J1=0\) and \(J=-\Delta_\Sigma\). Extend the smooth metric to a collar for the implicit function theorem. Project the mean curvature of a normal graph of height \(t+\phi\) to functions of zero average on \(\Sigma\), and impose \(\int_\Sigma\phi=0\). The graph derivative in \(\phi\) at zero is \(-\Delta_\Sigma\), invertible on that subspace. The resulting CMC leaves at \(t\ge0\) have initial lapse one, since \(J1=0\), and hence positive lapse \(\rho\) on a common collar. Write \(A_t,H_t\) for their areas and constant mean curvatures. The Jacobi equation divided by \(\rho\), the Gauss equation and \(2\pi\chi(\Sigma)=-3A_0\) give
\[
 H_t'\int_{S_t}\rho^{-1}
    =-\int_{S_t}|\nabla\log\rho|^2-\int_{S_t}q
    \ \le\ 3(A_t-A_0),\qquad A_t'=H_t\int_{S_t}\rho .
\]
All the lapse integrals and the reciprocal of \(\int\rho^{-1}\) are bounded on this collar. Outer area minimization gives \(B(t)=A_t-A_0\ge0\). Since \(H_0=0\), integration gives \((H_t)_+\le C\int_0^t B(s)\,ds\), and therefore \(\sup_{[0,t]}B\le C't^2\sup_{[0,t]}B\). For small \(t>0\) all these leaves have constant area and thus zero mean curvature, contradicting outermostness. This also shows that the universal hyperbolic mass infimum \(-1/(3\sqrt3)\) furnished by the theorem is approached by simple-horizon Kottler metrics as \(a\downarrow1/\sqrt3\) and is unattained here. [Nunes, Theorem 3 and Proposition 2, in the two-sided locally minimizing setting](https://arxiv.org/abs/1103.4805)

## 2. The compact comparison for \(k\le0\)

For this section keep the topology just described, inner boundaries of mean curvature zero, and \(R\ge-6\). Let \(B\) be a connected outer barrier of area \(wb^2\) and least outward mean curvature \(H_+>0\). It suffices that all the enclosing components used below satisfy (3) and have area at least \(w a_*^2>0\). In a truncation of \(X\) one can take \(a_*=\sqrt{\mathcal A/w}\) for the current metric. Put
\[
 p(h)=1-h^2/4,\qquad D(h,r)=\tfrac12(kr+p(h)r^3),\qquad
 C(h,r)=3p(h)+k/r^2 .
\]
We shall prove \(H_+<2\) and \(D(H_+,b)\ge \inf_{r\ge a_*}F_k(r)\).

Attach a fixed short collar beyond each face of the band. At every \(0<h<\min(H_+,2)\) use the same class of finite-perimeter sets, prescribing phase one throughout each added inner collar and zero throughout the added outer collar. Minimize \(P(E)-h|E|\), where the perimeter is relative to the extended band. The added volume is constant across competitors. The strict mean-curvature inequalities give a smooth free frontier in the original open band. In fact the divergence theorem on thin interior collars trims a minimizing sequence away from the faces, then perimeter compactness, lower semicontinuity and interior regularity apply. The width needed for this trimming may depend on \(h\). The prescribed phases are fixed for the intersection and union comparisons below. The free frontier has \(H=h\), and its second variation is nonnegative for every normal speed. [Räde, Lemma 4.2](https://arxiv.org/abs/2104.10120)

Choose any minimizer \(E_h\) at each \(h\). If \(h_1<h_2\), test at \(h_1\) with the intersection and at \(h_2\) with the union. Perimeter submodularity gives \((h_2-h_1)|E_{h_1}\setminus E_{h_2}|\le0\). Use the regular representatives so these sets are nested. Every complementary component must meet the outer collar, since filling an interior complementary component decreases perimeter and increases volume. Thus the complement is connected. The component \(K_h\) containing \(N_1\) also has connected complement, as the other components adjoin the common complement. Its free boundary \(S_h\) is connected. Otherwise paths on its two sides would give a closed loop crossing one of its separating components once. Consequently (3) holds for \(S_h\). On the uncut exterior both phases can be connected while the marked frontier has arbitrarily many extra spheres. Its total-area comparison mass can then decrease even in vacuum collars of all its sheets. [Explicit construction (DF1)–(DF3)](disconnected_pressure_frontier.md) [not included]

Write \(A(h)=|S_h|=w r(h)^2\). For an enlargement \(G\supset K_h\) staying out of the prescribed empty outer collar, use the competitor \(G\cup E_h\). The other components of the fixed smooth minimizer have disjoint closures from \(K_h\) and total free perimeter \(P(E_h)-A(h)\). Subadditivity applied to their union with \(G\) bounds the new perimeter by \(P(G)+P(E_h)-A(h)\), even if \(G\) meets or absorbs one of them. The gained volume is exactly \(|G\setminus E_h|\). Thus
\[
                  P(G)-A(h)\ \ge\ h\,|G\setminus E_h| .
 \tag{5}
\]
The part of \(G\) occupied by a different old component does not enter the volume on the right.

In particular \(A(h)\) is nondecreasing, is at most \(wb^2\) by comparison with the outer barrier (or its interior approximations), and is at least \(w a_*^2\).

On \(S_h\) let \(J=-\Delta-q\), \(q=\operatorname{Ric}(\nu,\nu)+|\mathrm{II}|^2\), and \(Q(u,v)=\int uJv\). With angular brackets denoting surface average, stability, Gauss–Bonnet and (3) give
\[
 0\le Q(1,1)/A=-\langle q\rangle
 =\frac{2\pi\chi(S_h)}{A}-\tfrac12\langle R+\tfrac32h^2+|\mathring{\mathrm{II}}|^2\rangle
 \le C(h,r(h)).
 \tag{6}
\]
Two-sided local minimality strengthens (6) to \(C(h,r(h))>0\) at every interior minimizing leaf with \(0<h<2\). Suppose \(C=0\). Then \(Q(1,1)=0\), so stability gives \(J1=0\), or \(q=0\) pointwise. Equality throughout (6) gives \(R=-6\) and \(\mathring{\mathrm{II}}=0\) on the leaf. Take its signed parallel surfaces \(S_s\) with normal speed one, keeping every other component fixed. At zero, \(H'=-q=0\) and \(\partial_\nu R=0\), since the interior leaf lies at the lower bound of \(R\). Gauss–Bonnet gives on each parallel
\[
 \int_{S_s}q=\int_{S_s}(R/2+3H^2/4+|\mathring{\mathrm{II}}|^2/2)-2\pi\chi(S_s).
\]
At zero the derivative on the right is \(-3h(1-h^2/4)A\), entirely from the area form. The cost \(j(s)=P(E_s)-h|E_s|\) has \(j'(s)=\int_{S_s}(H-h)\). Thus \(j'(0)=j''(0)=0\) and \(j'''(0)=\int H''=3h(1-h^2/4)A>0\). Small inward parallels lower the cost. Both signs of the variation are admissible at an interior minimizer, proving strictness. The argument allows a zero first Jacobi eigenvalue.

There is a smooth \(v>0\) with \(\langle v\rangle=1\) and \(Jv=c\) constant. If the first eigenvalue is positive, normalize \(J^{-1}1\), which is positive by the maximum principle using the first eigenfunction. Otherwise normalize the positive null eigenfunction. Stability on \(1-v\) gives \(0\le c\le Q(1,1)/A\).

For any \(\epsilon>0\) and sufficiently small \(\delta>0\), the outward normal graphs of heights \(sv\), \(0\le s\le\delta/(C+\epsilon)\), have mean curvature \(H_s=h+sc+O(s^2)<h+\delta\), uniformly on the fixed surface. Let \(G_s\) denote the enlargement bounded by a graph, and \(F=E_{h+\delta}\). Nesting gives \(K_h\subset F\). The swept collar misses all other components of \(E_h\) for small \(s\). To prove that \(G_s\subset F\) up to null sets, extend the foliation's unit normal to a field of norm at most one, using a cutoff off a slightly larger tube. Its boundary flux equals \(P(G_s)\). Its flux on \(F\cap G_s\) is at most \(P(F\cap G_s)\). Subtract, apply the divergence theorem on the difference, and use perimeter submodularity to obtain
\[
 P(F\cup G_s)-P(F)\le P(G_s)-P(F\cap G_s)
       \le \int_{G_s\setminus F} H_{\sigma}\,dV .
\]
Here \(\sigma\) denotes the leaf coordinate of each point in the collar. The strict curvature inequality makes \(F\cup G_s\) a better competitor at \(h+\delta\) unless the missing volume is zero. Smooth representatives then put the interior of the connected enlargement into the marked component \(K_{h+\delta}\). The swept volume is \(s A(h)+O(s^2)\). Use \(G=K_{h+\delta}\) in (5), divide by \(\delta\), and send \(\delta\downarrow0\) and then \(\epsilon\downarrow0\). At every point of finite differentiability of the monotone area this gives
\[
                      C(h,r(h)) A'(h)\ \ge\ h A(h).
 \tag{7}
\]
More explicitly, the same collar construction permits \(c+\epsilon\) in place of \(C+\epsilon\). For each fixed starting leaf and \(\epsilon>0\) there is a finite \(K_{h,\epsilon}\) such that, for every sufficiently small \(\delta>0\),
\[
 A(h+\delta)-A(h)\ \ge\ \frac{h A(h)}{c+\epsilon}\,\delta-K_{h,\epsilon}\delta^2 .
\]
The error comes from the swept volume of the fixed normal graphs. The bound holds for every choice of the later minimizer, including one that absorbs another component.

This gives a lower right difference quotient at **every** parameter. For \(r\) it is at least \(hr/(2c)\) if \(c>0\), and is infinite if \(c=0\). A right jump also gives an infinite quotient. The strict inequality just proved permits \(\lambda=0\) in the following argument. Using \(\lambda>0\) also gives a proof from second variation alone. Fix \(\lambda>0\) and put \(f_\lambda(h)=D(h,r(h))+\lambda r(h)\). At fixed \(h\), this function of the radius is convex on \(r>0\) and has derivative \(r^2C/2+\lambda>0\) at \(r=r(h)\). A positive right jump of \(r\) gives a positive right jump of \(f_\lambda\). If \(r(h+\delta)\to r(h)\), first increase the radius at fixed \(h\), using the convex tangent bound, then change \(h\) at the new radius. The latter change divided by \(\delta\) tends to \(D_h=-hr^3/4\). For \(c>0\), the lower right difference quotient of \(f_\lambda\) is consequently at least
\[
             (r^2C/2+\lambda)\frac{hr}{2c}-\frac{hr^3}{4}\ge0 .
\]
For \(c=0\) it is infinite, including when \(C=0\). From the left, \(C(h,r(h-))\ge0\) by (6) at the smaller parameters and continuity in \((h,r)\). Convexity at that left radius gives \(f_\lambda(h)\ge f_\lambda(h-)\).

For \(x<y\) and any \(\eta>0\), \(u(h)=f_\lambda(h)+\eta h\) strictly exceeds \(u(t)\) just to the right of each \(t\in[x,y)\). Let \(z\) be the supremum of the endpoints of intervals starting at \(x\) throughout which \(u\ge u(x)\). The left-limit bound gives \(u(z)\ge u(x)\), and the right-hand property extends the interval unless \(z=y\). Thus \(u(y)\ge u(x)\). Send \(\eta\downarrow0\) and then \(\lambda\downarrow0\) to obtain \(D(y,r(y))\ge D(x,r(x))\) for any choices at the two pressures. This argument includes singular continuous increases and arbitrary allowed values at jumps.

A direct measure calculation gives an independent check on the exceptional pressures. On a compact subinterval take the right-continuous representative of \(r\). Write \(dr=r'\,dh+dr_{\rm sc}+\sum_{t\in J}(r(t+)-r(t-))\delta_t\), with \(dr_{\rm sc}\) the singular continuous part. Then
\[
\begin{split}
 2\,dD={}&[(k+3p r^2)r'-hr^3/2]\,dh
        +(k+3p r^2)\,dr_{\rm sc}\\
 &+\sum_{t\in J}\left[\int_{r(t-)}^{r(t+)}
              (k+3p(t)y^2)\,dy\right]\delta_t .                     \tag{7a}
\end{split}
\]
Indeed the generalized inverse of the monotone radius pushes \(dy\) forward to \(dr\) and \(3y^2dy\) to \(d(r^3)\), as follows by testing on intervals. A jump contributes its entire interval of skipped radii. Away from jumps the multiplier in the second measure is \(3r^2\). Multiplication by the smooth \(p\) adds \(p'r^3\,dh\). The first density in (7a) is nonnegative by (7). The singular continuous density is \(r^2 C\ge0\) by (6) at every continuity point. The jump integrand is nonnegative already at its lower endpoint by the left limit of (6) and increases with \(y\). For a selection at a jump, its radius lies between the same endpoints, so its value of \(D\) lies between its two limits. This proof uses stability alone for the signs at singular pressures.

At \(h\downarrow0\) its lower limit is at least \(\inf_{r\ge a_*}F_k(r)\). Also \(D(h,b)\ge D(h,r(h))\). For \(k=-1\), (6) precludes \(h\uparrow2\) with \(r\le b\). For \(k=0\), \(D(h,b)\to0\) at 2 whereas \(F_0(a_*)>0\). Letting \(h\uparrow H_+\) gives
\[
 D(H_+,b)\ \ge\ \underline F_k(a_*),\qquad
 \underline F_k(x)=\inf_{y\ge x} F_k(y)=F_k\!\left(\max(x,\sqrt{-k/3})\right).
 \tag{8}
\]
For the original data stability gives \(\underline F_k(a)=F_k(a)\). This proves (2). For a hyperbolic exterior the comparison from zero also gives \(D_r>h/(2\sqrt3)\) on each selected leaf. The sharp pressure-dependent infimum of \(D_r\) is the root \(s\in(0,1)\) of \(4s^2(3-2s)=h^2\), approached by simple Kottler horizons tending to the critical radius. [Derivation and sharpness (PA7)](pressure_accuracy.md) [not included]

## 3. Passage from the outer barrier to the CH mass

On an end write \(V_b=\sqrt{r^2+k}\), \(dr/ds=V_b\), so \(b=ds^2+r(s)^2\hat g\). Let \(e=g-b\). The time-component flux used throughout is
\[
 4w\,m_0=\lim_{r\to\infty}\int_{S_r}
 [V_b(\operatorname{div}_b e-d\operatorname{tr}_b e)+(\operatorname{tr}_b e)dV_b
                   -e(\nabla^b V_b,\cdot)](\nu_b)\,dA_b .
 \tag{9}
\]
It is the specified mass for \(k\le0\). For the sphere we evaluate the time component in each fixed boosted chart. [Ge–Wang–Wu–Xia, (1.6)](https://arxiv.org/abs/1309.6248) · [Chruściel–Herzlich](https://arxiv.org/abs/math/0110035)

For clarity, the change to a rest chart uses only background isometries. A fixed hyperbolic boost takes the original radii to comparable radii near infinity, so the tensorial two-derivative decay persists. Each spherical static potential and its first derivative have magnitude \(O(r)\). The divergence identity and the absolutely integrable scalar and quadratic tails proved below show that its flux has the same limit on spheres and their boosted images. By naturality of the linear flux and linearity in the static potentials this is the Lorentz action on the original covector. Thus the rest-chart time component equals the invariant mass even at the stated pointwise regularity.

**End approximation.** For all \(k\), the metrics here can be approximated bilipschitzly, with constants tending to one, by smooth metrics \(\tilde g_L\) with minimal inner boundaries, \(R_{\tilde g_L}\ge-6\), finite weighted scalar integral and \(m_0(\tilde g_L)\to m_0(g)\). Outside a compact set depending on \(L\) they are \(U^4 b\), where for some \(\eta>0\)
\[
                   U=1+f(x)r^{-3}+O(r^{-3-\eta}).
 \tag{10}
\]
The remainder admits fixed angular derivatives and \(r\partial_r\) derivatives to the orders used below. Here and below uniform metric comparison also compares infima of enclosing areas. We give details to handle the two-derivative pointwise decay in the question. This linear version of the conformal cutoff is related to Proposition 6.1 of the October preprint. [OpenAI](https://raw.githubusercontent.com/openai/math/main/preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/paper.pdf)

Choose \(3/2<\beta<\min(2,\alpha)\), and a smooth cutoff \(\chi\) equal to 1 for \(r<L\) and 0 for \(r>2L\), with fixed profile in \(r/L\). Put \(g_L=b+\chi e\) in the end and use \(g\) in the core. Put
\[
 d_L=R_{g_L}+6-\chi(R_g+6).
\]
It is supported on the cutoff annulus and satisfies \(|d_L|\le C L^{-\alpha}\). With homogeneous Neumann condition on the inner boundary and decay at infinity solve
\[
               (-8\Delta_{g_L}+24+d_L)u=-d_L .
 \tag{11}
\]
The positive zeroth order coefficient and compact exhaustions with outer Dirichlet value zero give the solution. More explicitly the maximum principle first bounds \(|u|\le C L^{-\alpha}\). Outside a fixed slice the operator on \(r^{-\beta}\), divided by \(8r^{-\beta}\), is \(3+2\beta-\beta^2+o(1)>0\), uniformly for large \(L\). Comparison there gives \(|u|\le C L^{\beta-\alpha}r^{-\beta}\). These estimates pass from the exhaustions to the limit and give uniqueness. On the compact core use local interior and Neumann estimates. On background unit balls in the end, standard local \(W^{2,q}\) estimates for any fixed \(q>3\) give the same weighted bound for the normalized \(W^{2,q}\) norms on smaller balls and hence for the first derivatives in supremum norm. The coefficients of the metric Laplacian have uniform local Lipschitz bounds and only a supremum bound on the right hand side and on \(d_L\) is needed. The end has uniformly noncollapsed background charts. For each fixed cutoff all data are smooth.

Set \(U=1+u\) and \(\tilde g_L=U^4g_L\). The conformal scalar formula gives exactly
\[
 U^5(R_{\tilde g_L}+6)=\chi(R_g+6)U+6[(1+u)^5-1-5u]\ge0 .
 \tag{12}
\]
Here \(U>0\) and the fifth power is convex on the positive axis. The Neumann condition preserves zero mean curvature and \(U\) converges uniformly to 1.

Beyond \(2L\), \((-\Delta_b+3)u=0\). Every fixed angular derivative of \(u\) is \(O(r^{-\beta})\). For details, solve this exterior Dirichlet problem first on compact annuli with the given smooth inner value and zero at the outer radius. Apply powers of \(1-\Delta_{\hat g}\), which commute with \(\Delta_b\) and preserve zero outer data. The \(r^{-\beta}\) barrier, elliptic estimates on the closed cross-section and uniqueness in the limit give the assertion for all angular orders. Local interior estimates for the commuted functions also give the radial derivative bounds. The radial equation is then
\[
      (\partial_s^2+2\partial_s-3)u=O(r^{-\beta-2})
\]
in every angular order, because \(r'/r=1+O(r^{-2})\). To see the coefficient directly, put \(z=(\partial_s+3)u\) and let \(F\) be the right side. Since \(z=O(e^{-\beta s})\), \(z=-e^s\int_s^\infty e^{-t}F(t)\,dt=O(e^{-(\beta+2)s})\). Thus \(\partial_s(e^{3s}u)=O(e^{-(\beta-1)s})\), integrable also after angular differentiation. Since \(r=e^s(c_0+O(e^{-2s}))\) for a constant \(c_0>0\), this gives (10) and its radial derivatives by the equation. One can take any \(0<\eta<\beta-1\).

For mass convergence, denote the one-form in (9) by \(\mathbb U_b(V_b,e)\). The exact divergence identity is \(\operatorname{div}_b\mathbb U_b(V_b,e)=V_b(DR)_b e\), since \(\nabla_b^2 V_b=V_b b\). The difference between \(R_{b+e}+6\) and \((DR)_b e\) is bounded by \(C(|e||\nabla^2e|+|\nabla e|^2+|e|^2)\) when \(|e|\) is small. Its integral with weight \(V_b\) over \(r>D\) is \(O(D^{3-2\beta})\), uniformly for \(g\) and the approximants. Indeed, on \(T<r<2T\) the volume is \(O(T^2)\) and \(V_b=O(T)\). The local \(L^q\) bound for second derivatives and a bounded-overlap unit-ball covering give the same integrated estimate as a pointwise bound. Sum over dyadic annuli. Equation (12) bounds the weighted scalar integrals on \(r>D\) by a constant times the original scalar tail plus \(O(D^{3-2\beta})\). The \(b\)- and physical volume forms are uniformly comparable there. At fixed \(D\) the first-order flux converges by (11). Integrate the divergence identity, first let \(L\to\infty\) and then \(D\to\infty\). This proves mass convergence and explains the threshold \(2\beta>3\). On a single admissible toroidal exterior the actual repairs can have unbounded pointwise Hessians on the cutoff shells. [Construction and integrated estimate](cutoff_hessian.md) [not included]

**Removing the angular oscillation of \(H\).** Suppose first we have (10). For \(e=(U^4-1)b\), (9) has integrand \(-2V_b\partial_s(U^4-1)+2r(U^4-1)\), giving \(m_0=8\bar f\), where \(\bar f=w^{-1}\int_N f\). A coordinate slice has
\[
 H_g=U^{-2}(2V_b/r+4U^{-1}\partial_s U)
       =2+k/r^2-16f(x)/r^3+o(r^{-3}).
\]
For \(k\le0\) solve on the closed surface
\[
                   (-\Delta_{\hat g}-2k)\psi=16(f-\bar f),\qquad \bar\psi=0 .
\]
The operator is invertible on zero-mean functions. Over \(r=T\) take the graph \(s=s_T+\psi/T\). Its least mean curvature and area radius \(b_T\) obey
\[
 H_+(T)=2+k/T^2-16\bar f/T^3+o(T^{-3}),\qquad b_T=T+O(T^{-1}).
 \tag{13}
\]
To verify the order of the remainder, the background unit normal to \(s=s_T+z(x)\) is \((\partial_s-r^{-2}\hat\nabla z)/W\), \(W=(1+r^{-2}|\hat\nabla z|^2)^{1/2}\). Its divergence is \(r^{-2}\partial_s(r^2/W)-r^{-2}\widehat{\operatorname{div}}(\hat\nabla z/W)\), with partial derivatives before restriction. For \(z=\psi/T\), \(W=1+O(T^{-4})\), and \(\partial_s(V_b/r)=-k/r^2\). The change to background slice mean curvature is consequently \((-\hat\Delta-2k)\psi/T^3+O(T^{-4})\). Conformal transformation adds the same \(-16f/T^3\) term as for the coordinate slice. The graph area form is \(U^4r(s_T+z)^2W\,dA_{\hat g}\). Its relative term of order \(T^{-1}\) has zero integral since \(\bar\psi=0\). This proves (13).

Taking \(T\to\infty\) in (8) yields \(m_0\ge\underline F_k(\sqrt{\mathcal A/w})\), since \(D(H_+(T),b_T)\to8\bar f\). Apply this to (11) and take the cutoff limit for the original end. No graph or static representation of the interior is used. The topological enclosure class was fixed before approximating the metric. More explicitly, if \((1-\epsilon_L)g\le\tilde g_L\le(1+\epsilon_L)g\), then the area density on every two-plane satisfies these same two multiplicative bounds. Taking infima gives \((1-\epsilon_L)\mathcal A(g)\le\mathcal A(\tilde g_L)\le(1+\epsilon_L)\mathcal A(g)\), with \(\epsilon_L\to0\). Each approximant uses the minimality of its inner faces in (8). Strict joint outward minimization identifies the limiting \(\mathcal A(g)\) in (4).

For \(k=1\), apply the cited spherical time-component inequality to (10) on the orientable exterior. The approximants have the required weighted Hölder estimates at every rate strictly between \(3/2\) and 3 sufficiently close to \(3/2\), finite fluxes, the integrability in (12), and minimal boundary. Let \(A_{\rm all}\) denote the infimum of total enclosing area for the entire boundary as in that preprint. The bilipschitz comparison and (9) give \(m_0\ge B:=F_1(\sqrt{A_{\rm all}/w})\) in each fixed chart. Here \(A_{\rm all}=\sum|N_i|\) by outward area minimization, so \(B>0\).

In fact this bound implies future timelikeness. Write the original spherical covector as \((p_0,\mathbf p)\). Boosting along \(\mathbf p\) with rapidity \(t\ge0\) gives \(p_0\cosh t-|\mathbf p|\sinh t\ge B\). At \(t=0\) this gives \(p_0>0\). If \(p_0\le|\mathbf p|\), the left side tends to zero or to \(-\infty\), a contradiction. Its minimum over \(t\) therefore equals \(\sqrt{p_0^2-|\mathbf p|^2}\), attained at \(\tanh t=|\mathbf p|/p_0\). This proves the invariant bound and justifies the rest chart used for rigidity. Each approximation limit was taken at a fixed boost. Spherical equality at the distinguished area also requires \(j=1\).

The [direct nonspherical rigidity proof](comparison_rigidity.md) [not included] restarts (8) outside each minimizing component at positive mean curvature. Equality makes all these components unique and strictly stable. Their foliation gives the Kottler metric throughout the exterior and identifies its given conformal infinity. The next sections provide an independent static argument and also treat spherical equality.

## 4. Equality gives a normalized static potential

Assume equality in the statement. Here we work in the original exterior metric on \(X\). Use \(\mathcal A\) for the area functional from Section 1 if \(k\le0\), and for the minimum total enclosing area if \(k=1\), where now \(j=1\). We need its derivative at this metric even when the horizon is degenerately stable.

**Area derivative.** For a smooth metric variation \(g_t=g+t\ell+o(|t|)\) uniformly as quadratic forms relative to \(g\), with bounded continuous \(\ell\), one has
\[
               \mathcal A'(0)=\tfrac12\int_{N_1}\operatorname{tr}_{N_1}\ell .
 \tag{14}
\]
This is a fixed-metric derivative. In exact hyperbolic Kottler metrics of horizon radius \(1/\sqrt3+\epsilon\), the sharp excess scale forcing all near-minimizing frontiers to concentrate on the horizon is \(o(\epsilon)\). A joint first variation through these metrics minimizes the perturbation trace plus an explicit radial term over all horizontal cuts of the limiting cylinder. [Sharpness and joint variation (NA1)–(NA4)](near_extremal_area.md) [not included]

Here is a compactness proof. Cap the inner boundaries smoothly on the inside and call the union of the caps \(O\). The perimeter of a set containing \(O\) counts the entire outer boundary, including contact with the original inner boundaries. The cap set is the unique minimum-perimeter enclosure, up to null sets, among bounded finite-perimeter enclosures. This is strict joint outward minimization from Section 1. In the usual trapped-region exterior the same conclusion follows by minimizing outside the cap obstacle. Obstacle contact at a minimal component gives coincidence or disjointness, and a different minimum would supply a compact free minimal surface in that exterior. The perimeter formulation of a spherical end-side cut is given in Section 2 of the spherical preprint. [OpenAI, Lemma 2.2 and the ensuing perimeter facts](https://raw.githubusercontent.com/openai/math/main/preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/paper.pdf) · [Räde, Proposition 4.6 and Lemma 4.7](https://arxiv.org/abs/2104.10120)

For \(k\le0\), enclosures with original areas tending to \(|N_1|\) enclose only \(N_1\) for all sufficiently large indices by (4). Add the other caps as separate components. The resulting enclosures \(E_n\) of \(O\) have \(P(E_n)\to P(O)\). For \(k=1\) use total enclosures directly. BV compactness gives local subsequential convergence. To see tightness of the sets, take a fixed large slice beyond which the outward unit normals to the coordinate slices have divergence at least 1. Integration of their divergence over the part of \(E_n\) beyond the slice gives
\[
 |E_n\setminus B_R|\le P(E_n)-P(E_n\cap B_R)\le P(E_n)-P(O),
\]
using a regular truncation. Thus any limit is an enclosure realizing \(P(O)\) and equals \(O\). The outward normal measures converge weakly to the normal measure of \(O\), and the total perimeters converge. Lower semicontinuity on open sets then gives convergence and tightness also of the unsigned perimeter measures. Extending the unit normal of \(\partial O\) as a smooth compactly supported field of norm at most one shows convergence in squared mean of the varying normals to this extension on the boundaries. This follows by expanding the squared difference and using both measure convergences. Consequently the integrals of the tangential trace of \(\ell\) converge to the boundary integral on \(\partial O\). Subtract the unchanged auxiliary cap boundaries in the nonspherical case. For an arbitrary admissible spherical cut one may take its cap enclosure of no greater perimeter as in Lemma 2.2 of the preprint. For this case the upper comparison is the boundary itself. For the lower comparison it suffices to expand the perimeter of the cap enclosure associated with a near-optimal cut.

Finally the first-order expansion of area for a **fixed** surface has remainder \(o(|t|)\) times its original area, uniformly in the surface, by the uniform metric expansion. Use \(N_1\) as competitor for the upper bound. Use \(o(|t|)\)-near-minimizers for the reverse estimate, whose original areas tend to \(|N_1|\) by uniform comparison. This gives (14) for either sign of \(t\).

Put \(\kappa=(k+3a^2)/(2a)\), \(\kappa_1=\kappa\), and \(\kappa_i=0\) for \(i>1\). The derivative of \(4w F_k(\sqrt{A/w})\) in \(A\) is \(2\kappa\). The same derivative holds for \(\underline F_k\) at the hyperbolic critical radius because its derivative there is zero. Use the fixed rest chart in the spherical case. Solve
\[
 (-\Delta_g+3)V=0,\quad \partial_\nu V=\kappa_i\ \text{on }N_i,
 \qquad V-V_b=O_1(r^{1-\beta}).
 \tag{15}
\]
The subscript denotes bounds also for first background derivatives. To construct \(V\), extend \(V_b\) smoothly to the core and correct its equation and Neumann data. The end forcing is \(O(r^{1-\alpha})\), from the original metric and its first derivative. The compact Neumann data can first be removed by a smooth compact lift. The constant positive potential, exhaustion and the \(r^{-(\beta-1)}\) barrier as for (11) give the decaying correction and its first derivative. In particular \(V\) is nonzero and positive sufficiently far out.

Allow arbitrary compactly supported variations \(g^0_t\) of \(g\) in the interior. Also allow arbitrary tangential variations on each \(N_i\), keeping every boundary minimal. To realize a prescribed tangential tensor in a boundary collar \(ds^2+\gamma_s\), replace \(\gamma_s\) by \(\gamma_s(\exp(tK_s)\cdot,\cdot)\) with \(K_s\) self-adjoint and the given initial value. Extend by normal parallel transport and cut off away from \(s=0\), so \(\partial_s\operatorname{tr}K_s=0\) there. The logarithm of the area density changes by \(t\operatorname{tr}K_s/2\), and its normal derivative at the boundary is unchanged. Write \(l=\dot g^0_0\) and \(d_t=R_{g^0_t}-R_g\), compactly supported with size \(O(t)\). Correct the scalar curvature by solving
\[
 (-8\Delta_{g^0_t}+24+d_t)u_t=-d_t,\qquad
 \partial_{\nu_t}u_t=0,\qquad u_t\longrightarrow0.
\]
For \(g_t=(1+u_t)^4g^0_t\), the analogue of (12) has \((R_g+6)(1+u_t)\) as its first term. Thus \(g_t\) has the required scalar bound, integrability and minimal boundary. The positive-operator argument above gives \(u_t=O_1(|t|r^{-\beta})\) on the end. Outside the compact variation its equation is \((-\Delta_g+3)u_t=0\), so uniform local Schauder estimates give the same pointwise bound for its second derivatives. The original first two metric derivative bounds suffice for the coefficient estimates here. Dividing the equation by \(t\) and applying the same inverse bounds to the difference gives \(u_t=t v+o(t)\) uniformly, including in \(C^1\) on compacts, where
\[
             (-8\Delta_g+24)v=-(DR)_g l,\qquad \partial_\nu v=0 .
 \tag{16}
\]
The difference of operators is compactly supported and \(O(t)\) on the fixed collar and core. In the chosen collar variations the unit normal is fixed. Thus the metric variation in (14) is \(\ell=l+4vg\).

On the common end the mass difference in (9), multiplied by \(4w\), equals
\[
       8\lim_{R\to\infty}\int_{S_R}(u_t\partial_n V - V\partial_n u_t)\,dA_g
\]
with \(n\) the outward physical unit normal. Indeed the linear flux of \(4u_t b\) is exactly this expression with \(V_b,b\). The sum of the quadratic, metric and \(V-V_b\) errors is \(O_t(R^{3-2\beta})\). Both functions solve \((-\Delta_g+3)y=0\) there, so the integral equals its value on any sufficiently large fixed slice. We may differentiate there. Green's formula using (15) and (16), with inward normal at the inner boundary, yields
\[
        4w\,m_0'(0)=-\int_X V (DR)_g l+8\sum_i\int_{N_i}\kappa_i v .
\]
The mass minus the area lower bound in Section 3 is nonnegative for both signs of \(t\) on this **fixed topology**, and vanishes at zero. No persistence assumption about the outermost surface under perturbation is needed. By (14) its derivative gives
\[
                     0=-\int_X V(DR)_g l-\kappa\int_{N_1}\operatorname{tr}_{N_1}l .
 \tag{17}
\]
Interior tests imply \((DR)_g^*V=\nabla^2 V-(\Delta V)g-V\operatorname{Ric}=0\). Together with (15) this gives \(\nabla^2 V=V(\operatorname{Ric}+3g)\) and \(R=-6\) wherever \(V\ne0\), hence everywhere. A solution with zero value and gradient at one interior point vanishes along geodesics by the Hessian equation, so the nonzero solution cannot vanish on an open set.

The integrated boundary term of \(VDR(l)-\langle DR^*V,l\rangle\) on a surface with domain-outward normal \(n\) is
\[
            \int [-2V H'_n(l)+\langle(\partial_n V)\gamma-V\mathrm{II}_n,l^T\rangle].
 \tag{18}
\]
It follows by integration by parts in \(DR(l)=\operatorname{div}\operatorname{div}l-\Delta\operatorname{tr}l-\langle\operatorname{Ric},l\rangle\), expressing the normal derivatives by the variation of \(H\). Pointwise the additional term is a tangential divergence. On the inner boundary \(n=-\nu\). Since \(H'=0\), the \(\kappa_i\) terms cancel in (17), giving \(V\mathrm{II}=0\) on each \(N_i\).

The restriction of \(V\) to \(N_i\) satisfies \(J(V|_{N_i})=-|\mathrm{II}|^2V=0\) by the static equation and minimality. By stability and connectedness it either vanishes identically or has fixed strict sign. In the second case use the local outward flow with positive speed \(f=V\) or \(-V\), choosing its sign in this collar. The distance levels for \(f^{-2}g\) give this local flow. The static equation gives \(H'=H\partial_\nu f-|\mathrm{II}|^2 f\), so the outward leaves starting from \(H=0\) have \(H\le0\). Keeping the other inner components fixed would give a strict enlargement of the joint enclosure with nonincreasing perimeter, contrary to strict outward minimization. Hence \(V=0\) on all inner components. A zero Neumann datum there would also give \(dV=0\), which forces the zero solution by the normal geodesic equation and continuation. It follows that \(j=1\) and \(\kappa>0\), excluding hyperbolic critical equality. The maximum principle and the end behavior give \(V>0\) in the interior. We now have a nondegenerate static horizon with the specified surface gravity \(\partial_\nu V=\kappa\). Its second fundamental form vanishes because the tangential restriction of \(\nabla^2V\) there equals both zero and \(\kappa\,\mathrm{II}\). In particular the reduced exterior at equality is the original one, since no additional frontier inside the connected original exterior remains.

## 5. Static equality determines the horizon curvature

The static comparison needs only the stated end decay. In particular, the stronger asymptotic expansion in Harvie–Wang Definition 1.1 is unnecessary here. We use the trace-free Hessian integral underlying the substatic Heintze–Karcher inequality and derive its coefficient directly. [Fogagnolo–Pinamonti](https://arxiv.org/abs/2105.04672) · [Harvie–Wang, Sections 3 and 8.2](https://arxiv.org/abs/2509.18026)

First set \(E=\operatorname{Ric}+2g\), of trace zero. With the physical outward unit normal \(n\), the mass identity needed on coordinate slices is
\[
     \lim_{T\to\infty}\int_{S_T}\left(\frac{2V}{H}-\partial_n V\right)dA=-wm_0 .
 \tag{19}
\]
Here are details including the angular terms. The static equation gives \(2V-H\partial_n V=\Delta_{S_T} V+V E(n,n)\). The integral of the surface Laplacian is zero. We have \(H=2+O(T^{-\beta})\), \(E=O(T^{-\beta})\), and \(\Delta_{S_T} V=O(T^{1-\beta})\) by this very equation and (15). Consequently the left side before taking limits is \(\tfrac12\int V E(n,n)+O(T^{3-2\beta})\).

Write \(H_b=2V_b/T\), \(K\) for the physical intrinsic curvature, and use \(dA_b\) on the background slice. The Gauss equation gives \(E(n,n)=H^2/4-1-K-|\mathring{\mathrm{II}}|^2/2\). Replace \(V\) by the constant \(V_b(T)\) in its integral at cost \(O(T^{3-2\beta})\). The shear is \(O(T^{-\beta})\) and \(\int K=kw\). Expanding the area form and \(H\) gives
\[
 \int V E(n,n)dA =
 V_b\,\frac{k}{2T^2}\int \operatorname{tr}_{S_T}^b e\,dA_b
   +\frac{V_b H_b}{2}\int(H-H_b)dA_b+O(T^{3-2\beta}).
\]
On the other hand, the boundary expression (18) at \(b,V_b\), or direct linearization of the slice mean curvature, gives its flux in (9) as the integral of
\[
                 -2V_b H'_b(e)-(k/T)\operatorname{tr}_{S_T}^b e .
\]
Indeed \(n_b(V_b)=T\), \(\mathrm{II}_b=(V_b/T)\gamma_b\), and the tangential divergence integrates to zero. Also \(H-H_b=H'_b(e)+O(T^{-2\beta})\). Since \(V_b/T=1+O(T^{-2})\), the preceding curvature integral is minus one half the flux up to \(o(1)\). This proves (19).

*[Omitted from this document: one paragraph of Section 5 (line 297) on a proof of (19) without staticity and on side results in the run's documents elliptic_cut_mass.md and dirichlet_horizon_slope.md; not used by the proof and not part of this submission.]*

Let \(\Omega_T\) be bounded by \(\Sigma\) and \(S_T\). Put
\[
 c=\frac{2|\Sigma|}{3(3|\Sigma|+kw)}
     =\frac{2}{3(3+k/a^2)} .
\]
It is positive since \(\kappa>0\). Solve \(\Delta u-3u=-1\) in \(\Omega_T\), \(u=c\) on \(\Sigma\), \(u=0\) on \(S_T\). Use the tensors and vector field
\[
 T_0=\operatorname{Ric}+3g,\quad B=\nabla^2u-uT_0,\quad
 C=B+g/3,\quad W=V\nabla u-u\nabla V .
\]
Then \(\operatorname{tr}B=-1\), \(\operatorname{div}C=0\) by the Ricci commutation formula and constant scalar curvature, and the symmetric part of \(\nabla W\) is \(VB\). Hence \(\operatorname{div}(C(W,\cdot))=V|C|^2\), \(\operatorname{div}W=-V\). At \(S_T\), \(W=Vu_n n\) and \(C_{nn}=-2/3-Hu_n\). At the inner boundary the domain normal is \(-\nu\), \(W=-c\kappa\nu\), and \(C_{\nu\nu}=-2/3+c(3+K_\Sigma)\). The latter follows from total geodesicity, constancy of \(u\) along \(\Sigma\), and \(\operatorname{tr}_{\Sigma} T_0=3+K_\Sigma\) by Gauss. Our choice of \(c\) makes the integrated inner flux of \(C(W,\cdot)\) vanish. The flux of \(W\) gives \(-\int_{S_T}Vu_n=\int_{\Omega_T}V+c\kappa|\Sigma|\). Completing the square now gives the exact identity
\[
 \frac32\left[\int_{\Omega_T}V|C|^2+
       \int_{S_T}VH\left(u_n+\frac{2}{3H}\right)^2\right]
     =\frac23\int_{S_T}\frac{V}{H}-\int_{\Omega_T}V-c\kappa|\Sigma|.
 \tag{20}
\]
All outer mean curvatures here are positive for large \(T\). Use \(3\int_{\Omega_T} V=\int_{S_T}\partial_n V-\kappa|\Sigma|\). By (19) the limit of the right hand side is
\[
          -\frac{wm_0}{3}+\left(\frac13-c\right)\kappa|\Sigma|=0,
\]
where the last identity uses \(m_0=F_k(a)\) and \(\kappa=(3a^2+k)/(2a)\).

By the maximum principle \(0\le u\le\max(c,1/3)\), independently of \(T\). Interior and fixed-boundary elliptic estimates yield subsequential smooth convergence on compact sets up to \(\Sigma\). Equation (20) and \(V>0\) give \(C=0\) for this limiting solution throughout the interior, and hence up to \(\Sigma\). Tangentially there, \(\nabla^2u=0\) since \(u=c\) is constant and the boundary is totally geodesic. Taking the tangential trace of \(C=0\) gives the pointwise identity
\[
                            c(3+K_\Sigma)=2/3 .
\]
Thus \(K_\Sigma=k/a^2\) is constant, including the torus case.

## 6. From the horizon to the full exterior

Use the global limit \(u\) from (20) and the positive static potential \(V\) from (15). Write \(Z=u\nabla V-V\nabla u\). Its two defining identities are
\[
       \mathcal L_Zg=\frac{2V}{3}g,\qquad
       Z^\flat=-V^2\,d(u/V)\quad(V>0). \tag{20a}
\]
Indeed the symmetric derivative of \(Z\) is \(u\nabla^2V-V\nabla^2u\), and \(C=0\) makes this \(Vg/3\). On \(\Sigma\), \(Z=d_0\nu\) with \(d_0=c\kappa=a/3>0\). The ratio of the two potentials also appears in the compact-domain equality theorem of Borghini, Fogagnolo and Pinamonti. Here (20) produces a solution on the entire exterior by exhaustion. We give the continuation from its horizon directly. [Compact-domain splitting, Lemma 3.3](https://arxiv.org/abs/2307.04253)

Flow from \(\Sigma\) by \(Z\), with parameter \(\lambda\) starting at zero. In the pullback metric, \(\partial_\lambda=Z\). At zero the tangential metric is \(g_\Sigma\), the mixed terms vanish and \(g_{\lambda\lambda}=d_0^2\). The first identity in (20a) evolves all components by the same scalar. Thus while the flow exists on the whole compact surface,
\[
     g=E(\lambda,x)^2(d_0^2d\lambda^2+g_\Sigma),\qquad
     E(0,x)=1,\qquad \partial_\lambda\log E=V/3 .
\]
This formula in particular keeps the flow map a local diffeomorphism. By the second identity in (20a), \(u/V=q(\lambda)\) on each connected interior slice. Evaluating that identity on \(\partial_\lambda\) gives \(q'=-d_0^2 E^2/V^2\). It follows that \(V/E\) is constant on each slice. Now \(\partial_\lambda(E^{-1})=-V/(3E)\) is independent of \(x\), and \(E^{-1}(0,x)=1\). Hence both \(E\) and \(V\) are radial.

Set \(ds=d_0E\,d\lambda,\ r=aE,\ h_0=g_\Sigma/a^2\). The flow region has metric \(ds^2+r^2h_0\), \(K_{h_0}=k\), \(r(0)=a\), and \(r_s=V\). Its scalar equation is
\[
                 2rr_{ss}+r_s^2=k+3r^2.
\]
Consequently \(r(k+r^2-r_s^2)/2\) is constant, with horizon value \(F_k(a)=m\). In particular \(r_{ss}=r+m/r^2>0\) for \(r\ge a\), since \(a^3+m=a^2\kappa>0\). Both \(r\) and \(V\) increase strictly for \(s>0\). Distinct slices have distinct values of \(V\), and uniqueness for a smooth vector field gives injectivity on each slice.

The common flow reaches every \(r>a\). If its maximal interval had a finite upper radius, the length \(\int_a^r(dy/\sqrt{y^2+k-2m/y})\) would be bounded, since the horizon zero is simple. All the trajectories would stay in a compact set by completeness, and their terminal \(V\) would be positive, keeping them away from the boundary. The common time would also be finite because \(ds/d\lambda=r/3\ge a/3\). Smooth flow from this compact interior set extends them uniformly, a contradiction. Since \(V\to\infty\) with \(r\), a sequence converging in the exterior has bounded \(V\) and lies in the image of a compact parameter interval if its terms belong to the flow region. Thus the image including the horizon is closed. The image is also open in the manifold with boundary. Connectedness gives the full exterior (1) with cross-section \(h_0\).

Finally \(h_0\) is isometric to the prescribed \(\hat g\). Indeed the surfaces \(V=L\) in the given chart are graphs over the infinity for large \(L\), by \(V=V_b+O_1(r^{1-\beta})\). There \(r/L\to1\), \(\partial_r V\to1\) and the angular gradient of their radial graph is \(O(r^{2-\beta})\) in \(\hat g\). Their induced metrics divided by \(L^2\) converge uniformly to \(\hat g\) under this projection. In the model coordinates they are the same compact surfaces with metrics \(r(L)^2 h_0/L^2\), converging to \(h_0\). The induced identifications and their inverses have Lipschitz constants tending to one between the fixed compact surfaces. Subsequences converge uniformly in both directions to inverse distance-preserving maps. A distance isometry between the smooth Riemannian surfaces is smooth. Near any image point use squared distances to two nearby points with linearly independent radial directions as local coordinates. Their pullbacks are the smooth squared-distance functions to the corresponding preimages, and the inverse map satisfies the same argument.

Conversely (1) has \(R=-6\), the CH charge \(m\) in the normalization (9), and horizon area \(wa^2\). Every exterior coordinate surface is strictly mean convex. The maximum principle at the largest radius excludes any other enclosing minimal surface, and integrating the divergence of the slice unit normal between the horizon and an enclosure gives outer area minimization. The simple zero gives a smooth included minimal boundary in proper distance. These checks give the converse equality statement.

## Appendix. Topological reduction

Use the original metric. The obstacle contact input is the local minimal-boundary case of Räde's Proposition 4.6. [Räde](https://arxiv.org/abs/2104.10120)

### The two end regions in a double cover

Let \(Y\) be a compact truncation with connected strictly mean-convex outer boundary \(B\), a marked minimal inner boundary \(\Sigma\), and possibly other minimal inner faces. Suppose there is no region containing an interior collar of \(\Sigma\), missing an interior collar of \(B\), with smooth compact minimal frontier in the interior and constant interior trace on each additional face. The trace condition means that a full collar is in the region or a full collar is outside it. Outermostness gives this exclusion on the original truncation. We verify it below for the comparison exterior.

Any connected double cover of \(Y\) which is trivial over \(B\) is also trivial over \(\Sigma\). To prove this, let \(B_+,B_-\) be the two lifts. Attach small collars beyond every boundary face equivariantly. For each sign choose a set \(U_\pm\) of least relative perimeter with phase one on the added collar at \(B_\pm\) and zero on every other added collar. Among minimizers take one of least volume. Both choices exist by compactness of sets of finite perimeter on the extended truncation. The least-volume minimizer is unique up to null sets, since the intersection and union of two minimizers of the same problem also minimize by perimeter submodularity. The deck involution thus exchanges the two chosen sets. Their interiors are disjoint. Indeed
\[
 P(U_+\setminus U_-)+P(U_-\setminus U_+)\le P(U_+)+P(U_-)
\]
by submodularity applied to one set and the complement of the other. The two differences still have their prescribed collar phases, so positive-volume overlap would contradict least volume.

The interior frontiers are smooth minimal surfaces. At a minimal face, obstacle contact gives coincidence with the whole face or disjointness, by the local maximum principle in Räde's Proposition 4.6. At either outer lift, the same contact alternative and strict mean convexity exclude contact. If the interface coincided with that face, moving it inward by distance \(t\) would give initial area derivative \(-\int_B H_B<0\) while preserving both added-collar phases. These are local statements for perimeter and apply on nonorientable manifolds in ordinary coordinate balls. If the lifted horizon were connected, neither end region could meet it. Otherwise one region would occupy its entire interior collar, and by symmetry the other would occupy the same collar. At a common interior frontier point of the two regions, disjointness of their interiors gives one-sided tangency. By the strong maximum principle their smooth frontiers coincide there and along the entire common component. Its two sides belong to the two regions, so that component disappears from the frontier of their union. Taking the complement of the union up to null sets now gives an invariant region with smooth minimal interior frontier, containing the lifted horizon collar, missing both end collars and having constant trace on every other face. It descends to the excluded region in \(Y\). To check embeddedness downstairs, take an evenly covered ball and read the phase on one lift. Equivariance gives the identical phase on every lift of the ball. A surviving interface divides that ball into a zero side and a one side and therefore has a continuous normal pointing into the one side. A deck transformation reversing the two incident sides of a shared face forces their phase labels to agree, so that face disappears upon taking the union. This also covers side-reversing stabilizers in the finite cover below.

*[Omitted from this document: two paragraphs of the Appendix (lines 372 and 374) that point to adversarial examples in the run's side documents equivariant_cover_partition.md and cover_boundary_values.md; they explain why exact minimization is used and are not steps of the proof.]*

The descended region yields an enclosing frontier even if the definition of enclosure requires both the horizon side and the end side to be connected. In the original truncation retain the component of the region incident to the connected horizon, then fill every component of its complement except the one incident to the connected outer face. Each filled component adjoins the retained region along at least one whole frontier face, since the truncation is connected and the disjoint faces are compact and two-sided. Every surviving frontier component is one of the original minimal sheets. A path from the horizon to the outer collar still crosses the frontier, so it is nonempty. The two collars retain their prescribed phases. The same operation on a truncated comparison region preserves constant trace on any additional faces. This proves the covering assertion.

In particular apply it to the orientation cover of the original truncation if the truncation is nonorientable. The normal to a boundary component trivializes its normal line, so the orientation character restricts to the orientation character of that component. It vanishes on \(B\), hence also on \(\Sigma\). Thus \(\Sigma\) is orientable.

For the original truncation with \(\partial Y=B\sqcup\Sigma\), there is a shorter reduction when outermostness excludes every closed embedded interior minimal surface, including one-sided surfaces. In that case \(i_{B*}H_1(B;\mathbb F_2)=H_1(Y;\mathbb F_2)\). Otherwise a nonzero character vanishing on \(B\) gives a connected double cover as above. Take a path in the interior of the covered truncation starting just inside \(B_+\) and ending just inside \(B_-\). The strict barriers put its endpoints in opposite phases for \(U_+\), so the path meets a compact interior minimal component of its frontier. That component and its deck translate are disjoint or coincide, by the disjoint-interior and contact arguments above. Its projection is therefore a closed embedded minimal surface, including when a side-reversing deck transformation makes it one-sided. This contradicts the stronger outermostness assumption. The finite cover constructed next thus has degree one in this case, and the comparison runs on the original manifold.

For this stronger convention one can also obtain (3) immediately. Use \(\mathbb F_2\) coefficients. Surjectivity from \(B\) and connectedness give \(H_1(Y,B)=0\). Relative duality gives \(H^2(Y,\Sigma)=0\), hence \(H_2(Y,\Sigma)=0\). The exact sequence of \((Y,\Sigma)\) now makes \(H_1(\Sigma)\to H_1(Y)\) injective. The equality of the two boundary genera forces both boundary maps on \(H_1\) to be isomorphisms. A compact two-sided surface separates since its intersection character vanishes on the end generators. Every class in \(H^1(\Sigma)\) extends to \(Y\), and a connected separator has \([S]=[\Sigma]\). Restricting the extended classes to \(S\) gives a cup-product matrix of rank \(2g(\Sigma)\), proving (3). The orientation character also vanishes on the end generators, so \(Y\) is orientable.

### A single finite cover supplies the comparison exterior

Take the original compact truncation \(Y\) at a connected cut \(B\) beyond which all end slices have positive outward mean curvature. Write
\[
 G=H_1(Y;\mathbb F_2)/i_{B*}H_1(B;\mathbb F_2).
\]
This finite elementary abelian group defines a connected regular cover by the composite \(\pi_1(Y)\to G\). The trivial cover is allowed. Every character of \(G\) pulls back trivially to \(B\) and hence, by the double-cover assertion, to \(\Sigma\). Characters separate elements of \(G\), so both boundary components lift trivially. The orientation character of \(Y\) factors through \(G\) since it vanishes on \(B\), hence this cover is orientable.

For each of the \(|G|\) outer lifts \(B_j\), choose its least-volume region \(U_j\) among perimeter minimizers, with phase one on its added collar and zero on every other added collar. The intersection, difference and contact arguments above apply pairwise. Each \(U_j\) is connected. Any component apart from the one containing its designated collar can be deleted, which lowers perimeter or at equal perimeter lowers volume. The group permutes the \(U_j\) simply transitively. Each lift of \(\Sigma\) meets at most one of them. If one lift were missed, transitivity would imply that all were missed. The complement of the union would then descend to a smooth minimal enclosure of the original horizon, after cancellation of common sheets as above. Thus each horizon lift is incident to a unique end region. There are \(|G|\) lifts of each boundary, and transitivity makes this assignment bijective.

Take the closure of the old-manifold part of one \(U_j\) and attach the original end at its outer lift. Call the result \(X\). It contains a full isometric horizon collar and its compact boundary consists of that horizon and disjoint smooth minimal faces. Its interior embeds in the original exterior since different translates have disjoint interiors. If there are no auxiliary faces, this region has no frontier in the interior of the connected cover. It then occupies the entire truncated interior. The different assigned end collars force the cover to have degree one in that case, so \(X\) is the original exterior.

Every connected closed two-sided surface \(S\subset X^\circ\) separates. Otherwise a loop \(\gamma\) in \(X^\circ\) crosses it exactly once, obtained by joining the ends of a short transverse interval through the connected complement. The projected \(S\) is embedded. Its mod-two intersection character on loops of the original manifold vanishes on the end subgroup, since end loops can be placed beyond the compact surface. It therefore factors through \(G\). Yet the projection of \(\gamma\) lifts closed in this cover, and its intersection with the projected \(S\) is one by injectivity on \(X^\circ\). This is impossible. Here the cover and its end regions extend trivially along the attached end, so the same argument includes surfaces beyond the first truncation.

The exclusion used in the double-cover assertion holds in \(X\) with its new minimal faces. In fact suppose a region with the excluded properties existed. Copy it equivariantly into every \(U_j\), and assign one constant phase on the remainder of the cover outside the interiors of these regions. Each incident trace on an auxiliary face is constant. It comes from a copied region or from the constant phase on the remainder. Any two incident end regions share the whole smooth face by minimal-surface contact. An interface is therefore either absent or the entire minimal sheet. The assembled invariant region has smooth compact minimal frontier, a full collar on every lifted horizon, and an empty collar at all ends. Its projection is a forbidden enclosure of \(\Sigma\). A larger truncation can be used whenever needed by extending the chosen regions along their disjoint product ends.

For an explicit count after regluing, let \(L\) run over one representative of each deck orbit of distinct geometric auxiliary sheets. Its image has area \(|L|/|G_L|\), where \(G_L\) is its stabilizer. Thus the total perimeter contributed downstairs on these images is \(\sum_L |L|\,|t_L^+-t_L^-|/|G_L|\), using the two constant interior traces. Indeed the full preimage of each image is its orbit, each sheet has a two-sided collar upstairs, and the covering divides total area by \(|G|\). An unshared sheet can have only the identity stabilizer because its unique incident end region determines its label. On a shared sheet the stabilizer acts faithfully on its two incident end regions. A nontrivial stabilizer therefore interchanges the two sides, forcing identical equivariant labels and zero contribution. This count includes the case in which two distinct shared sheets are exchanged. [Fixed and exchanged geometric sheets](topology_test.md) [not included] · [Complementary chambers](homological_area.md) [not included]

### The genus of a separator

Apply the double-cover assertion to a compact truncation \(Y_X\) of \(X\), using the exclusion just established. Write \(B\) for its outer boundary. Every mod-two character of \(H_1(Y_X)\) vanishing on \(B\) also vanishes on \(\Sigma\). By linear duality,
\[
 i_{\Sigma *}H_1(\Sigma;\mathbb F_2)\subseteq i_{B*}H_1(B;\mathbb F_2).
\]
For every \(x\in H_1(\Sigma;\mathbb F_2)\), some \(y\in H_1(B;\mathbb F_2)\) has the same image. The cycle with entries \(x,y\) and zero on the other faces therefore bounds a relative two-cycle in \(Y_X\). By Poincaré–Lefschetz duality its dual class in \(H^1(Y_X;\mathbb F_2)\) restricts on \(\Sigma\) to the surface dual of \(x\) and to zero on every additional face. Equivalently, pair the relative cycle with interior loops by transverse intersection modulo two. Choose a product representative in the boundary collars. A boundary loop pushed slightly into a collar then pairs with the boundary one-cycle on that face, which gives the stated restrictions.

If a connected surface \(S\) separates \(\Sigma\) from \(B\), its bounded side gives \([S]=[\Sigma]+\sum_{i\in I}[N_i]\) over \(\mathbb F_2\), with the sum over the additional faces on that side. Extend a symplectic basis of \(H^1(\Sigma;\mathbb F_2)\) by the preceding argument. The matrix of cup products of these classes evaluated on \([S]\) equals the nonsingular intersection matrix on \(\Sigma\). Its rank factors through \(H^1(S;\mathbb F_2)\), giving \(\dim H^1(S;\mathbb F_2)\ge2g(\Sigma)\). This is (3). The proof also works on the original truncation for its connected enclosing surfaces. An integral version for all finite regular covers and a separate isotopy proof are in the detailed appendix [not included]. [Topology, Sections 2 and 8](topological_reduction.md) [not included]

### The strictly outward-minimizing boundary

Fill the compact faces of \(X\) by separate caps. First consider an enlargement contained strictly inside the outer cut. Remove its part in \(X\) from \(U_j\), retaining the designated added end collar. This gives a competitor with phase zero elsewhere outside \(U_j\). Its perimeter in the extended cover equals the perimeter of the cap enclosure. To see this, take the end-side complement of the cap enclosure. Its phase in each cap is zero, exactly the phase on the corresponding outside side of \(U_j\). Along each smooth inner face the jump contribution in both descriptions is the integral of the same interior trace. The perimeter measures agree in the open interior as well. This applies to finite-perimeter sets by the trace formula. An enlargement of positive volume and no greater perimeter would therefore give a competitor of smaller volume for the least-volume minimizer \(U_j\).

Take the original outer cut sufficiently far out that all slices from a little inside it to infinity have strictly positive mean curvature. Compactness and disjointness of the minimal frontier from that cut give a full product collar there inside \(X\). For any bounded cap enclosure \(E\), choose a regular slice \(B_t\) in this collar strictly inside the original cut, with bounded side \(Y_t\). On the outer part of \(E\) integrate the divergence of the outward unit normal field \(n\) to the slices. Its flux across the cut is minus the cut area occupied by \(E\), and its flux across the old enclosure is at most the old perimeter there. Hence
\[
 P(E)-P(E\cap Y_t)\ \ge\ \int_{E\setminus Y_t}\operatorname{div}n\,dV .
\]
The truncated enclosure satisfies the compact comparison above. The right side is positive when the removed part has positive volume. If the removed part is null, the compact comparison applies directly. Thus the joint inner boundary of \(X\) is strictly outward minimizing among bounded finite-perimeter enclosures, with uniqueness up to null sets.

*[Omitted from this document: one paragraph of the Appendix (line 422) that points to an alternative construction in the run's side documents topological_reduction.md and topology_test.md; not used by the proof.]*

*[Omitted from this document: the final section "Sources, checks and scope" (lines 424–454): supplementary results of the run (Steklov spectra, Yamabe flow, conformal means, Ricci flux, twisted Dirac operators, null barriers and null cones, determinant foliations, Einstein orbit metrics, static boundary lapse), the run's notes on related work and its literature searches, and a closing remark that the proof is analytic. None of it is part of this submission; related work and checks are in Part I, Sections I.7 and I.8.]*

---

# References

Every work listed here was opened: by the solver (cached in its `sources/` folder), by the deep review, or by the drafting agent (marked †). The run's other sources are cited only inside the omitted parts of its write-up.

*Physics Commons*

- Challenge #2090, "[Challenge] PC-3937: Add the missing horizon-topology hypothesis for toroidal and higher-genus ALH Penrose exteriors" (upheld, closed 2026-12-24)†. https://github.com/OpenRSI-Foundation/physics-commons/issues/2090
- #4992, "[PC-5104] Solution: An angular criterion for the sharp AdS scalar Penrose inequality" (accepted; title only)†. https://github.com/OpenRSI-Foundation/physics-commons/issues/4992
- #4483, "[PC-3939] Solution: Existence of static 3D AdS vacuum exteriors with spherical horizon(s) and flat toroidal infinity" (accepted; title only)†. https://github.com/OpenRSI-Foundation/physics-commons/issues/4483

*Sources listed in the problem*

- [GWWX] Y. Ge, G. Wang, J. Wu, C. Xia, A Penrose inequality for graphs over Kottler space, Calc. Var. Partial Differential Equations 52 (2015) 755–782. https://arxiv.org/abs/1309.6248
- [OpenAI] OpenAI, The Penrose inequality for maximal asymptotically hyperbolic initial data, preprint dated October 5, 2026, posted only on GitHub, not refereed. https://raw.githubusercontent.com/openai/math/main/preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/paper.pdf
- [HW] B. Harvie, Y.-K. Wang, On the geometry and uniqueness of asymptotically locally hyperbolic static vacuum black holes, Comm. Math. Phys. 407, Article 198 (2026). https://arxiv.org/abs/2509.18026
- [Gravel] K. Gravel, Uniqueness results for static asymptotically locally hyperbolic (ALH) manifolds, preprint (2026). https://arxiv.org/abs/2611.31474

*Used in the proof*

- [Räde] D. Räde, Scalar and mean curvature comparison via μ-bubbles. https://arxiv.org/abs/2104.10120
- [CH] P. T. Chruściel, M. Herzlich, The mass of asymptotically hyperbolic Riemannian manifolds. https://arxiv.org/abs/math/0110035
- [Nunes] I. Nunes, Rigidity of area-minimizing hyperbolic surfaces in three-manifolds. https://arxiv.org/abs/1103.4805
- [FP] M. Fogagnolo, A. Pinamonti, New integral estimates in substatic Riemannian manifolds and the Alexandrov theorem. https://arxiv.org/abs/2105.04672
- [BFP] S. Borghini, M. Fogagnolo, A. Pinamonti, The equality case in the substatic Heintze–Karcher inequality. https://arxiv.org/abs/2307.04253

*Prior results and method precedents*

- [LN] D. A. Lee, A. Neves, The Penrose inequality for asymptotically locally hyperbolic spaces with nonpositive mass. https://arxiv.org/abs/1310.3002
- [dLG] L. L. de Lima, F. Girão, A Penrose inequality for asymptotically locally hyperbolic graphs. https://arxiv.org/abs/1304.7887
- [AHK] A. Alaee, P.-K. Hung, M. Khuri, The positive energy theorem for asymptotically hyperboloidal initial data sets with toroidal infinity and related rigidity results. https://arxiv.org/abs/2201.04327
- [CGNP] P. T. Chruściel, G. J. Galloway, L. Nguyen, T.-T. Paetz, On the mass aspect function and positive energy theorems for asymptotically hyperbolic manifolds, Class. Quantum Grav. 35 (2018) 115015. https://arxiv.org/abs/1801.03442
- [Bray] H. L. Bray, The Penrose inequality in general relativity and volume comparison theorems involving scalar curvature, PhD thesis, Stanford University (1997) (abstract page)†. https://arxiv.org/abs/0902.3241
- [Ambrozio] L. C. Ambrozio, On perturbations of the Schwarzschild anti-de Sitter spaces of positive mass. https://arxiv.org/abs/1402.4317
- [Chodosh] O. Chodosh, Large isoperimetric regions in asymptotically hyperbolic manifolds (abstract page)†. https://arxiv.org/abs/1403.6108
- [JSZ] D. Ji, Y. Shi, B. Zhu, Exhaustion of isoperimetric regions in asymptotically hyperbolic manifolds with scalar curvature R ≥ −6 (abstract page)†. https://arxiv.org/abs/1512.02732
- [BH] S. Brendle, P.-K. Hung, Systolic inequalities and the Horowitz–Myers conjecture. https://arxiv.org/abs/2406.04283
- [Cruz] T. Cruz, Band width estimates and rigidity of manifolds with negative curvature. https://arxiv.org/abs/2606.25132

*Found by the search at drafting time (abstract read)*

- M. Fogagnolo, G. Gatti, A. Pluda, Scalar curvature, inverse mean curvature flow for continuous metrics and applications†. https://arxiv.org/abs/2612.04138
