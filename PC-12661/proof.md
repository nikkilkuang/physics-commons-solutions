# PC-12661: The mass–angular momentum–charge inequality for weakly outer trapped boundaries

# Part I. Statements, status, prior work, checks

**The primary document of the submission.** Claim: full solution (positive answer), **limited to the Main Theorem** below. It is a written proof by an AI system.

- **Structure of this document.** Part I gives the exact statements of the claimed results with a status label, the structure of the proof, the places where an error would hurt most, the relation to prior work (including the other Commons submission on this problem, #7018), what is not claimed, and how the text was checked. Part II contains the proofs: every section of the run's write-up `solution.md` on which a claimed result depends, copied verbatim with the run's own section, theorem and equation numbers. Part I cites Part II as [A §…]; a bare "§" in Part I refers to Part I. The run's write-up also contains further claims, which are **not** part of this submission (§6 below); their sections are not included.
- **Origin.** An autonomous AI run (Claude Code 2.1.357 with Claude Opus 5.6, effort max, 24 h, no human input) wrote the proof. Further AI agents (Claude Opus 5.5) trimmed the write-up for submission and compared it with the literature and with #7018, as listed in §8.
- **Added text.** Part I was written during the preparation of this submission. It restates and labels, but adds no mathematics, with one exception: Appendix A at the end of Part I. It was added in revision 1, after acceptance, by a review agent (Claude Opus 5.5), not by the solver. It writes out repairs of eight places in [A §§2–7] where an adversarial audit after acceptance found the written proof incomplete (§8, item 4). No claimed result changes. Lemma 6.2 needs the added hypothesis $0\le\zeta\le1$, which all its applications satisfy. Part II is the run's text, unchanged.

Labels used: *proved (pencil and paper)*: a written proof is given in Part II (since revision 1, together with the repairs in Appendix A); it uses the published theorems and standard facts named with it. *Checked by computer algebra / numerically*: an identity or estimate used in the proof was also tested by a script in `verify/`; these tests are not part of the proof.

---

## 1. Statements

*The statements are those of [A §0] and [A §10.1, §10.4], with the hypotheses collected and a label added. Where the wording differs, the run's text in Part II is the original.*

**Standing hypotheses (H).** $(M,g,K,E,B)$ is a smooth initial data set for the Einstein–Maxwell equations ($G=c=1$, conventions of [BKS], see [A §1.1]) such that:

1. *Axisymmetry.* An axial Killing field $\eta$ generates an effective action of $S^1$ (period $2\pi$) under which $g,K,E,B$ are invariant, and which in the asymptotically flat end is a rotation about an axis [A §1.1].
2. *Topology at infinity.* $M$ is connected, and it is the union of a compact set and one asymptotically flat end, i.e. complete up to its boundary with a single end. The boundary $\Sigma=\partial M$ is compact and non-empty.
3. *Fall-off* (1.1) of [A §1.1]: with some $\vartheta>3/2$ and some $\ell\ge5$,
   $g_{ij}=\delta_{ij}+o_\ell(r^{-1/2})$, $\partial g\in L^2$, $K,E,B=O_{\ell-1}(r^{-\vartheta})$, $\mu_{em},J_{em}\in L^1$.
4. *Maximal and electrovacuum.* $\mathrm{tr}_gK=0$, and the data are electrovacuum. It is enough that $\mathrm{div}E=\mathrm{div}B=0$, $J_{em}(\eta)=0$ and $\mu_{em}\ge|J_{em}|$, where $\mu_{em},J_{em}$ are the non-electromagnetic energy and momentum densities [A §0, §1.1].
5. *Weak trapping.* On every component of $\Sigma$, $\theta_+=H_\Sigma+\mathrm{tr}_\Sigma K\le0$, where $H_\Sigma$ is the mean curvature with respect to the normal that points into $M$ (towards the end).

$m$ is the ADM energy of the end, i.e. the surface integral of $g$ at infinity (called the ADM mass in [A §1.1]); the ADM momentum need not vanish. $Q^2=Q_e^2+Q_b^2$, with the electric and magnetic charges of the end, and $J$ is the conserved axial angular momentum **including the electromagnetic flux term**, defined by the axis values of the potentials with the symmetric normalization $v_++v_-=\chi_++\chi_-=\psi_++\psi_-=0$, formula (1.4) of [A §1.3]. (The normalization matters if $Q\ne0$ [A §1.3].)

### Main Theorem (Theorem 3 with Corollary 10.1) — *proved (pencil and paper)*

Under (H),
$$m\;\ge\;\Big(\frac{Q^2+\sqrt{Q^4+4J^2}}{2}\Big)^{1/2},\qquad\text{in particular}\qquad m^2\;\ge\;\frac{Q^2+\sqrt{Q^4+4J^2}}{2}. \tag{0.1}$$
Nothing else is assumed: $\Sigma$ need not be minimal, outermost, stable or outer area minimizing, $H_\Sigma$ may be positive, $\Sigma$ may have several components, and $M$ may have any topology (handles; $M$ need not be orientable). By Corollary 10.1 [A §10.4]: (a) the same holds if $M$ has, besides the designated end, finitely many further asymptotically flat ends with the fall-off (1.1) in which $\eta$ is a rotation, with $m,J,Q$ of the designated end; then $\Sigma$ may be empty; (b) $M$ need not be orientable.

*Proof:* Theorem 3 is stated in [A §10.1] for oriented $M$ and proved in [A §§10–14.3], using [A §§1–5], parts of [A §§6–8] and [A §9.2(a), (b)]. Corollary 10.1 is proved in [A §10.4]. Inputs from the literature: §4 below.

So the answer to the question of PC-12661 is **yes**, in this setting: the weak trapping condition alone is enough.

**Special cases that are steps of the proof** (same label):
- **Theorem 1** [A §0, proof in §§1–8 and §9.1]: (0.1) holds under (H) if, in addition, $M$ is simply connected and $\Sigma$ is connected. (Then $\Sigma$ is a sphere and $M\cong\mathbb R^3\setminus B$ [A §1.2].)
- **Theorem 2** [A §9.2]: the same if $M$ is oriented, $\Sigma$ is connected and every closed, embedded, orientable surface in $M\setminus\Sigma$ separates $M$.

**A consequence that is contained in the Main Theorem.** Corollary 10.1(a) with $\Sigma=\emptyset$ is the mass–angular momentum–charge inequality (0.1) for complete axisymmetric maximal electrovacuum data with several asymptotically flat ends (each with the fall-off (1.1), $\eta$ a rotation in each; $m,J,Q$ of one of them), of any topology ("several charged, rotating black holes"). Its key step is Theorem 13.1 with Proposition 13.8 [A §13]: the energy of a harmonic map with several punctures is at least the right-hand side of (0.1) for the total $J$ and $Q$. Khuri and Weinstein [KW] proved $m\ge\mathcal F$ (energy of the multi-puncture map) and call it an important open question whether $\mathcal F$ agrees with the right-hand side of (0.1); see [A §0, Remark 2]. This step is flagged for experts in §3.

### Remark 3 of [A §0] (equality is attained) — *proved (direct computation); checked by computer algebra* (`verify/check_equality_case.py`)

The maximal slice (0.2) of extreme Reissner–Nordström that crosses the horizon, cut off at $r=Q$, satisfies (H) with $J=0$, $m=Q$, $\theta_+=0$ and $H_\Sigma=2P/Q^3>0$ on $\Sigma$, and gives equality in (0.1). So "$\ge$" in (0.1) cannot be replaced by "$>$" under (H). (This example is also Proposition 7.1(a) of #7018, see §5.)

---

## 2. Structure of the proof and dependencies

*From [A §0, "Structure of the proof", "Idea of the proof"] and [A §10.1].*

- **Part I of [A] (Sections 1–9): Theorem 1, and Theorem 2.**
  - [A §2]: the deformation $\bar g=g+N^2df^2$ (the data as a graph $t=f$ in $-N^2dt^2+\bar g$), the pointwise identity (Lemma 2.1), the Weyl coordinates of $\bar g$ (Lemma 2.2) and the mass formula (Lemma 2.3). Appendix A1–A3 (revision 1) complete the proof of Lemma 2.2(ii) and two steps of the proof of Lemma 2.3.
  - [A §3]: Proposition 3.1, the lower bound for $m$ that holds for **every** lapse $N>0$ in the gauge $k=c/(c+S^2)$ with a small capillarity term. Step (c) of its proof is the only place where $\theta_+\le0$ enters the mass bound. Appendix A4 (revision 1) adds the points with $\nabla f=0$ and the divergence theorem near the axis.
  - [A §§4–5]: the clamped coupling $N\approx\bar\rho/|\eta|$ and Theorem 4.1, existence for fixed parameters (Leray–Schauder; gradient bound Proposition 5.1, which uses $\theta_+\le0$ at $\Sigma$ in Case A). Appendix A5–A7 (revision 1) write out three regularity and continuity steps of [A §5.1] and [A §5.5].
  - [A §6]: estimates uniform in the parameters; the image of $\Sigma$ is a slit of radius $\varrho$, and $\varrho\to0$ (Lemma 6.4, capacity); the order of the parameters (Proposition 6.5). Lemma 6.2 needs the hypothesis $0\le\zeta\le1$, which all its applications satisfy (Appendix A8, revision 1).
  - [A §7]: the limit map, its axis values, lower semicontinuity (Proposition 7.4). Appendix A9 (revision 1) makes one sentence of [A §7.2] precise.
  - [A §8]: the extreme Kerr–Newman map minimizes the energy among maps with its axis values (Proposition 8.2, convexity along geodesics of the target).
  - [A §9.1]: end of the proof of Theorem 1. [A §9.2]: Theorem 2 (exceptional orbits; toroidal $\Sigma$ via [AM], [Ga]). Part (a) of [A §9.2] is also used in Part II.
- **Part II of [A] (Sections 10–14.3): Theorem 3.** "Its proof uses Sections 1–5 and parts of Section 6, but not Sections 6.5, 7.3, 7.4, 8.3 and 9.2(b) in their old form" [A §10.1].
  - [A §10.2]: toroidal components of $\Sigma$ are replaced by spheres, with [AM, Theorem 7.3, Remark 7.4] and [Ga, Theorem 3.1].
  - [A §11]: the coupled system on a general orbit surface; the critical points of $\bar\rho$ and the exceptional orbits give positive terms in the mass formula (Lemma 11.2); the boundary term at $\Sigma$ is estimated without information on the image of $\Sigma$ (Proposition 11.4); parameters (Proposition 11.5).
  - [A §12]: the universal cover of the doubled orbit surface; the identity of Proposition 12.2 (the critical-point terms pay exactly for the unbranching) and the count of Lemma 12.3.
  - [A §13]: Theorem 13.1, the energy bound that does not depend on a bounded part of the axis (harmonic maps with punctures, regularity at the rods, the sign of the force, moving the punctures together, sub-additivity Lemma 13.9).
  - [A §§14.1–14.3]: the limit and the end of the proof.
- **Corollary 10.1** [A §10.4]: further ends are cut off at large spheres, which have $\theta_+<0$; non-orientable $M$ is replaced by its orientation covering.

---

## 3. Where an error would hurt most (for expert readers)

The pilot review and the audit (§8) found no error in the steps they checked, but neither checked the following completely. After acceptance, a further adversarial audit (§8, item 4) checked [A §§2–7]. It found no false step and no serious gap, and eight places where the written proof is incomplete; Appendix A repairs them. It did not check Sections 8–14. They are new, unpublished arguments, each of the size of a paper.

1. **Existence for the clamped coupled system** (Theorem 4.1 [A §4.3], proved in [A §5]; Leray–Schauder with a nonlocal coupling; gradient bound Proposition 5.1, Case D). Coupled Jang-type systems have a history: the reductions of Cha–Khuri [CK1], [CK2] are conditional on solvability, and Jaracz [Ja] proved non-existence for a different coupled system. [33, §7] also claims existence for its own coupled deformation system. The post-acceptance audit checked Theorem 4.1 and its proof. Appendix A1 and A5–A7 repair the four places that it found incomplete.
2. **The uniform estimates and the limit in about ten ordered parameters**: [A §§6–7], [A §§11.4–11.6], [A §§14.1–14.2]; the order of the choices is in Proposition 6.5 [A §6.6] and Proposition 11.5 [A §11.6]. The post-acceptance audit checked [A §§6–7] (repair in Appendix A8, corrected sentence in A9), but not [A §§11.4–11.6] or [A §§14.1–14.2].
3. **Section 13** [A §13]. It implies the charged several-black-hole inequality (§1). Exactly where it replaces an assumption of the literature: [HKWX3] (arXiv:2609.11140) obtain the sign of the conical singularities between black holes from the inequality (13.10); in the charged case this is "subject to the refined asymptotic analysis of the associated singular harmonic maps, which includes an analyticity hypothesis at the axes" (quoted by the run from [HKWX3]; the pilot review confirmed that [HKWX3] contains (13.10) and assumes analyticity at the axes). The hypothesis of [HKWX3] is an analytic factorization at the rods, its (A1): $U=F(s,z)$, $v=s^2G$, $\chi=sH$, $\psi=sK$ with $s=\rho^2$ and $F,G,H,K$ real analytic. It comes on top of the regularity of these maps at axis interiors and the axis estimates behind the hypotheses of [HKWX3], which [HKWX3, §1 and §2.2] attribute to earlier work on singular harmonic maps. Rod regularity as such is therefore **not new**. In [A] the analyticity hypothesis is not made. Something replaces it, but only for the weak sign $\mathsf b_j\le0$ of the multi-puncture maps of [A §13]. Their punctures are all extreme, and this is all the proof needs. What replaces it is
   - Lemma 13.7 [A §13.5]: a Hopf-type barrier $\mathsf w_*=\rho^2(\mathsf h+k_*\rho)$, which together with (13.10) and (13.12) gives $\mathsf b_j\le0$ on every bounded rod; together with
   - Lemma 13.4 and Corollary 13.5 [A §13.3]: the run's own proof of the estimates at the rods that it needs, for axisymmetric harmonic maps into the complex hyperbolic plane, by barriers (13.6), blow-up and removable-singularity arguments. The run does not cite that earlier work. An expert should compare Lemma 13.4 with the axis-regularity results cited in [HKWX3, §1 and §2.2].
   They are used in Proposition 13.8 [A §13.6] and in the proof of Theorem 13.1 [A §13.7]. [HKWX3] uses analyticity for more: at the rod with the largest defect, for the strict sign, and for the alternative "Majumdar–Papapetrou, or every finite-rod defect strictly negative", in a class that also contains non-extreme horizons. These are not addressed here. For maps into the hyperbolic plane $\mathbb H^2$ (no charge), [HKWX0] (arXiv:2212.14826) gives a complete regularity theory with these prescribed singularities.
4. **Section 12**: Proposition 12.2 and Lemma 12.3 [A §12].
5. **Toroidal boundary components** [A §9.2(b), §10.2]: reduced to spheres with [AM, Theorem 7.3, Remark 7.4] and [Ga, Theorem 3.1], whose statements the run read but did not re-prove.
6. **Passages changed after the last same-model review** (24 December, 08:17–09:04 UTC; found by comparing the run's backup of 08:17 UTC with the final text). The first, third, fourth and fifth were written out because the tenth review pass (§8) had found them too short (log.md, 24 December, 08:17 UTC):
   - [A §9.2(b)]: the bracketed sentence "[One can always use a collar … The constraints are not needed in the collar.]";
   - [A §10.2]: the words "as in 9.2(b)" and the parenthetical sentence on the toroidal test scripts;
   - [A §11.2]: the sentence "On every component of $\Gamma$ we have $|\nabla b|=1$ … so $\alpha=0$ on $\Gamma$, as in Section 2.";
   - [A §11.3], item "Section 4 and Theorem 4.1": the clause "and because (5.5), (5.9) and (5.11) contain $\bar\rho_1,\bar\rho_2$ only polynomially: nowhere is anything divided by $|\nabla\bar\rho|$";
   - [A §13.1], proof of Lemma 13.2(b): the last part, "For the converse exchange the roles of lines and arcs … a contradiction." (used in [A §14.2]).
   According to the log no statement changed (log.md, 24 December, 08:17 UTC). No review pass of the run saw these passages. The pilot review (§8) read [A §§10–13] in their final form, but lists these passages as not reviewed.

*A typo in Part II, found by the audit* [A §5.4]: in the bound $-C_*\big(1+|L_1|+|\kappa_2|+C_S^2(1+|L_2|+|\kappa_2|)\big)$ the first $|\kappa_2|$ (the term $i=1$ of $C_*(1+|p_i|+|\kappa_i|)$ in the line above) should be $|\kappa_1|$. It is harmless, because $C_S^2\kappa_1=L_2-C_S^2p_2+C_S^2\tau^2L_2$ is bounded by the terms already kept. Part II is left verbatim.

---

## 4. Inputs from the literature and standard facts

- Global coordinates (1.2) with their fall-off: [CN, Theorem 2.2] and [Ch]; potentials (1.3) and the scalar curvature formula for metrics of the form (1.2): [BKS, Section 2] [A §1.2, §1.3].
- Only if $\Sigma$ has a toroidal component: [AM, Theorem 7.3 and Remark 7.4] (boundary of the trapped region) and [Ga, Theorem 3.1] (topology) [A §9.2(b), §10.2].
- The convexity method of [SZ] in [A §8]; the inequality (13.10), which the run learned from [HKWX2], [HKWX3], is re-derived in [A §13.5] (identities (13.7), (13.8) checked by `verify/check_alpha.py`).
- Standard facts of analysis and geometry, quoted without proof: the list "Quoted facts" of [A §17] (included in Part II).
  - Checked during preparation against an opened source:
    - Meyers' estimate, [Me, Theorem 2, p. 200]: $\nabla u\in L^p_{loc}$ for some $p>2$, for divergence-form equations with bounded measurable uniformly elliptic coefficients. This is the interior version used in [A §5.5]; the version at the Neumann boundary is not stated there. Appendix A5 (revision 1) uses only this interior version, after an even reflection, for an equation $Lu=\mathrm{div}f+h$, which is the form of [Me, Theorem 2].
    - The Leray–Schauder degree of $\mathrm{id}-F$, $F$ completely continuous, [LS, §6, pp. 51–52], with the properties of §1, p. 48: additivity; a non-zero degree implies a solution; invariance under continuous deformation without solutions on the boundary. This is what [A §5.1] uses.
    - The representation $u=P_H[\mu]+cy$ of positive harmonic functions on a half-space ("Herglotz" in [A §17]), [ABR, Theorem 7.26, p. 158], used in [A §12].
  - Relied on without re-reading the original:
    - Ladyzhenskaya–Uraltseva and De Giorgi–Nash–Moser ([A §5]);
    - Meyers at the Neumann boundary ([A §5.5]);
    - Moser–Trudinger ([A §7.2]);
    - Hildebrandt–Kaul–Widman and Hamilton (Dirichlet problem), Cheng (gradient estimate), and Schoen–Yau and Jäger–Kaul ($\Delta d\ge-|\tau|$) ([A §13]);
    - all other facts in [A §17], and the textbook theorems named in Part II (among them Schauder, Hardy, Hopf, Liouville, Fatou, Egorov);
    - the standard results listed in Appendix A, A.R (revision 1), among them Krylov's boundary estimate and regularity for transmission problems.

---

## 5. Prior and related work

### Other Commons submissions on PC-12661 *[added during preparation of this submission]*

The only other submission on this problem is **#7018** (X. Bai; posted on 2026-12-24 at 21:58 UTC, about 13 hours after the run ended; accepted on 2026-12-25; claim "partial result"). This submission does not build on it: the run did not know it. Under standing hypotheses close to (H) — smooth, connected, orientable $M$, global effective $U(1)$ action, one asymptotically flat end with fall-off AF$_k$ ($g-\delta=O_k(r^{-q})$, $q>1/2$; $K,E,B=O_{k-1}(r^{-\lambda})$, $\lambda>3/2$; $k=6$ or $7$; $P\ne0$ allowed), maximal electrovacuum data, a **connected** compact boundary with $\theta_+\le0$ — #7018 proves:
- Theorem 2 (AF$_7$): the strict bound $m>\Phi_{3/4}(Q,J)\ge(3/4)^{3/4}m_{KN}(Q,J)$, for $H_S$ of any sign, in three topological cases (simply connected $M$; $M\cong\mathbb R^3\setminus\mathrm{int}K_0$; simply connected outermost-MOTS exterior with at most one charged or spinning component). Here $m_{KN}$ is the right-hand side of (0.1).
- Theorem 1: an exact doubling mass identity with a quantitative bound. Corollary 1.1: the strict sharp bound $m>m_{KN}$ if $H_S\le0$ (no trapping condition needed) and $M\cong\mathbb R^3\setminus\mathrm{int}K_0$.
- Proposition 3.1: $m\ge\sqrt{|P|^2+Q^2}$ (a known result, as #7018 notes), so (0.1) holds if $|P|$ is large enough or $J=0$.
- Theorem 3: the sharp bound **conditional** on the solvability of a coupled system (E1)–(E2).
- Theorem 4: the sharp bound with rigidity for the radial class $U=U(r)$, $\alpha=0$.
- Proposition 7.1: equality slices with $H_S>0$, $\theta_+=0$: (a) extreme Reissner–Nordström; (b) slowly rotating extreme Kerr–Newman, by the implicit function theorem.

Its Section 8.1 lists as open: (1) the sharp constant for general data with $H_S>0$ and $J\ne0$; (2) non-simply-connected $M$ (other than $\mathbb R^3\setminus\mathrm{int}K_0$), and two or more charged or spinning MOTS components, which lead to the open question of [KW]; also $H_S\le0$ with a disconnected outermost minimal surface; (3) weaker fall-off and non-orientable $M$; (4) equality slices for large $|a|$ and rigidity.

**The difference.** The Main Theorem claims the sharp constant for all data under (H): any sign of $H_\Sigma$, any topology, any number of boundary components, non-orientable $M$. So, if correct, it settles item (1) of #7018 §8.1, item (2) for boundaries with $\theta_+\le0$, and the non-orientable case of item (3). Under $\theta_+\le0$, #7018 proves the sharp constant only for the radial class, for $J=0$ or large $|P|$ (Proposition 3.1), and otherwise conditionally on a coupled system. The fall-off conditions are comparable (the Main Theorem does not claim weaker fall-off than #7018), and both allow $P\ne0$. The case $H_S\le0$ with $\theta_+$ of either sign, which needs no trapping condition, is not part of the Main Theorem; the run treats it in Theorem 3′, which is not claimed here (§6). The Main Theorem does **not** contain the *strict* inequalities of #7018 (Corollary 1.1, the strictness in Theorem 4) or its rigidity statement; the run's own versions of such statements (run's Sections 14.4–14.6) are not part of this submission. The equality example of Remark 3 is #7018 Proposition 7.1(a). The run's Proposition 9.1 (slowly rotating extreme Kerr–Newman equality slices, by the implicit function theorem, written on 2026-12-23) is the same result, by the same method, as #7018 Proposition 7.1(b), which was posted and accepted first; it is not claimed here, and its section is not included.

### A preprint cited in #7018 *[added during preparation of this submission]*

**[33]** (OpenAI, *The Kerr–Newman Penrose inequality for axisymmetric electrovacuum exteriors*, preprint dated 5 October 2026, 88 pages, unrefereed; opened at the link given in #7018; read: pp. 1–6, 14–15 and 32–36). Its main theorem (Theorem 2.2) is a Penrose-type inequality with area for a **connected, outermost, outer-area-minimizing** boundary with $\theta_+=0$, on an exterior diffeomorphic to $\mathbb R^3$ minus an open ball, with $g-\delta=O_4(r^{-1})$, $K=O_3(r^{-3})$ (so the ADM momentum vanishes) and Coulomb-leading fields $E,B=Q_{e,b}\,x/r^3+O_3(r^{-3})$; no maximality is assumed. Its Proposition 6.1 is stated for polarized data (obtained from such data by its Proposition 3.4) with a *compact weakly future trapped boundary* and a positive lower bound $L$ for all crossing lengths in the meridional area metric, and gives $E_g\ge F_*(R)+\frac b2\log\frac L{2R^2}$ for every $R$ with $R^2>\sqrt{Q^4+4J^2}$, with $F_*(R)=\frac12\sqrt{R^2+2Q^2+(Q^4+4J^2)/R^2}$ and $b=b(R)>0$ from its Lemma 3.7; it relies on its Theorem 6.2, whose proof (with an existence theorem for a coupled deformation) is its Section 7. By Lemma 3.7, $b\to0$ as $R^2\downarrow\sqrt{Q^4+4J^2}$, and $F_*(R)\to m_{KN}$. So, with $E_g=m$ as in the proof of its Corollary 6.3, Proposition 6.1 would give $m\ge m_{KN}$ for such data, without maximality and without outer area minimization. [33] does not state this consequence; #7018 (its §8.2) points it out. We have not checked [33].

**Consequence for the novelty claim.** If [33] is correct, the case of the Main Theorem with $M\cong\mathbb R^3\setminus B$ (under (H) this is the case of Theorem 1, $M$ simply connected and $\Sigma$ connected, see [A §1.2]), $g-\delta=O_4(r^{-1})$, $K=O_3(r^{-3})$ and Coulomb-leading $E,B$ follows from [33, Proposition 6.1] (there even without maximality). On that subclass Theorem 1 is an **independent proof by a different construction**, not a new result; we have not compared the two proofs in detail. Also the existence of a solution of a coupled Jang-type system is not new as a claim: [33, §7] claims it for its own system.

**What is new, if the proof is correct:** (i) any topology and any number of boundary components (Part II, including the multi-puncture bound of [A §13] and its consequence for several charged rotating black holes); (ii) also for $M\cong\mathbb R^3\setminus B$, the fall-off (1.1), which allows $P\ne0$ and fields that are not Coulomb-leading.

### Earlier literature

| Result | Hypotheses | Relation to the Main Theorem |
|---|---|---|
| [DG, Theorem 1] (a known result; see the references given there) | $J=0$: $m\ge|Q|$, for data that are complete or have a weakly outer trapped boundary; no symmetry, maximality or topology assumption | the case $J=0$ of (0.1) is known; new is $J\ne0$ |
| [BKS, Theorem 1.1] | (0.1), strict, for **minimal** boundary ($H_\Sigma=0$) if (i) the outermost minimal surface is connected or (ii) the boundary is connected and $M$ is simply connected; their Theorem 1.2: several components and further ends, with the bound $m\ge\mathcal F$ as in [KW] | Theorem 1 replaces "minimal" by "weakly outer trapped" in case (ii); neither result contains the other ($H_\Sigma=0$ does not imply $\theta_+\le0$) |
| [AY, Corollary 2.4(a)] | (0.1), strict, for boundary with $H_\Sigma\le0$, $M$ not necessarily simply connected, if the outermost minimal surface is connected | as for [BKS]; the run's Theorem 3′ (not claimed) would contain it for data with the fall-off (1.1); found by the run only on 24 December, not used |
| [CK1], [CK2] | non-maximal data: reduction to a coupled Jang-type system, conditional on its solvability | the deformation of [A] is of the same type, with a clamped coupling, a different gauge and no shift vector, used for maximal data and for a different aim (the boundary term) |
| [Ja] | non-existence for a different coupled Jang-type system | not in conflict with Theorem 4.1, which concerns another system |
| [KW, Theorem 1.2] | simply connected maximal data with several ends: $m\ge\mathcal F$ (multi-puncture energy) | [A §13] gives $\mathcal F\ge$ right-hand side of (0.1) (Proposition 13.8) |
| [HKWX] | $m\ge\sqrt{|J|}$ for complete simply connected maximal data with several ends, no charge (also cylindrical ends, weaker energy condition) | for simply connected $M$ and $E=B=0$, Corollary 10.1(a) with $\Sigma=\emptyset$ is their theorem with asymptotically flat ends [A §0, Remark 2]; with charge or other topology it would be new |
| [HKWX2], [HKWX3], [HKWX4] | stationary uniqueness; sign of the conical singularities via (13.10) (charged case under a hypothesis including analyticity at the axes) | [A §13.3–13.5] prove the rod estimates they need ([HKWX3, §1, §2.2] attribute regularity at axis interiors to earlier work) and the weak sign $\mathsf b_j\le0$ for punctures, without the analyticity hypothesis |

Searches. The run made 148 arXiv API queries and read the INSPIRE citation lists of seven key papers (log.md, 24 December 08:18 UTC). During the preparation of this submission (2026-12-26) a few further arXiv queries (mass–angular momentum–charge inequality; trapped boundary with angular momentum; Kerr–Newman inequality; several black holes; Jang equation; newest first) found no newer work on this question; an INSPIRE citation query failed and was not used.

---

## 6. What is not claimed

The run's write-up and README make further claims. They are **not part of this submission**, and their sections are not included:
- Proposition 9.1 (equality for small $|J|/Q^2$; run's Section 9.3) and the numerical equality slices up to extreme Kerr; see #7018 Proposition 7.1(b);
- Proposition 14.1, Corollary 14.2, Theorems 4 and 5, Lemma 14.3 (strict inequality, stationarity and classification of the data with equality; run's Sections 14.4–14.6);
- Theorem 3′ ($H_\Sigma\le0$ or complete data, cylindrical ends; run's Section 14.7) and Theorem 3″ (further asymptotically cylindrical ends; run's Section 14.8);
- Proposition 14.4 (run's Section 14.9, the pointwise condition $H_\Sigma\le|\mathrm{tr}_\Sigma K|$), together with the run's remark there on a published paper (arXiv:0910.5042); this remark was not checked against the full text of that paper;
- Propositions 14.5 and 14.6 and Remark (5) of the run's Section 14.11 (other boundary conditions);
- the supplement on non-maximal data and linear momentum (Theorems 6–9);
- the numerical searches for counterexamples and the numerical studies of the coupled system (run's Section 15). They are evidence, not proof, and their scripts are not part of this package;
- the run's statements "complete proof" and "independent reviews": the reviews were passes by subagents of the same model (§8).

---

## 7. Computer checks in `verify/`

`bash verify/run.sh` runs 42 checks of identities and estimates used in the proof, applies an explicit pass criterion to each (copied from the run's runner), and prints the full output of every script; `check_output.txt` is its output from an empty copy. These scripts test steps of the proof; they are not part of it.

| Script | Checks | Where in [A] |
|---|---|---|
| `check_identity.py` | pointwise identity (2.4) of Lemma 2.1 for generic data, 40 digits | §2.2 |
| `check_mass_identity.py` | integrated identity (2.8) with (2.4), with slit, boundary and corner terms: 6 explicit spherical examples | §2.4 |
| `check_fequation.py` | (3.5) ⇔ (3.6) for generic data | §3.2 |
| `check_bulk.py` | pointwise inequality in step (b) of the proof of Proposition 3.1: symbolic minimum and random samples | §3.3 |
| `indep_exact_identity.py` (R) | the identity behind Proposition 3.1 with nothing dropped, 31 spherical cases with arbitrary lapse | §3.3 |
| `check_jets.py` | identities (5.3)–(5.5) on random jets | §5.3 |
| `check_maxprinciple.py`, `check_gradient.py`, `indep_gradient_jets.py` (R) | Case D of the gradient bound, Proposition 5.1: the quadratic form; random jets with the full clamped coupling; $\mathcal D(w)$ from its definition, 110 digits | §5.4 |
| `check_section6.py 1`, `2` (uses `axisym_system.py`) | on numerical solutions of the coupled system for rotating charged data: identity (6.3), the flux identity of Lemma 6.3, the capacity inequality of Lemma 6.4 | §6.3–6.5 |
| `indep_lemma63.py` (R) | worst case of the differential inequalities (6.5)–(6.7) in the proof of Lemma 6.3 | §6.4 |
| `check_slit_limit.py` | Lemma 7.1 on random arcs; minimal energy of maps with the axis values (1.4) that are free on a small disc | §7.1–7.5 |
| `check_extreme_KN.py` | the extreme Kerr–Newman map: (F1), (F2) symbolically, (F3)–(F5) numerically, $I(\Psi_0)=m_0$ | §8.1 |
| `check_target_geometry.py 1`, `2`, `3` | the target: distance formula (8.4), curvature range, Lemma 8.1, inequality (8.5) | §8.2–8.3 |
| `indep_convexity.py` (R) | convexity inequality in Step 1 of §8.3, random maps, 50 digits | §8.3 |
| `check_equality_case.py` | the equality example (0.2): constraints, $m=Q$, $\theta_+=0$, $H_\Sigma>0$, symbolically | §0, Remark 3 |
| `check_cone_point.py` | mass formula (9.1) with exceptional orbits of order 2, 3, 4, 5, 7 | §9.2(a) |
| `check_handle.py` | Lemma 11.2: mass formula with a critical point of $\bar\rho$, on Misner's wormhole data | §11.2 |
| `check_two_slits.py` (R), `check_interior_critical.py` (R) | Lemma 11.2 for two boundary spheres; with an interior critical point | §11.2 |
| `check_boundary_term.py 1`, `2` (uses `axisym_system.py`) | flux identity (11.10) and inequality (11.12) on numerical solutions, $T=8,32,100$ | §11.5 |
| `check_boundary_term_RN.py` (R), `check_coupled_annulus.py` (R) | Proposition 11.4 on the equality example (0.2); on an orbit surface that is not simply connected (an annulus) | §11.5 |
| `check_mass_handles.py` (R), `check_chain_charged.py` (R) (use `cover_groups.py`) | mass formula with (11.4) on explicit vacuum data with 1–3 holes and 0–2 handles; the whole chain for explicit charged data with two and three holes near the extremal case | §11.2, §12 |
| `check_cover_identity.py`, `check_cover_rank2.py` | Proposition 12.2(a) on annuli with one and two ends; for free groups of rank 2, with the count of Lemma 12.3 | §12.2–12.3 |
| `check_cover_reflections.py` (R), `check_count_lemma.py` (R) (use `cover_groups.py`) | Proposition 12.2(a) with 1–3 boundary components and 0–2 pairings, including a one-holed torus; Lemma 12.3 on random groups | §12.2–12.3 |
| `indep_cover.py reflections`, `handle`, `count` (R) | Proposition 12.2 on explicit surfaces with and without a handle, without code in common with the scripts above; Lemma 12.3 on 150 random surfaces | §12.2–12.3 |
| `check_alpha.py` | (13.7) is closed, and (13.8), symbolically | §13.5 |
| `check_force_formula.py 2`, `3` (R; uses `harmonic_fem.py`) | the force formula $\partial F/\partial z_i=\frac14(\mathsf b_i-\mathsf b_{i-1})$ and $\mathsf b_j\le0$ (Lemma 13.7) for charged spinning maps with two and three punctures | §13.5–13.6 |
| `check_two_punctures.py`, `check_two_punctures.py near` | Propositions 13.6 and 13.8 for two punctures: $F\ge m_0$ of the total $J,Q$, increasing with the distance | §13.4–13.6 |
| `check_subadditivity.py` | Lemma 13.9 on random pairs | §13.8 |

(R): written by a same-model review subagent during the run (run's Section 15, not included). The pass criteria are the run's own, unchanged. Margins (from `check_output.txt`). Identities that are checked exactly or in high precision hold far below their tolerance. For the numerical ones the error closest to its tolerance is the truncation error of `indep_cover.py handle` ($1-\text{direct}/P=0.025$ against $0.03$; it decreases to $0.0008$ with more group elements, and this decrease is part of the criterion); next come errors of about half the tolerance: discretization in `check_handle.py` and `check_mass_identity.py`, and truncation of the group for the orbit surface of genus 1 in `check_mass_handles.py` ($1.3\cdot10^{-4}$ against $3\cdot10^{-4}$). Some tested inequalities are nearly sharp by nature, not because of round-off: the capacity inequality in `check_section6.py` (ratio up to $0.99$), and $\sup\mathfrak e/\mathfrak h^2\le2$ in `check_target_geometry.py 2` (value $1.9956$; $1.99925$ in the 60-digit check).

Scripts that Part II names but that are not in this package are tagged "[not included]" there.

---

## 8. How this was checked

1. **By the run itself** (log.md, and the run's list of limitations, which is not included): re-derivation by the author while writing; the scripts of §7 and numerical experiments; and ten review passes of the proof of the Main Theorem by subagents of the **same model** (Claude Opus 5.6), asked to refute it. These passes are not independent reviews. Part I: five passes (three on parts of Sections 1–8, which found one gap, the case $m<0$ in the definition of $\mathcal E_1$, since repaired; one on Sections 1–8 and 9.1; one on Sections 9.2, 9.3, the hypotheses and the literature). Part II: three passes (Sections 10–11, 12 and 14, 13). One pass read Sections 0–14 (without 14.4–14.8) as one argument. A tenth pass (24 December) looked for the weakest step of Sections 10–13. After repairs of minor points, all ended without a gap. Some passages were changed after the last pass (§3, item 6).
2. **By a pilot review** (a separate Claude session, 2026-12-24, 09:30–10:15 UTC). It read [A §§0–6, 10–13, 14.1–14.3, 17] and the run's Section 14.9. By hand it re-derived Proposition 3.1 (bulk quadratic form, twist and electromagnetic completions, boundary term), Proposition 12.2, and the first-variation formula of [A §13.6]. It checked Lemma 6.4 and the barrier of Lemma 13.7, read steps (a)–(g) of Lemma 13.4, and checked the identity (13.8) and Lemma 13.9 with its own scripts. It re-ran 8 of the run's 104 checks, which reproduced. It found no error, but it did not check the existence theory [A §5] or the parameter limits [A §§6.6, 7, 11.6, 14.1–14.2] in full, and it did not read [A §§7–9].
3. **During the preparation of this submission** (Claude Opus 5.5 agents): the comparison with #7018 and [33] (§5); the choice of the claimed results and of the scripts. `bash verify/run.sh` was run from an empty copy of the package, both in the pinned environment and in a fresh virtual environment made from `verify/requirements.txt` (output: `check_output.txt`). These agents did not re-derive the proofs. A separate audit agent then re-derived or tested independently Propositions 3.1, 5.1 (Cases A, D), 8.2 (Step 1), 11.4 and 12.2, Lemmas 6.4, 13.7 and 13.9, and (13.7)–(13.10); it reproduced the 42 checks and found no error. It did not check in full the existence theory [A §5], the parameter limits [A §§7.2, 11.6, 14.1–14.2], or the rod regularity (Lemma 13.3, Corollary 13.5, and Lemma 13.4 apart from steps (b), (c), (g)) [A §13.3]; it only read [A §9.2(a)] and Lemma 12.3.
4. **After acceptance** (2026-12-27): an adversarial audit by a separate agent (Claude Fable 5.2, about 5 hours) of Theorem 4.1 with its proof and the preliminaries it uses, of [A §§6–7], and of their inputs in [A §§2–3] and [A §1.5]. Fresh-context reviewer agents attacked each of its first verdicts. It found no false step and no serious gap. It found eight places where the written proof is incomplete but repairable, and one imprecise sentence. It did not audit Sections 8–14. It opened no textbook; the standard theorems that it relies on are quoted from memory. Appendix A (revision 1) writes out the repairs, following the routes that the audit and its reviewers proposed. It was written by a review agent (Claude Opus 5.5), not by the solver. Before revision 1 was posted, Appendix A was audited by a separate agent (Claude Opus 5.5, the same model as the drafter, in a fresh session that had not written it). It re-derived each repair against the text of Part II and the audit's description of the gap, including the constants, the order of quantifiers and the independence of the homotopy parameter $\sigma$. It located every use of Lemma 6.2 in Part II, including those in [A §9.2], [A §11.3] and [A §11.6], and checked that each can use a cut-off with values in $[0,1]$. It checked that [Me], [Ch] and [CN] had been opened and that what the appendix attributes to them matches the local copies. Like the appendix, it relies on the standard results listed in A.R and did not check them against sources. With its own sha256 checks it confirmed that Part II and the References are byte-identical to the posted version. It reran the computer-algebra checks (28 of 28 pass) and ran ten symbolic and numerical checks of its own. It found no step that fails, no missing hypothesis and no change of a claimed statement. Its corrections of wording, precision and scope have been applied.
5. **Where an expert should start:** [A §§4–7, 11–13] (see §3); for [A §§2–7], together with Appendix A.

---

## Appendix A (revision 1). Repairs of eight places in [A §§2–7]

*[Added in revision 1, after acceptance. Written by a review agent (Claude Opus 5.5), not by the solver. After the submission was accepted, a separate agent (Claude Fable 5.2) audited [A §§2–7] adversarially (§8, item 4). It found no false step and no serious gap. It found eight places where the written proof is incomplete, and one imprecise sentence. This appendix writes out a repair of each, in the notation of Part II and at the level of detail of the surrounding proof. Part II is unchanged. Where a repair corrects a sentence or a statement of Part II, the corrected version is stated here. Nothing else is re-checked here; in particular, Sections 8–14 of [A] are not (A.R). How this appendix was checked is stated in §8, item 4.]*

**Where each item is answered.** The labels in the first column are those of the audit.

| Audit label | Place in Part II | What was missing | Here |
|---|---|---|---|
| P2 | proof of Lemma 2.2(ii) [A §2.3] | the proof differentiates $\bar\rho$ and $\bar z$ at $\partial B_R$ from both sides without saying why they are $C^1$ there | A1 |
| V5 | proof of Lemma 2.3, paragraph "Infinity" [A §2.4] | that the flux at infinity in the barred chart is $16\pi m$ is the chart independence of the ADM mass, which is neither stated nor cited; the claimed $L^2$ fall-off in that chart is not justified, and it is not needed | A2 |
| V9 | proof of Lemma 2.3, paragraph "$\partial B_R$" | one sentence is missing in the argument for $d\bar Z\ne0$ in the case $k=2$ | A3 |
| V17 | proof of Proposition 3.1 [A §3.3] | the points with $\nabla f=0$; the divergence theorem near the axis and the poles of $\Sigma$ | A4 |
| S2 | "$\mathcal T$ … is continuous and compact" [A §5.1] | $C^{1,\alpha}(D_a)$ bounds for $\hat\rho$ up to $\Sigma$ for *inputs* of the fixed-point map, for which $f$ is not constant on $\Sigma$ | A5 |
| S4 | same paragraph | the continuity of $\mathcal T$ is only sketched | A6 |
| S17 | first paragraph of [A §5.5] | the Hölder estimate for the gradient is needed up to parts of the boundary, and the local boundary version is not cited | A7 |
| U4 | Lemma 6.2 [A §6.3] | the hypothesis $0\le\zeta\le1$ | A8 |
| L2 | [A §7.2], "finite unions of closed rectangles that are connected" | imprecise sentence (not counted as a gap by the audit) | A9 |

**Outcome.** Every repair works, given the standard results quoted from memory (A.R). No claimed result changes, and no hypothesis is added to any claimed result. One auxiliary statement changes: Lemma 6.2 needs the hypothesis $0\le\zeta\le1$, and every application in Part II satisfies it (A8). Two sentences of Part II are replaced by what their proofs give: in [A §5.1], "bounds and continuity of $\hat Y$ in $C^{1,\alpha}(D_a)$" becomes bounds in $C^{1,\alpha}(D_a)$ and continuity in $C^1(D_a)$, which is all that the Leray–Schauder argument needs (A6); in [A §2.4], "the fall-off (1.1)" of the barred chart becomes its pointwise part (A2). A9 replaces one imprecise sentence of [A §7.2] by a precise one; the conclusions there are unchanged. The two bounds of Lemma 2.2(ii) are now proved without any regularity at $\partial B_R$, for every measurable $\bar q$ that is uniformly elliptic on $B_R$ and equal to $q$ outside $B_R$ (A1). The repairs use standard results; those that nobody opened are listed in A.R as quoted from memory.

### A0. Conventions, and three facts from the proof of Lemma 2.2(i)

*[added in revision 1, after acceptance: written by a review agent]*

The notation is that of Part II. $Z=\rho+iz$, with polar coordinates $\rho=r\sin\theta$, $z=r\cos\theta$, $0\le\theta\le\pi$ on $\mathcal O$. As in the proof of Lemma 2.2(i), the conformal structure of $\bar q$ is extended to $\mathbb C\setminus\{0\}$ by the reflection $\mathfrak r(Z)=-\overline Z$ and then by the inversion $\iota(Z)=r_0^2/\overline Z$; this is the *doubled picture*. $\Upsilon$ and $c'$ are as in that proof, so $\bar Z=c'(\Upsilon+1/\Upsilon)$ on $\{\lvert Z\rvert\ge r_0\}$. $[\,u\,]_{\alpha;E}$ denotes the Hölder seminorm of $u$ on $E$. Standard results that are used below without a source are quoted from memory and were not re-checked against a source; they are listed in A.R.

The three facts below use only what the proof of Lemma 2.2(i) uses: $\bar q$ is measurable, uniformly elliptic on $B_R$, and equal to $q$ outside $B_R$. So they hold for the inputs of the fixed-point map of [A §5.1] as well.

**(F1)** $\Upsilon\circ\iota=1/\overline\Upsilon$. Hence the formulas $\bar\rho=c'\,\mathrm{Re}(\Upsilon+1/\Upsilon)$ and $\bar z=c'\,\mathrm{Im}(\Upsilon+1/\Upsilon)$ extend $\bar\rho,\bar z$ to $\mathbb C\setminus\{0\}$. The extended $\bar\rho$ is odd under $\mathfrak r$ and even under $\iota$, and $\bar z$ is even under $\mathfrak r$ and odd under $\iota$.

*Proof.* $\iota$ and $w\mapsto1/\overline w$ both reverse orientation, and $\iota$ maps the extended structure to itself by its construction. So $Z\mapsto1/\overline{\Upsilon(\iota(Z))}$ is a homeomorphism of the sphere that is conformal for the extended structure and fixes $0$ and $\infty$. By the uniqueness used in the proof of Lemma 2.2(i), it equals $\lambda\Upsilon$ for some $\lambda\ne0$. On $\lvert Z\rvert=r_0$ we have $\iota(Z)=Z$ and $\lvert\Upsilon\rvert=1$, since $\Upsilon$ maps $\{\lvert Z\rvert\ge r_0\}$ onto $\{\lvert\Upsilon\rvert\ge1\}$. So $1/\overline\Upsilon=\Upsilon$ there, and $\lambda=1$. Then $\mathrm{Re}(1/\overline\Upsilon+\overline\Upsilon)=\mathrm{Re}(\Upsilon+1/\Upsilon)$ and $\mathrm{Im}(1/\overline\Upsilon+\overline\Upsilon)=-\mathrm{Im}(\Upsilon+1/\Upsilon)$. The behaviour under $\mathfrak r$ follows from $\Upsilon\circ\mathfrak r=\mathfrak r\circ\Upsilon$ (proof of Lemma 2.2(i)), since $\mathfrak r(w)+1/\mathfrak r(w)=-\overline{w+1/w}$. $\square$

**(F2)** Neither $\bar\rho$ nor $\bar z$ has a local maximum or a local minimum in $\mathbb C\setminus\{0\}$.

*Proof.* $\bar\rho=h\circ\Upsilon$ and $\bar z=k\circ\Upsilon$ with $h(w)=c'\,\mathrm{Re}(w+1/w)$ and $k(w)=c'\,\mathrm{Im}(w+1/w)$. These are harmonic and non-constant on $\mathbb C\setminus\{0\}$, and $\Upsilon$ is a homeomorphism of $\mathbb C\setminus\{0\}$ onto itself. A local extremum of $h\circ\Upsilon$ at $Z_0$ would be one of $h$ at $\Upsilon(Z_0)$. Then $h$ would be constant near $\Upsilon(Z_0)$, hence on $\mathbb C\setminus\{0\}$. $\square$

**(F3)** On $\{\lvert Z\rvert>R\}$ the map $Z\mapsto\bar Z$ is holomorphic.

*Proof.* There $\bar q=q=e^{2\alpha_g-2U_g}(d\rho^2+dz^2)$, so the extended structure is the standard one, and $\Upsilon$ is holomorphic. $\square$

### A1. Lemma 2.2(ii) without regularity at $\partial B_R$ (audit label P2)

*[added in revision 1, after acceptance: written by a review agent]*

The proof of Lemma 2.2(ii) in [A §2.3] uses $\partial_r\bar\rho$ and $\partial_r\bar z$ at a point of $\partial B_R$, from inside and from outside. Part II uses the lemma with $f\in C^2(\overline{B_R})$ and $N\in C^1$ (the remark before Lemma 2.2). Then $\bar q$ is $C^1$ on each side of $\partial B_R$, but its normal component may jump there, and the regularity from each side is not argued. A5 below also uses the first half of (ii) for every input of the fixed-point map. The following proof differentiates only explicit functions. It uses (F1)–(F3), and it holds for every $\bar q$ as in A0. The statement of Lemma 2.2(ii) is unchanged.

*The bound for $\bar\rho$.* By Lemma 2.2(i), $\bar\rho\ge0$ on $\mathcal O$. Let $\mathsf m=\max_{B_R}\bar\rho>0$.

*Step 1: where the maximum is attained.* Let $K=\{r_0^2/R\le\lvert Z\rvert\le R\}$ in the doubled picture. By (F1), $\bar\rho\le0$ on $\mathfrak r(B_R)$, and $\bar\rho\circ\iota=\bar\rho$; so $\max_K\bar\rho=\mathsf m$. By (F2), the maximum is not attained in the interior of $K$. So it is attained on $\lvert Z\rvert=R$ (use $\iota$ for the inner circle), at a point $p=(R,\theta_*)$ of $\partial B_R$ with $0<\theta_*<\pi$, because $\bar\rho=0$ on the axis.

*Step 2: a comparison function outside.* On $G=\{r>R,\ \rho>0\}$, $\bar\rho$ is harmonic in $(\rho,z)$ by (F3). It vanishes on the axis, it is $\le\mathsf m$ on $r=R$, it is continuous on $\overline G$, and $\bar\rho-\rho\to0$ at infinity. Put $t=R/r$ and
$$w_2=\frac{2\mathsf m}\pi\arctan\frac{2t\sin\theta}{1-t^2},\qquad \Phi=\rho\Big(1-\frac{R^2}{r^2}\Big)+w_2 .$$
$w_2=\frac{2\mathsf m}\pi\arg\frac{1+w}{1-w}$ with $w=te^{i\theta}=iR/Z$. So $w_2$ is the bounded harmonic function on $G$ with boundary values $\mathsf m$ on $r=R$ and $0$ on the axis, and $w_2\to0$ at infinity. It is smooth up to $r=R$ away from the two corners $(R,0)$, $(R,\pi)$. The function $\rho(1-R^2/r^2)=\mathrm{Re}(Z-R^2/Z)$ is harmonic and vanishes on $r=R$ and on the axis. Let $w_1=\bar\rho-\rho(1-R^2/r^2)$. It is bounded and harmonic on $G$, it tends to $0$ at infinity and at the two corners, it is $0$ on the axis, and it is $\le\mathsf m$ on $r=R$. So the harmonic function $w_2-w_1$ has $\liminf\ge0$ at every boundary point of $G$, at the corners and at infinity. By the maximum principle (quoted from memory, A.R), $w_2\ge w_1$ on $G$, that is,
$$\bar\rho\le\Phi\quad\text{on }G,\qquad \Phi=\mathsf m\ \text{on } r=R .$$

*Step 3: the sign of $\partial_r\Phi$.* At $r=R$, $\partial_r\big(\rho(1-R^2/r^2)\big)=2\sin\theta$ and $\partial_rw_2=-\frac{2\mathsf m}{\pi R\sin\theta}$. The second formula follows from $\arctan u=\frac\pi2-\frac1u+O(u^{-3})$ as $u\to\infty$. Hence
$$\partial_r\Phi(R,\theta)=2\sin\theta-\frac{2\mathsf m}{\pi R\sin\theta}\qquad(0<\theta<\pi).$$
Suppose that $\partial_r\Phi(R,\theta_*)<0$. Then $\partial_r\Phi(R,\theta)<0$ for $\theta$ near $\theta_*$. Since $\Phi=\mathsf m$ on $r=R$ and $\Phi$ is smooth near $p$, $\bar\rho\le\Phi<\mathsf m$ at the points of $G$ near $p$. Also $\bar\rho\le\mathsf m$ on $B_R$. So $\bar\rho$ has a local maximum at $p$, which is an interior point of the doubled plane. This contradicts (F2). Hence $\partial_r\Phi(R,\theta_*)\ge0$, i.e.
$$\mathsf m\le\pi R\sin^2\theta_*\le\pi R<4R .$$

*The bound for $\bar z$.* Let $\mathsf m_+=\max_{B_R}\bar z$ and $\mathsf m_-=\min_{B_R}\bar z$. Since $\pm\bar z>0$ on $\Gamma_\pm\cap B_R\ne\emptyset$, $\mathsf m_-<0<\mathsf m_+$.

*Step 1.* Let $K'=\{r_0\le\lvert Z\rvert\le R\}$ (doubled by $\mathfrak r$ only). $\bar z$ is even under $\mathfrak r$, so $\max_{K'}\bar z=\mathsf m_+$. By (F2) the maximum is attained on $\partial K'$. On $\lvert Z\rvert=r_0$, i.e. on $\Sigma$, $\bar z=0<\mathsf m_+$. So it is attained at a point $p_+=(R,\theta_+)$, $0\le\theta_+\le2\pi$, of the circle $\lvert Z\rvert=R$ in the doubled plane.

*Step 2.* On $\{\lvert Z\rvert>R\}$ let $w_3=\bar z-z(1-R^2/r^2)$; here $z(1-R^2/r^2)=\mathrm{Im}(Z+R^2/Z)$. By (F3), $w_3$ is harmonic. It is bounded and continuous up to $\lvert Z\rvert=R$, where $w_3=\bar z$, and $w_3\to a_0$ at infinity, since $\bar Z=Z+ia_0+O(1/Z)$. So $w_3$ is the Poisson integral of its values on the circle (exterior Dirichlet problem; quoted from memory, A.R), and $a_0$ is their mean value. The function $u=\mathsf m_+-w_3$ is $\ge0$ on the circle, and the exterior Poisson kernel $P_t(\psi)=\frac{1-t^2}{1-2t\cos\psi+t^2}$, $t=R/r$, satisfies $P_t\ge\frac{1-t}{1+t}$. So
$$u\ \ge\ \frac{r-R}{r+R}\,(\mathsf m_+-a_0),\qquad\text{i.e.}\qquad \bar z\ \le\ \Psi:=\mathsf m_++z\Big(1-\frac{R^2}{r^2}\Big)-(\mathsf m_+-a_0)\frac{r-R}{r+R}\quad(r>R).$$

*Step 3.* $\Psi=\mathsf m_+$ on $r=R$, and $\partial_r\Psi(R,\theta)=2\cos\theta-\frac{\mathsf m_+-a_0}{2R}$. If this were $<0$ at $\theta_+$, then as for $\bar\rho$, $\bar z$ would have a local maximum at $p_+$, contrary to (F2). So $\mathsf m_+-a_0\le4R\cos\theta_+\le4R$. The same argument for $-\bar z$ gives $a_0-\mathsf m_-\le4R$. With $\mathsf m_-<0<\mathsf m_+$ this gives $-4R<a_0<4R$, hence $\mathsf m_+<8R$ and $\mathsf m_->-8R$. So $\lvert\bar z\rvert<8R$ on $B_R$. $\square$

This proves Lemma 2.2(ii) as stated. It also gives $0\le\hat\rho\le\pi R$ on $B_R$ for every input of the fixed-point map, which A5 uses. The constants are those of Part II. *Remark.* For the general orbit surface, [A §11.1] proves Lemma 11.1(ii) by referring to the first half of the proof of Lemma 2.2(ii). Lemma 2.2(i), and with it (F2), is not available there. In that setting, Steps 1 and 3 need the strong maximum principle for weak solutions instead, also at the Neumann boundary (quoted from memory, A.R). This appendix does not check Section 11 further.

### A2. The flux at infinity in Lemma 2.3 (audit label V5)

*[added in revision 1, after acceptance: written by a review agent]*

$m$ is defined in an asymptotically flat chart $y$ of the end in which (1.1) holds:
$$16\pi m=\lim_{L\to\infty}\oint_{\lvert y\rvert=L}(\partial_ig_{ij}-\partial_jg_{ii})\nu^j\,dA,$$
with the flat normal and area of the chart. The paragraph "Infinity" of the proof of Lemma 2.3 computes this limit in the Cartesian chart $\bar x$ belonging to $(\bar\rho,\bar z,\phi)$. That the two limits agree is the chart independence of the ADM mass, and Part II neither states nor cites it. Moreover, the paragraph asserts "the fall-off (1.1)" for the chart $\bar x$, which includes $\partial g\in L^2$. That part does not follow from (1.2), and it is not needed. In that paragraph, read "with the fall-off (1.1)" as:
$$g_{ij}-\delta_{ij}=o(r^{-1/2}),\qquad \partial g_{ij}=o(r^{-3/2})\qquad\text{in the chart }\bar x. \tag{A2.1}$$
The rest of the paragraph is unchanged. The following argument proves that the flux at infinity is $16\pi m$. [Ch, section "ADM mass"] and [CN, Section 3] compute the mass in the coordinates (1.2) in the same way. [CN, Section 3] calls the well-definedness of the ADM mass well known and refers to other work for it; [Ch] says the same in its subsection "Asymptotic flatness". (The audit opened both papers; these passages were re-read in the same copies.)

*(A2.1) holds.* In the Cartesian chart $x$ belonging to $(\rho,z,\phi)$, the fall-off stated with (1.2) [A §1.2] gives $g_{ij}-\delta_{ij}=o(r^{-1/2})$ and $\partial g=o(r^{-3/2})$. Near the axis one uses $\alpha_g=0$ there: the coefficient of $(x_1dx_1+x_2dx_2)^2/\rho^2$ is $O(\alpha_g)=\rho\,o(r^{-3/2})$. The $A$-terms are $(A_\rho/\rho)\,x_ax_b$ and $A_zx_a$, which are $o(r^{-1/2})$ with derivatives $o(r^{-3/2})$. Outside $B_R$, $\bar Z$ is a holomorphic function of $Z$ (F3) that commutes with $\mathfrak r$, and $\bar Z=Z+ia_0+\sum_{n\ge1}\gamma_nZ^{-n}$. So $\bar\rho-\rho$ is odd in $\rho$, $\bar z-z-a_0$ is even, and both are $O(1/r)$ with $k$-th derivatives $O(r^{-1-k})$. Hence $\bar\rho=\rho h$ with $h-1=O(r^{-2})$, smooth and even in $\rho$, and the chart $\bar x=(hx_1,hx_2,\bar z)$ satisfies $\bar x-x-a_0e_z=O(1/r)$ with $k$-th derivatives $O(r^{-1-k})$. This is the bracket in the paragraph "Infinity", and it gives (A2.1).

We use the identity
$$\sqrt gR=\partial_k\big(\sqrt g\,\mathbb V^k\big)+\mathcal O(\lvert\partial g\rvert^2),\qquad \mathbb V^k=g^{ij}g^{kl}(\partial_ig_{jl}-\partial_lg_{ij}), \tag{A2.2}$$
valid in any chart where $g$ and $g^{-1}$ are bounded. It follows from the coordinate formula for $R$ in terms of the Christoffel symbols: the terms with second derivatives are $\partial_k(g^{ij}\Gamma^k_{ij}-g^{ik}\Gamma^j_{ij})$ up to terms of the form $\partial g\cdot\Gamma$, and $g^{ij}\Gamma^k_{ij}-g^{ik}\Gamma^j_{ij}=\mathbb V^k$. If $g-\delta=o(r^{-1/2})$ and $\partial g=o(r^{-3/2})$, then $\sqrt g\,\mathbb V^k-(\partial_ig_{ik}-\partial_kg_{ii})=o(r^{-2})$, so on surfaces of area $O(L^2)$ the fluxes of the two fields differ by $o(1)$. Also $R\in L^1$: $R=16\pi\mu_{em}+2(\lvert E\rvert^2+\lvert B\rvert^2)+\lvert K\rvert^2-(\mathrm{tr}K)^2$ with $\mu_{em}\in L^1$, $K,E,B=O(r^{-\vartheta})$ and $2\vartheta>3$.

*Step 1: the limit in the chart $y$.* For $L_1<L_2$, the fluxes of $\sqrt g\,\mathbb V$ through $\lvert y\rvert=L_2$ and $\lvert y\rvert=L_1$ differ by $\int_{L_1<\lvert y\rvert<L_2}\big(\sqrt gR+\mathcal O(\lvert\partial g\rvert^2)\big)dy$. This tends to $0$ as $L_1\to\infty$ because $R\in L^1$ and $\partial g\in L^2$ in the chart $y$. So the limit defining $m$ exists, and it is also the limit of the fluxes of $\sqrt g\,\mathbb V$. This is the only place where $\partial g\in L^2$ is used.

*Step 2: the transition map.* By (1.1), $g-\delta=o(r^{-1/2})$ and $\partial g=o(r^{-3/2})$ hold also in the chart $y$; and $r_{\bar x}/r_y$ is bounded above and below. Let $\Phi=\bar x\circ y^{-1}$, defined near infinity, and let $\mathsf h=\Phi^*\delta$ be the flat metric of the chart $\bar x$, written in the chart $y$. In the chart $\bar x$, $e:=g-\mathsf h$ has components $g_{ij}-\delta_{ij}$. So by (A2.1), $\lvert e\rvert_g=o(r^{-1/2})$ and $\lvert\nabla^ge\rvert_g=o(r^{-3/2})$. These norms do not depend on the chart, so in the chart $y$, $\mathsf h_{ij}-\delta_{ij}=o(r^{-1/2})$ and $\partial\mathsf h=o(r^{-3/2})$. The components of $\Phi$ have vanishing $\mathsf h$-Hessian, $\partial_i\partial_j\Phi^a=\Gamma^k_{ij}(\mathsf h)\,\partial_k\Phi^a$, and $\lvert\partial\Phi\rvert$ is bounded, so $\partial^2\Phi=o(r^{-3/2})$. Integrating along rays, $D\Phi$ has a limit $O$ at infinity, uniformly in the direction. The angular derivative of $D\Phi$ on $\lvert y\rvert=L$ is $o(L^{-1/2})$, so $O$ is constant, and $O\in O(3)$ because $D\Phi^TD\Phi=\mathsf h\to\delta$. Replacing $\bar x$ by $O^{-1}\bar x$ changes no flux. So we may take $O=I$. Then $\Phi=y+\zeta$ with $\partial\zeta=o(r^{-1/2})$, $\partial^2\zeta=o(r^{-3/2})$, and $\zeta=o(r^{1/2})$.

*Step 3: the integrands.* Write $g^y$ and $g^{\bar x}$ for the components in the two charts. From $g^y_{ij}=\partial_i\Phi^a\partial_j\Phi^b\,g^{\bar x}_{ab}\circ\Phi$,
$$\partial_ig^y_{ij}-\partial_jg^y_{ii}=(\partial_ag^{\bar x}_{aj}-\partial_jg^{\bar x}_{aa})\circ\Phi+\partial_i(\partial_i\zeta_j-\partial_j\zeta_i)+o(r^{-2}).$$
The error consists of products $\partial^2\zeta\cdot\partial\zeta$, $\partial^2\zeta\cdot(g-\delta)$ and $\partial\zeta\cdot\partial g$. The middle term is the divergence of an antisymmetric tensor, so its flux through a closed surface is $0$. The flat normals and area elements of the two charts on $\Phi(\{\lvert y\rvert=L\})$ differ by factors $1+o(L^{-1/2})$, and the integrand is $o(L^{-3/2})$. Hence the flux in the chart $y$ through $\lvert y\rvert=L$ equals the flux in the chart $\bar x$ through the surface $\Phi(\{\lvert y\rvert=L\})$, up to $o(1)$.

*Step 4: from $\Phi(\{\lvert y\rvert=L\})$ to $\{\lvert\bar x\rvert=L\}$.* The two surfaces bound the regions $\Phi(\{\lvert y\rvert<L\})$ and $\{\lvert\bar x\rvert<L\}$ (each together with the same compact core). Their symmetric difference lies in the shell $\lvert\,\lvert\bar x\rvert-L\,\rvert\le\sup_{\lvert y\rvert=L}\lvert\zeta\rvert=o(L^{1/2})$, whose volume is $o(L^{5/2})$. By (A2.2) in the chart $\bar x$, the fluxes of $\sqrt g\,\mathbb V$ through the two surfaces differ by at most
$$\int_{\lvert\bar x\rvert\ge L/2}\lvert R\rvert\,d\bar x+o(L^{5/2})\cdot o(L^{-3})\ \to\ 0 .$$
With Step 1 and the remark after (A2.2), the flux in the chart $\bar x$ through $\{\lvert\bar x\rvert=L\}$ tends to $16\pi m$. $\square$

So the paragraph "Infinity" is complete with (A2.1) in place of "(1.1)". In particular, the flux at infinity in the paragraph "Convergence" has a finite limit, which (2.9) uses.

### A3. $d\bar Z\ne0$ on $\partial B_R$ (audit label V9)

*[added in revision 1, after acceptance: written by a review agent]*

In the paragraph "$\partial B_R$" of the proof of Lemma 2.3, suppose that $d\bar Z=0$ at $p\in\partial B_R$. The text shows that then, from outside, $\bar Z-\bar Z(p)=c(Z-p)^k(1+o(1))$ with $c\ne0$ and $2\le k<\infty$. For $k\ge3$ the outer side alone is not mapped injectively. For $k=2$ the image of the outer half-neighbourhood $\{\lvert Z-p\rvert<\epsilon,\ \lvert Z\rvert>R\}$ is, near $\bar Z(p)$, a full neighbourhood minus a set of opening $o(1)$ as $\epsilon\to0$, and one sentence is missing. It is:

*From inside, let $w$ be a smooth isothermal coordinate of $\bar q_{in}$ near $p$ (extend $\bar q_{in}$ smoothly across $\partial B_R$). $\bar Z$ restricted to the inside is a holomorphic function $G$ of $w$, smooth up to the boundary by the regularity quoted in that paragraph. Since $\bar Z^{-1}$ is Hölder continuous (quoted from memory, A.R), $G-G(w(p))$ vanishes at $w(p)$ to a finite order $k'\ge1$. So the image of the inner half-neighbourhood contains, near $\bar Z(p)$, a sector of opening at least $\pi-o(1)$. This sector meets the image of the outer half-neighbourhood, which contradicts the injectivity of $\bar Z$.*

The same holds at the two points of $\Gamma\cap\partial B_R$. In the doubled picture they are ordinary points of the interface $\lvert Z\rvert=R$, and $\bar q$ is smooth up to the interface from both sides. The regularity "smooth up to $\partial B_R$ from both sides" is regularity for transmission problems. Part II quotes it without a source, and it is listed in A.R.

### A4. Proposition 3.1: points with $\nabla f=0$, and the divergence theorem (audit label V17)

*[added in revision 1, after acceptance: written by a review agent]*

**(i) Points with $\nabla f=0$.** Step (b) of the proof of Proposition 3.1 uses the frame $e_1=\nabla f/\lvert\nabla f\rvert$, which does not exist where $\nabla f=0$. This set may have positive measure. Before the frame is introduced, step (b) is invariant. The bulk density, after adding and subtracting $2\,\mathrm{div}(e^\Xi\kappa f\xi)$, is
$$e^\Xi\big[16\pi\mu^\varepsilon V+16\pi J^\varepsilon(\xi)+V\mathcal Q(K')-2P(\nabla\Xi,\xi)+2\kappa fV\,\mathrm{tr}h+2\kappa S^2-2\kappa f\langle\nabla\Xi,\xi\rangle\big]dV .$$
(Use $\mathrm{div}\,\xi=-V\mathrm{tr}h$ and $\langle\nabla f,\xi\rangle=-S^2$. In the frame this is $e^\Xi V\mathcal B\,dV$.) At a point with $\nabla f=0$ we have $\xi=0$, $S=0$, $C_S=1$, $V=N$ and $k=1$. The invariant form of (3.4) gives $\mathrm{tr}K'=\kappa f$, and $\mathrm{tr}h=\mathrm{tr}K'$ because $\mathrm{tr}K^\varepsilon=0$. So the density is
$$e^\Xi N\big[16\pi\mu^\varepsilon+\lvert K'\rvert^2-(\kappa f)^2+2(\kappa f)^2\big]\ \ge\ e^U\big[16\pi\mu^\varepsilon+\lvert K'\rvert^2\big].$$
Since $\eta f=0$ and $df=0$ at the point, $\nabla^2f(X,\eta)=X(\eta f)-df(\nabla_X\eta)=0$ for every $X$. So $h(X,\eta)=0$, and $K'(X,\eta)=-K^\varepsilon(X,\eta)=-K(X,\eta)$ for $X\perp\eta$ [A §3.1]. In an orthonormal frame $e_1,e_2\perp\eta$, $e_3=\eta/b$, this gives $\lvert K'\rvert^2\ge2(K_{13}^2+K_{23}^2)=2\lvert\omega\rvert^2/b^4$ by (1.5). Also $16\pi\mu=16\pi\mu_{em}+2(\lvert E\rvert^2+\lvert B\rvert^2)\ge2(\lvert d\chi\rvert^2+\lvert d\psi\rvert^2)/b^2$ by (1.5) and $\mu_{em}\ge\lvert J_{em}\rvert\ge0$ [A §0], and $\mu^\varepsilon$ differs from $\mu$ by at most $C\varepsilon_1\mathbf 1_{\mathrm{supp}\chi_\Sigma}$. Here $C_S=1$, so $\bar q=q$ at the point, and $e^U\,dV=YC_S\,dV$. By (2.7) the density is therefore at least $\big[2\lvert\omega\rvert^2/b^4+2(\lvert d\chi\rvert^2+\lvert d\psi\rvert^2)/b^2\big]dx$ minus the density of $\mathrm{err}_{\varepsilon_1}$. This is what step (b) needs, with the loss term $-2\ell(0)\lvert\nabla\Xi\rvert^2=0$; the $F$-term of (2.8) is not needed there and is dropped. So the pointwise inequality of step (b) holds also where $\nabla f=0$. The axis is a null set.

**(ii) The divergence theorem.** Step (b) integrates $2\,\mathrm{div}X$, $X=e^\Xi(P(\xi)+\kappa f\xi)=\frac YN(P(\xi)+\kappa f\xi)$, over $B_R$. Steps (c) and (d) evaluate the resulting fluxes through $\Sigma$ and $\partial B_R$. The proof does not say why this is allowed near the axis and the poles of $\Sigma$, where $Y=\bar\rho/b$ is a quotient of two functions that vanish. Here $f$ is smooth on $\overline{B_R}$ and $N$ is smooth and positive (2.3). So $P(\xi)+\kappa f\xi$ is smooth on $\overline{B_R}$, and it is enough to know the following about $Y$:

- (Y1) $Y$ is bounded on $B_R$, and $C^1$ on $\overline{B_R}$ minus the axis, up to $\Sigma$ and up to $\partial B_R$ from inside;
- (Y2) $\lvert\nabla Y\rvert\in L^1(B_R)$.

(Y2) follows from (2.9): $Y\nabla U=\nabla Y$, $\lvert dU\rvert_q\le C_S\lvert dU\rvert_{\bar q}$, and by (2.7) and Cauchy–Schwarz,
$$\int_{B_R}\lvert\nabla Y\rvert\,dV\le\int_{B_R}YC_S\lvert dU\rvert_{\bar q}\,dV\le\mathcal E^{1/2}\Big(\int_{B_R}YC_S\,dV\Big)^{1/2}<\infty .$$
(Y1) is elliptic regularity in the doubled picture, where $\bar q$ is smooth on each side of $\lvert Z\rvert=R$, up to $\lvert Z\rvert=r_0$, and across the axis ($f,N,U_g,\alpha_g$ are smooth functions of $(\rho^2,z)$). At points of the axis away from $\Sigma\cup\partial B_R$, the odd function $\bar\rho$ is smooth, so $\bar\rho=\rho h$ with $h$ smooth. Near $\Sigma$, including the poles, $\bar z$ solves the same equation with the Dirichlet condition $\bar z=0$ on $\lvert Z\rvert=r_0$. So $\bar z$ is smooth up to $\Sigma$, and then so is $\bar\rho$, since $d\bar\rho$ is the $\bar q$-conjugate of $-d\bar z$. Near $\partial B_R$, including the two points of $\Gamma\cap\partial B_R$, $\bar\rho$ is smooth up to $\partial B_R$ from each side (transmission regularity, as in the paragraph "$\partial B_R$" of the proof of Lemma 2.3). In each case $\bar\rho$ is Lipschitz near the axis point from inside $B_R$ and vanishes on the axis. Integrating along the arcs $r=const$ (on which the arc length to the axis is at most $\frac\pi2\rho$) gives $\bar\rho\le C\rho$ there, and $Y=(\bar\rho/\rho)e^{U_g}$ is bounded. Off the axis, $b$ is smooth and positive. (The regularity statements are quoted from memory, A.R. The proof of Lemma 2.3, paragraphs "Axis" and "$\partial B_R$", uses the same facts.)

With (Y1) and (Y2), let $T_\epsilon=\{x\in B_R:\rho(x)<\epsilon\}$. On $B_R\setminus T_\epsilon$, $X$ is $C^1$ up to the boundary, and the divergence theorem gives $\int_{B_R\setminus T_\epsilon}\mathrm{div}X\,dV$ as the sum of the fluxes through $\Sigma\setminus T_\epsilon$, $\partial B_R\setminus T_\epsilon$ and the tube wall $\{\rho=\epsilon\}\cap B_R$. As $\epsilon\to0$: $\mathrm{div}X=\langle\nabla(Y/N),P(\xi)+\kappa f\xi\rangle+\frac YN\mathrm{div}(P(\xi)+\kappa f\xi)\in L^1(B_R)$ by (Y1), (Y2); the integrands on $\Sigma$ and $\partial B_R$ are bounded; and the tube wall has area $O(\epsilon)$ while $X$ is bounded. So $\int_{B_R}\mathrm{div}X\,dV$ is the sum of the fluxes through $\Sigma$ and $\partial B_R$, which is what (c) and (d) use. (Positivity of $Y$ on the axis is not needed here.)

### A5. $C^{1,\alpha}$ bounds for $\hat\rho$ up to $\Sigma$, for inputs of the fixed-point map (audit label S2)

*[added in revision 1, after acceptance: written by a review agent]*

**The point.** [A §5.1] needs, for every input $(\sigma,f,Y,e)\in[0,1]\times\mathcal X$, that $\hat Y=\hat\rho/b\in C^{1,\alpha}(D_a)$ up to $\Sigma$, with bounds. It refers to "elliptic regularity (interior and at the Neumann boundary $\Sigma$, away from the axis)". For an input, $f$ is not constant on $\Sigma$. Then the conormal direction on $\Sigma$ is oblique, and the even reflection used in [A §5.5] gives coefficients that jump across $\Sigma$. So the reflection argument of [A §5.5] does not apply as it stands. The following argument uses only tangential difference quotients and Meyers' interior estimate [Me, Theorem 2], applied after an even reflection.

**Setting.** Fix $K_0$, and consider inputs with $\lVert f\rVert_{C^2(\overline{B_R})}+\lVert Y\rVert_{C^1(D_a)}+\lvert e\rvert\le K_0$. $C(K_0)$ denotes constants that depend on $K_0$ and on the parameters, not on $\sigma$. $N=N_\sigma[\mathfrak c(Y),e]$ on $D_a$ and $N=\delta$ elsewhere. Since $\mathfrak c(Y)\le2Y_{max}$, (N1) and (N2) hold, and $N=\delta$ where $b\le e^{-2j_a}$ or $r\ge R/4$. Hence $N\in C^1(M)$ with $\lVert N\rVert_{C^1}\le C(K_0)$. Use the chart $(s,\theta)=(\log r,\theta)$ on $\mathcal O$. In it $q=e^{2\mu}(ds^2+d\theta^2)$ with $\mu$ smooth, $\Sigma=\{s=s_0\}$, $s_0=\log r_0$, and the inversion $\iota$ is $(s,\theta)\mapsto(2s_0-s,\theta)$. The equation of $\hat\rho$ is $\partial_i(A^{ij}\partial_j\hat\rho)=0$ with
$$A=\sqrt{\det\bar q}\;\bar q^{-1}=C_S\Big(I-\frac{N^2e^{-2\mu}}{C_S^2}\,Df\otimes Df\Big),\qquad \det A=1,\qquad\text{eigenvalues }C_S^{\pm1},$$
where $Df=(f_s,f_\theta)$. In particular $A^{s\theta}=-N^2e^{-2\mu}f_sf_\theta/C_S$, which vanishes on $\Sigma$ only if $f$ is constant on $\Sigma$. Let $\mathcal U=\{b>\frac14e^{-2j_a},\ r<\frac34R\}$, and let $\Sigma_{\mathcal U}=\Sigma\cap\partial\mathcal U$. On $\overline{\mathcal U}$, $A\in C^1$ with $\lVert A\rVert_{C^1(\overline{\mathcal U})}\le C(K_0)$, and $\Lambda_0^{-1}\lvert v\rvert^2\le Av\cdot v\le\Lambda_0\lvert v\rvert^2$ with $\Lambda_0=\sup C_S\le C(K_0)$. $D_a$ is a compact subset of $\mathcal U\cup\Sigma_{\mathcal U}$ (it is at positive distance from $\partial\mathcal U\setminus\Sigma$).

**Step 0: the weak form up to $\Sigma$.** For every $\varphi\in W^{1,2}$ with compact support in $\mathcal U\cup\Sigma_{\mathcal U}$, *not necessarily vanishing on $\Sigma$*,
$$\int_{\mathcal U}A\nabla\hat\rho\cdot\nabla\varphi\;ds\,d\theta=0 . \tag{W}$$
This is the weak meaning of "conormal derivative zero on $\Sigma$" in Lemma 2.2(i). It follows from (F1): the $\iota$-even extension of $\hat\rho$ is the real part of $c'(\Upsilon+1/\Upsilon)$, a holomorphic function of the map $\Upsilon$, which is conformal for the extended structure. So it is a weak solution, across $\Sigma$, of the equation of that structure (quoted from memory, A.R). In the chart this equation is $\partial_i(\tilde A^{ij}\partial_ju)=0$ with $\tilde A=A$ for $s>s_0$ and $\tilde A=P(A\circ\iota)P$, $P=\mathrm{diag}(-1,1)$, for $s<s_0$. (This is how $\sqrt{\det}\,\bar q^{-1}$ transforms under $\iota$.) Testing it with the even extension $\varphi\circ\iota$ of $\varphi$ gives twice (W), since $P^2=I$. (W) with $\varphi=\eta^2\hat\rho$, for a cut-off $\eta$ with compact support in $\mathcal U\cup\Sigma_{\mathcal U}$ and $\eta=1$ near $D_a$, gives $\int\eta^2\lvert\nabla\hat\rho\rvert^2\le4\Lambda_0^4\int\hat\rho^2\lvert\nabla\eta\rvert^2$. With $0\le\hat\rho\le\pi R$ (A1), $\lVert\hat\rho\rVert_{W^{1,2}}\le C(K_0)$ on a neighbourhood of $D_a$.

**Step 1: $W^{2,2}$ up to $\Sigma$.** Let $Q=(s_0,s_0+\ell)\times(\theta_1-\ell,\theta_1+\ell)$, with $\overline Q\subset\mathcal U\cup\Sigma_{\mathcal U}$, so that its side $\{s_0\}\times(\theta_1-\ell,\theta_1+\ell)$ lies on $\Sigma$. Let $\eta$ be a cut-off that vanishes near the other three sides, but not near $s=s_0$. Let $D^hu(s,\theta)=(u(s,\theta+h)-u(s,\theta))/h$. Tangential translations preserve $Q$ near $\Sigma$, so $\varphi=-D^{-h}(\eta^2D^h\hat\rho)$ is admissible in (W) for small $\lvert h\rvert$. With $D^h(A\nabla\hat\rho)=A(\cdot+he_\theta)\nabla D^h\hat\rho+(D^hA)\nabla\hat\rho$, the usual computation gives
$$\int\eta^2\lvert\nabla D^h\hat\rho\rvert^2\le C(\Lambda_0,\lVert\partial_\theta A\rVert_\infty,\lVert\nabla\eta\rVert_\infty)\int_Q\lvert\nabla\hat\rho\rvert^2,$$
uniformly in $h$. So $v:=\partial_\theta\hat\rho\in W^{1,2}(Q')$, $Q'=(s_0,s_0+\ell/2)\times(\theta_1-\ell/2,\theta_1+\ell/2)$. Testing (W) with $\varphi\in C^\infty_c(Q)$ gives, in the sense of distributions, $\partial_s(A^{ss}\hat\rho_s+A^{s\theta}\hat\rho_\theta)=-\partial_\theta(A^{\theta s}\hat\rho_s+A^{\theta\theta}\hat\rho_\theta)\in L^2(Q')$. So $A^{ss}\hat\rho_s+A^{s\theta}\hat\rho_\theta\in W^{1,2}(Q')$. Since $A^{ss}\ge\Lambda_0^{-1}$ and $A\in C^1$, $\hat\rho_s\in W^{1,2}(Q')$. Hence $\hat\rho\in W^{2,2}(Q')$, with a bound by $\lVert\nabla\hat\rho\rVert_{L^2(Q)}$.

**Step 2: Meyers for $v$, after an even reflection.** Let $\varphi\in C^2$ have compact support in $Q'\cup(\{s_0\}\times(\theta_1-\ell/2,\theta_1+\ell/2))$. Then $\partial_\theta\varphi$ is admissible in (W), and an integration by parts in $\theta$ (no boundary terms) gives
$$\int_{Q'}\big(A\nabla v+F\big)\cdot\nabla\varphi=0,\qquad F=(\partial_\theta A)\nabla\hat\rho .$$
By density this holds for all $\varphi\in W^{1,2}$ with such support, since $A\nabla v+F\in L^2$. By Step 1 and the Sobolev embedding in two dimensions, $\nabla\hat\rho\in L^p(Q')$ for all $p<\infty$, hence $F\in L^p(Q')$. Let $\tilde Q'$ be the square $Q'\cup\iota(Q')$ together with its side on $\Sigma$. Put $\tilde v=v\circ\iota$, $\tilde A=P(A\circ\iota)P$ and $\tilde F=P(F\circ\iota)$ on $s<s_0$. For $\psi\in C^1_c(\tilde Q')$, the change of variables $\iota$ turns the integral over $s<s_0$ into an integral over $Q'$ with $\psi\circ\iota$ in place of $\psi$. Hence
$$\int_{\tilde Q'}(\tilde A\nabla\tilde v+\tilde F)\cdot\nabla\psi=\int_{Q'}(A\nabla v+F)\cdot\nabla(\psi+\psi\circ\iota)=0,$$
because $\psi+\psi\circ\iota$ is admissible above. So $\tilde v\in W^{1,2}(\tilde Q')$ is a weak solution of $\mathrm{div}(\tilde A\nabla\tilde v)=-\mathrm{div}\tilde F$ on the full square. Here $\tilde A$ is measurable and uniformly elliptic with the constant $\Lambda_0$; it jumps across $\Sigma$, which does not matter. [Me, Theorem 2] concerns $Lu=\mathrm{div}f+h$ with measurable, uniformly elliptic coefficients, in the interior. It gives a $Q_0=Q_0(\Lambda_0)>2$ such that $\nabla\tilde v\in L^p_{loc}$ for $2<p<Q_0$. It also gives a local estimate: the $L^p$ norm of $\nabla\tilde v$ on a ball is bounded by the norms of $\nabla\tilde v$ in $L^2$ and of $\tilde F$ in $L^p$ on a larger concentric ball. The constant depends only on the ellipticity, the exponents and the dimension. (The displayed estimate is not legible in the text extraction that was read; its form is read from the proof that follows it.) Fix $p=p(\Lambda_0)\in(2,Q_0)$. Then $\nabla v\in L^p(Q'')$ on a smaller rectangle $Q''$ at $\Sigma$, with a bound $C(K_0)$.

**Step 3: $W^{2,p}$, hence $C^{1,\alpha}$.** By Step 1 the equation holds almost everywhere: $A^{ss}\hat\rho_{ss}+2A^{s\theta}\hat\rho_{s\theta}+A^{\theta\theta}\hat\rho_{\theta\theta}+(\partial_iA^{ij})\hat\rho_j=0$. Here $\hat\rho_{s\theta}=v_s$ and $\hat\rho_{\theta\theta}=v_\theta$ are in $L^p(Q'')$ by Step 2. So
$$\hat\rho_{ss}=-\frac{2A^{s\theta}v_s+A^{\theta\theta}v_\theta+(\partial_iA^{ij})\hat\rho_j}{A^{ss}}\in L^p(Q''),$$
and $\hat\rho\in W^{2,p}(Q'')\subset C^{1,\alpha}(\overline{Q''})$, $\alpha=1-2/p$. Away from $\Sigma$ the same three steps work in squares inside $\mathcal U$, with difference quotients in both directions and without reflection. Finitely many such rectangles and squares cover $D_a$. So
$$\lVert\hat\rho\rVert_{C^{1,\alpha}(D_a)}\le C(K_0),\qquad \alpha=\alpha(K_0)>0 . \tag{A5.1}$$

**Consequences.** $b$ is smooth and $b\ge\frac12e^{-2j_a}$ on $D_a$, so $\lVert\hat Y\rVert_{C^{1,\alpha}(D_a)}\le C(K_0)$. $\hat N=N_\sigma[\mathfrak c(\hat Y),\hat e]$ is a smooth function of $(x,\hat Y,\hat e)$ on $D_a$. It equals $\delta$ outside $\{b\ge e^{-2j_a},r\le R/4\}$ by (N2), so $\hat N\in C^{1,\alpha}(M)$ and $\nabla\log\hat N\in C^{0,\alpha}(\overline{B_R})$, with bounds $C(K_0)$. So the coefficients of (5.2) are bounded in $C^{0,\alpha}(\overline{B_R})$, as [A §5.1] states. This is what [A §5.1] asserts as "bounds … of $\hat Y$ in $C^{1,\alpha}(D_a)$". Continuity is A6. The audit also noted a second route: apply the boundary $C^{1,\alpha}$ estimate for the *Dirichlet* problem to the conjugate function $\hat z$, which vanishes on $\Sigma$. It rests on a boundary estimate that nobody re-checked, and it is not used here.

### A6. Continuity and compactness of $\mathcal T$ (audit label S4)

*[added in revision 1, after acceptance: written by a review agent]*

In [A §5.1], read "gives bounds and continuity of $\hat Y$ in $C^{1,\alpha}(D_a)$" as "gives bounds of $\hat Y$ in $C^{1,\alpha}(D_a)$ (A5) and continuity of $\hat Y$ in $C^1(D_a)$". This is what the argument gives, and it is all that the Leray–Schauder argument needs. The continuity is proved as follows. Let $(\sigma_n,f_n,Y_n,e_n)\to(\sigma,f,Y,e)$ in $[0,1]\times\mathcal X$, and let $K_0$ bound the sequence. Quantities with index $n$ belong to the $n$-th input.

*Step 1: $N_n\to N$ in $C^1(M)$.* By (4.3), $N_\sigma[y,e](x)=\Phi(x,y,e,\sigma)$, where $\Phi$, $\partial_x\Phi$ and $\partial_y\Phi$ are continuous in all variables. $\sigma$ and $e$ enter only through the number $\lambda_E+\lambda_1\min(1,2-2\sigma)$ added to $\lambda$; only continuity in $\sigma$ is needed. Since $\mathfrak c(Y_n)\to\mathfrak c(Y)$ in $C^1(D_a)$, $N_n=\Phi(\cdot,\mathfrak c(Y_n),e_n,\sigma_n)\to N$ in $C^1(D_a)$. All $N_n$ equal $\delta$ near $\partial D_a\setminus\Sigma$.

*Step 2: convergence in the energy norm.* With the notation of the bracket in [A §5.1], $\hat\rho_n-\hat\rho=u'_n-u'$. Subtracting the two weak equations and testing with $u'_n-u'$ gives
$$\lVert\nabla(u'_n-u')\rVert_{L^2}\le\Lambda_n\,\sup\lvert\mathbf a_n-\mathbf a\rvert\;\lVert\nabla\hat\rho\rVert_{L^2(B_R)}\to0,$$
because $\mathbf a_n-\mathbf a$ is supported in $B_R$ and tends to $0$ uniformly ($f_n\to f$ in $C^1$, $N_n\to N$ in $C^0$). Here $\Lambda_n\le C(K_0)$ is the ellipticity constant. In the chart $(s,\theta)$, functions that vanish at $\theta=0,\pi$ satisfy $\int_0^\pi u^2d\theta\le\int_0^\pi u_\theta^2d\theta$ on each circle. The Dirichlet integral is conformally invariant. So $\hat\rho_n\to\hat\rho$ in $W^{1,2}$ on bounded parts of the chart, in particular on $D_a$.

*Step 3: $\hat Y_n\to\hat Y$ in $C^1(D_a)$.* By (A5.1), $\lVert\hat\rho_n\rVert_{C^{1,\alpha}(D_a)}\le C(K_0)$ with one $\alpha=\alpha(K_0)$. By Arzelà–Ascoli, every subsequence has a further subsequence that converges in $C^1(D_a)$. Its limit is $\hat\rho$ by Step 2. So $\hat\rho_n\to\hat\rho$ and $\hat Y_n\to\hat Y$ in $C^1(D_a)$.

*Step 4: $\hat e_n$, $\hat N_n$, $\hat f_n$.* $\hat e=\int_{D_a}\zeta_a\Psi(\hat Y)\lvert\nabla\hat Y\rvert^2_{\bar q}C_S\,dV$ with $\Psi(y)=\chi_1(y/\delta)/y$, which is smooth and bounded with bounded derivative. The integrands converge uniformly, so $\hat e_n\to\hat e$. As in Step 1, $\hat N_n\to\hat N$ in $C^1(M)$, and by A5 the $\hat N_n$ are bounded in $C^{1,\alpha}$. So the coefficients of (5.2) for the $n$-th input converge uniformly to those for the limit, and they are bounded in $C^{0,\alpha}(\overline{B_R})$. The boundary values satisfy $T_{\sigma_n}\to T_\sigma$. By the Schauder estimate for the Dirichlet problem (quoted from memory, A.R), the $\hat f_n$ are bounded in $C^{2,\alpha}(\overline{B_R})$. A subsequence converges in $C^2(\overline{B_R})$, and its limit solves (5.2) for the limit input. That solution is unique (the zero-order coefficient is $<0$), so $\hat f_n\to\hat f$ in $C^2(\overline{B_R})$.

Hence $\mathcal T$ is continuous. Compactness is as in [A §5.1]: bounded sets of $[0,1]\times\mathcal X$ are mapped into bounded sets of $C^{2,\alpha}(\overline{B_R})\times C^{1,\alpha}(D_a)\times\mathbb R$ (A5 and Schauder), which are precompact in $\mathcal X$ by Arzelà–Ascoli.

### A7. The three-dimensional region of [A §5.5] (audit label S17)

*[added in revision 1, after acceptance: written by a review agent]*

The first paragraph of [A §5.5] says: "Near the axis ($b<e^{-2j_a}$) and for $r>R/4$ we have $N=\delta$ … The standard theory (Hölder estimate for the gradient, then Schauder estimates) gives bounds in $C^{2,\alpha}$." This region meets $\Sigma$ (two caps around the poles) and $\partial B_R$. There one needs the Hölder estimate for the gradient up to a part of the boundary, on a subdomain whose remaining boundary carries the unknown $f$ itself. That is the *local* boundary version of the estimate, and it is not cited. It can be cited (Ladyzhenskaya–Uraltseva; quoted from memory, A.R). Below it is derived from two estimates that are stated locally. The interior one is the estimate the paragraph already invokes.

**Setting.** Let $\mathcal U_3=\big(\{b<e^{-2j_a}\}\cup\{r>R/4\}\big)\cap B_R$, $E_3'=\big(\{b\le\frac78e^{-2j_a}\}\cup\{r\ge\frac38R\}\big)\cap B_R$ and $E_3=\big(\{b\le\frac34e^{-2j_a}\}\cup\{r\ge\frac12R\}\big)\cap B_R$. On $\mathcal U_3$, $N=\delta$ for every fixed point and every $\sigma$ (N2). With $N=\delta$ (so $n=0$), (3.5) becomes
$$\Big(g^{ij}-\frac{\delta^2f^if^j}{c+\delta^2\lvert\nabla f\rvert^2}\Big)\nabla_i\nabla_jf=\frac{C_S}\delta\Big(\kappa f-\frac{\delta^2K^\varepsilon(\nabla f,\nabla f)}{c+\delta^2\lvert\nabla f\rvert^2}\Big).$$
In local coordinates this reads $a^{ij}(x,\nabla f)\partial_{ij}f+b(x,f,\nabla f)=0$, with $a^{ij}$ and $b$ smooth in all arguments. For fixed points, $0\le f\le T$ [A §5.2], $\lvert\nabla f\rvert\le K:=C_*$ (Proposition 5.1), and $f$ is smooth. On $\{\lvert p\rvert\le K\}$ the equation is uniformly elliptic, and the bounds of $a^{ij},b$ and their first derivatives on $\{\lvert z\rvert\le T,\lvert p\rvert\le K\}$ (the *structure constants*) depend only on $C_*$. $\sigma$ enters only through the constant boundary value $T_\sigma\in[0,T]$ on $\Sigma$. The claim is
$$\lVert f\rVert_{C^{2,\gamma}(E_3)}\le C_*,\qquad \gamma=\gamma(C_*)>0,\quad\text{uniformly in }\sigma .$$

**Flattening.** $\Sigma\cap E_3'$ consists of two caps of the smooth surface $\Sigma\subset M$, and $\partial B_R$ is a smooth sphere in $M$, also where it meets the axis. Nothing is singular at the axis, since $f$ is a function on the three-manifold. Cover $(\Sigma\cup\partial B_R)\cap E_3'$ by finitely many charts that map a neighbourhood in $\overline{\mathcal U_3}$ onto $B^+_{R_0}=\{\lvert x\rvert<R_0,\ x_3\ge0\}$ and the boundary onto $T'=B_{R_0}\cap\{x_3=0\}$. Their number, $R_0$ and their $C^3$ norms depend only on $j_a$ and $R$. Put $u=f-T_\sigma$ near $\Sigma$ and $u=f$ near $\partial B_R$. Then $u=0$ on $T'$, $\lvert u\rvert\le T$, $\lvert Du\rvert\le K'$ with $K'$ depending only on $C_*$, and $u$ solves an equation $a^{ij}(x,Du)D_{ij}u+\tilde b(x,u,Du)=0$ of the same kind, with structure constants depending only on $C_*$.

**(a) Boundary values of the normal derivative.** With $u$ fixed, $u$ solves the linear equation $\bar a^{ij}(x)D_{ij}u=\bar f(x)$ with $\bar a^{ij}(x)=a^{ij}(x,Du(x))$ (measurable, uniformly elliptic) and $\lvert\bar f\rvert\le C$. Krylov's boundary estimate (quoted from memory, A.R) gives $\alpha\in(0,1)$ and $C$, depending only on the ellipticity, $K'$, $\sup\lvert\bar f\rvert$ and $R_0$, such that $\mathrm{osc}_{B^+_r(y',0)}(u/x_3)\le C(r/R_0)^\alpha$ for $\lvert y'\rvert\le R_0/4$ and $r\le R_0/4$. Hence $D_3u(\cdot,0)\in C^{0,\alpha}$ on $T'\cap B_{R_0/4}$, and
$$\lvert u(x)-D_3u(x',0)\,x_3\rvert\le Cx_3^{1+\alpha}. \tag{A7.1}$$
Since $u=0$ on $T'$, the tangential derivatives vanish there, so $Du(x',0)=D_3u(x',0)e_3$.

**(b) Interior estimate at the scale of the distance.** Let $y\in B^+_{R_0/8}$ and $d=y_3\le R_0/8$. The function $u_d(z)=(u(y+dz)-u(y))/d$, $\lvert z\rvert<\frac12$, satisfies $\lvert u_d\rvert\le K'$, $\lvert Du_d\rvert\le K'$ and $a^{ij}(y+dz,Du_d)D_{ij}u_d+d\,\tilde b(y+dz,u(y)+du_d,Du_d)=0$. The structure constants of this equation are no larger than those of the original one for $d\le1$. The interior Hölder estimate for the gradient of solutions of quasilinear equations (quoted from memory, A.R) gives $[\,Du_d\,]_{\alpha;B_{1/4}}\le C$. We may take the same $\alpha$ as in (a), by decreasing one of them. Hence
$$[\,Du\,]_{\alpha;B_{d/4}(y)}\le Cd^{-\alpha}. \tag{A7.2}$$

**(c) Interpolation.** Let $v(x)=u(x)-D_3u(y',0)x_3$ on $B_{d/2}(y)$. By (A7.1) and the Hölder continuity of $D_3u(\cdot,0)$, $\sup_{B_{d/2}(y)}\lvert v\rvert\le Cd^{1+\alpha}$, and $[\,Dv\,]_{\alpha;B_{d/4}(y)}=[\,Du\,]_{\alpha;B_{d/4}(y)}\le Cd^{-\alpha}$. For $z\in B_{d/8}(y)$, a unit vector $\mathsf e$ and $0<\varepsilon\le d/8$, the mean value theorem gives a $t\in(0,\varepsilon)$ with $\varepsilon\,D_{\mathsf e}v(z+t\mathsf e)=v(z+\varepsilon\mathsf e)-v(z)$. So
$$\lvert Dv(z)\rvert\le C\big(\varepsilon^\alpha[\,Dv\,]_{\alpha;B_{d/4}(y)}+\varepsilon^{-1}\sup\lvert v\rvert\big)\le C\big(\varepsilon^\alpha d^{-\alpha}+\varepsilon^{-1}d^{1+\alpha}\big).$$
Take $\varepsilon=d^\beta$ with $\beta=\frac{1+2\alpha}{1+\alpha}>1$. This is admissible if $d\le d_0:=8^{-(1+\alpha)/\alpha}$. Both terms are then $d^{\alpha_1}$, $\alpha_1=\frac{\alpha^2}{1+\alpha}$. So, for $d\le d_0$,
$$\lvert Du(z)-Du(y',0)\rvert\le Cd^{\alpha_1}\qquad(z\in B_{d/8}(y)). \tag{A7.3}$$

**(d) Hölder continuity of $Du$ up to $T'$.** Let $r_1=\frac12\min(d_0,R_0/8)$, $x,y\in B^+_{r_1}$, $y_3\le x_3$, $t=\lvert x-y\rvert$, $d=y_3$. If $t\ge d/8$, then $x_3\le9t$, and by (A7.3) at $x$ and at $y$ and the Hölder continuity of $D_3u(\cdot,0)$, $\lvert Du(x)-Du(y)\rvert\le C(x_3^{\alpha_1}+t^\alpha+y_3^{\alpha_1})\le Ct^{\alpha_1}$. If $t<d/8$, then $\lvert Du(x)-Du(y)\rvert\le C\min(d^{\alpha_1},d^{-\alpha}t^\alpha)$ by (A7.3) and (A7.2). For $t\ge d^\beta$ this is $\le Ct^{\alpha_1/\beta}$. For $t<d^\beta$ it is $\le Ct^{\alpha(1-1/\beta)}$. Both exponents equal $\gamma:=\frac{\alpha^2}{1+2\alpha}$. Since $\gamma<\alpha_1<\alpha$,
$$[\,Du\,]_{\gamma;B^+_{r_1}}\le C,$$
with $C$ depending only on $C_*$ (through $K'$, the structure constants and $R_0$). Choose the charts so that the sets $B^+_{r_1/2}$ cover a neighbourhood of $(\Sigma\cup\partial B_R)\cap E_3'$ in $E_3'$. At the remaining points of $E_3'$, the interior estimate (b), in balls of a fixed radius inside $\mathcal U_3$, gives the same bound. Since also $\lvert Df\rvert\le K$, $[\,Df\,]_{\gamma;E_3'}\le C_*$.

**(e) Schauder.** On $E_3'$, (3.5) is the linear equation $a^{ij}(x)\nabla_i\nabla_jf=F(x)$ with $a^{ij}(x)=a^{ij}(x,\nabla f(x))$ and $F(x)=-b(x,f,\nabla f)$, both bounded in $C^{0,\gamma}$ by $C_*$. $E_3$ is at positive distance from $\partial E_3'\setminus(\Sigma\cup\partial B_R)$. The interior Schauder estimate and the local Schauder estimate at a smooth boundary portion with constant boundary values ($T_\sigma$ on $\Sigma$, $0$ on $\partial B_R$; quoted from memory, A.R) give $\lVert f\rVert_{C^{2,\gamma}(E_3)}\le C_*$. No constant depends on $\sigma$. This is the bound that the first paragraph of [A §5.5] asserts, on $E_3$. The rest of $B_R$, $\{b>\frac34e^{-2j_a},\ r<\frac R2\}$, lies in $D_a$, where the two-dimensional part of [A §5.5] gives the bound. Together they give the bound of the last paragraph of [A §5.5].

### A8. Lemma 6.2 with $0\le\zeta\le1$ (audit label U4)

*[added in revision 1, after acceptance: written by a review agent]*

The proof of Lemma 6.2 in [A §6.3] bounds $\int\zeta^2\frac{YU_1^2}{C_S}dV$ by $\mathcal E$ and $\int\zeta^2\mathsf w^2\frac{Y(e_1\lambda_{ax})^2}{C_S}dV$ by $\mathcal A_{ax}$. Both bounds need $\zeta\le1$. The statement allows every Lipschitz $\zeta\ge0$. The corrected statement is:

**Lemma 6.2 (corrected).** *Let $\zeta$ be a Lipschitz axisymmetric function on $M$ with $0\le\zeta\le1$, and $\zeta_1=e_1(\zeta)$. There is $R_*=R_*(T,\mathcal M,\delta,\varepsilon_2)$ such that for $R_3\ge R_*$:*

*(i) if $\mathrm{supp}\zeta\subset\{r\ge R_*\}$, then $\displaystyle\int\zeta^2\frac{YS^2}WdV\le CT^2\mathcal M^2\Big(\mathcal E+\mathcal A_{ax}+\int\zeta_1^2\frac Y{C_S}dV\Big)$;*

*(ii) $\displaystyle\int_{\mathrm{supp}\chi_\Sigma}YC_S\,dV\le C(R,T,\mathcal M)(1+\mathcal E+\mathcal A_{ax})$, with a constant independent of $\varepsilon_1$.*

The proof in [A §6.3] proves this statement. It uses $\zeta\le1$ in the two bounds above, and in (ii) also in the bounds of the boundary term and of the $K$-term by $\oint_\Sigma Y\,dA$ and $\int_{B_{2r_1}}Y\,dV$. $R_*$ is also taken so large that $\mathrm{supp}\chi_\Sigma\subset B_{R_*}$, so that $K^\varepsilon=K$ on $\mathrm{supp}\zeta$ in the $K$-term of (i), and that $2r_1<R_*$ for the radius $r_1$ of the proof of (ii). Both conditions involve only the data, and "There is $R_*$" allows them. Without $\zeta\le1$ the same proof gives (i) with $(\sup\zeta)^2(\mathcal E+\mathcal A_{ax})$ in place of $\mathcal E+\mathcal A_{ax}$. Whether (i) holds as printed is not decided. By the scaling $\zeta\mapsto t\zeta$, $t\to\infty$, it is equivalent to $\int\zeta^2\frac{YS^2}W\,dV\le CT^2\mathcal M^2\int\zeta_1^2\frac Y{C_S}dV$ for all Lipschitz $\zeta\ge0$ with support in $\{r\ge R_*\}$. The proof does not give this, and Part II does not need it.

**Every application.** In each one the cut-off can be chosen with values in $[0,1]$ (take the factors piecewise linear), and the support condition of (i) holds:

| Where | Cut-off | $0\le\zeta\le1$ | Support condition of (i) |
|---|---|---|---|
| proof of (ii) [A §6.3] | $\zeta(r)=1$ on $B_{r_1}$, $0$ outside $B_{2r_1}$ | choose it so | not needed |
| Corollary, (6.4) [A §6.3] | $\zeta(r)=1$ for $r\ge R_3$, $0$ for $r\le R_3/2$ | choose it monotone | $R_3/2\ge R_*$ (since $R_3\ge2R_*$) |
| (6.9) in [A §6.6] | $\zeta'(\lvert\bar Z\rvert)\zeta''(r)$ | if $\zeta',\zeta''$ take values in $[0,1]$; the estimate of $\int\zeta_1^2\frac Y{C_S}dV$ there already uses $\zeta',\zeta''\le1$ | $R'/2\ge R_*$ (since $R'\ge2R_*$) |
| [A §11.3], "Lemma 6.2, (6.4) and Lemma 6.3 and their proofs do not change" | the same cut-offs | as above | as above |
| (11.13) in [A §11.6] | $\zeta'(\bar\rho)\zeta''(r)$ | if $\zeta',\zeta''$ take values in $[0,1]$; the estimate there uses $\zeta'\le1$ | $R'/2\ge R_1/2\ge R_*$ |

Lemma 6.2(ii) is also used in [A §6.6] (choice of $j_a$ and $\varepsilon_1$); (ii) does not involve $\zeta$. Part (a) of the proof in [A §9.2] reuses Sections 5–7 ("All other steps are the same"), and with them these applications and their cut-offs. So every conclusion of Part II that uses Lemma 6.2 holds with the corrected statement. This appendix checked these applications only; it did not otherwise re-check [A §11].

### A9. A sentence in [A §7.2] (audit label L2)

*[added in revision 1, after acceptance: written by a review agent]*

In [A §7.2], "it is enough to consider finite unions of closed rectangles that are connected" is imprecise. The Poincaré inequality used next needs a connected interior. It fails for two closed squares with one common corner, where the function that is $0$ on one square and $1$ on the other has zero gradient. Read instead: *it is enough to consider the rectangles $\mathcal K_k=[1/k,k]\times[-k,k]$, $k\ge2$*. They exhaust $\Pi$, every compact subset of $\Pi$ lies in one of them, and the Poincaré inequality holds on each. The conclusions of [A §7.2] are unchanged.

### A.R. Results used, and scope

*[added in revision 1, after acceptance: written by a review agent]*

**Opened sources.** [Me, Theorem 2] (A5) was opened during the preparation of this submission. For this appendix it was re-read in a text extraction of the same scan. The theorem concerns equations $Lu=\mathrm{div}f+h$ with measurable, uniformly elliptic coefficients; its proof says so in the words "Now return to the original equation $Lu=\mathrm{div}f+h$". The displayed estimate is not legible in that extraction; A5 uses only the form described there. [Ch, section "ADM mass"] and [CN, Section 3] (A2) were opened by the audit. A2 proves what it uses from them.

**Standard results quoted from memory** (statements not re-checked against a source; no source is cited for them):
- the maximum principle for harmonic functions on unbounded plane domains; the Poisson integral for the exterior of a disc and its kernel; unique continuation of harmonic functions (A1);
- that a $W^{1,2}_{loc}$ homeomorphism that is conformal for a measurable conformal structure is holomorphic where the structure is the standard one, and that the real parts of holomorphic functions of it are weak solutions of the corresponding divergence-form equation (A0, A5); that the inverse of such a map is Hölder continuous (A3); these are part of the theory of the measurable Riemann mapping theorem, which Lemma 2.2(i) already uses;
- regularity up to the interface for transmission problems with a smooth interface and coefficients that are smooth up to it from both sides (A3, A4); boundary regularity for the Dirichlet problem with smooth coefficients, boundary and data; interior elliptic regularity (A4);
- the strong maximum principle for weak solutions, only for the remark on [A §11.1] in A1;
- the characterization of $W^{1,2}$ by difference quotients; the Sobolev embeddings $W^{1,2}\subset L^p$ ($p<\infty$) and $W^{2,p}\subset C^{1,1-2/p}$ ($p>2$) in two dimensions; Arzelà–Ascoli (A5, A6);
- Krylov's boundary estimate for $u/x_n$, for solutions of linear non-divergence equations with measurable, uniformly elliptic coefficients that vanish on a flat boundary portion (A7);
- the interior Hölder estimate for the gradient of solutions of quasilinear equations $a^{ij}(x,Du)D_{ij}u+b(x,u,Du)=0$ (A7; already used in [A §5.5]). Its local version at a boundary portion (Ladyzhenskaya–Uraltseva) would replace (a)–(d) of A7; it is not used;
- Schauder estimates: global for the Dirichlet problem (A6), and interior and local at a smooth boundary portion (A7); uniqueness for (5.2) by the maximum principle (A6);
- the divergence theorem, and the coordinate formula for the scalar curvature behind (A2.2) (A2, A4).

**Scope.** This appendix repairs the eight places listed in the table, and A9 corrects one sentence. It does not re-check anything else in Part II. In particular it does not re-check Sections 8–14 of [A]. The only exception is A8, which checks the applications of Lemma 6.2 in [A §11.3] and [A §11.6]. [A §11] carries Sections 2–6 over to a general orbit surface ([A §§11.1–11.3]). This appendix does not check how the repairs A1–A7 carry over there ([A §11.2] reuses the local computation of the proof of Lemma 2.3, including the paragraphs "Infinity" and "$\partial B_R$"). The remark in A1 names the one point where its argument uses Lemma 2.2(i).

**Checks.** The explicit formulas of A1 (the functions $w_2$, $\Phi$, $\Psi$, their radial derivatives at $r=R$, and the bound for the Poisson kernel), the matrix $A$ of A5 (determinant, eigenvalues, the reflection identity), the identity (A2.2), the reduction in A4(i), and the exponents of A7 were also checked with computer algebra and arbitrary-precision arithmetic, in the script `verify/appendix_a/verify_appendix_a.py`, written with this revision (28 checks; its output is in the same directory; it is not one of the 42 checks of `verify/run.sh`). These checks are not part of the proof.

---

# Part II. Proofs: excerpts of the run's write-up, verbatim

*This part copies, verbatim, every section of the run's write-up `solution.md` on which the Main Theorem depends: the statements of Section 0, Sections 1–9.2 (the run's "Part I": simply connected $M$, connected $\Sigma$, and Theorem 2), Sections 10–14.3 (the run's "Part II": any topology), and the quoted facts of Section 17 that these sections use. Section, theorem, lemma and equation numbers are the run's own; Part I of this document cites them as [A §…]. The run's text is written in the first person ("I"); the author is the AI system. The only editorial changes are these. Omitted ranges are marked "Omitted from this document". References inside the copied text to omitted material (Section 9.3, Sections 14.4–14.11, Section 15, Theorems 3′ and 3″, Remark 6 of Section 0) and to scripts that are not in this package are tagged "[not included]"; that material is not part of this submission. Script names of the form `code/X.py` refer to the run's directory layout; the scripts that are included are in `verify/`, see Part I §7.*

## 0. Result

**Main Theorem (Theorem 3 and Corollary 10.1, Section 10).** Let $(M,g,K,E,B)$ be a smooth initial data set for the Einstein–Maxwell equations, axisymmetric in the sense of Section 1.1 (effective action of $S^1$ that is a rotation about an axis near infinity), such that

* $M$ is connected; it is the union of a compact set and one asymptotically flat end (fall-off (1.1) below), i.e. complete up to its boundary with a single end; and the boundary $\Sigma=\partial M\neq\emptyset$ is compact;
* the data are maximal, $\mathrm{tr}_gK=0$, and electrovacuum. (It is enough that $\mathrm{div}E=\mathrm{div}B=0$, $J_{em}(\eta)=0$ and $\mu_{em}\ge|J_{em}|$, where $\mu_{em},J_{em}$ are the non-electromagnetic energy and momentum densities.)
* $\Sigma$ is weakly outer trapped: $\theta_+=H_\Sigma+\mathrm{tr}_\Sigma K\le 0$ on every component, where $H_\Sigma$ is the mean curvature with respect to the normal $\nu$ that points into $M$ (towards the end).

Then
$$ m\;\ge\;\Big(\frac{Q^2+\sqrt{Q^4+4J^2}}{2}\Big)^{1/2},\qquad\text{in particular}\qquad m^2\;\ge\;\frac{Q^2+\sqrt{Q^4+4J^2}}{2}. \tag{0.1}$$

Nothing else is assumed. $\Sigma$ need not be minimal, outermost, stable or outer area minimizing, $H_\Sigma$ may be positive, $\Sigma$ may have several components (several black holes), and $M$ may have any topology: it may contain handles (wormholes), and it need not be orientable.

So the answer to the question of PC-012661 is **yes: the weak trapping condition alone is enough.** (The problem assumes that $\Sigma$ is connected; this is not needed.)

**Structure of the proof.** Part I (Sections 1–9) proves the most important case, with a simpler argument:

**Theorem 1.** (0.1) holds if, in addition, $M$ is simply connected and $\Sigma$ is connected. *(Sections 1–8.)*

**Theorem 2.** The same is true if $M$ is oriented, $\Sigma$ is connected and every closed, embedded, orientable surface in $M\setminus\Sigma$ separates $M$. *(Section 9.2; exceptional orbits, toroidal $\Sigma$.)*

*[Omitted from this document: a paragraph on the literature and on the structure of the proof, and a paragraph on what was known for $J=0$ (see Part I §§2 and 5).]*


Remarks.

1. *The other sign.* If $H_\Sigma-\mathrm{tr}_\Sigma K\le0$ instead, apply the theorem to $(g,-K,E,-B)$. All hypotheses, $m$, $Q^2$ and $J^2$ are unchanged.
2. *Several ends.* The Main Theorem also applies to complete data with one designated asymptotically flat end and finitely many further asymptotically flat ends, with $m,J,Q$ of the designated end, also if $\Sigma=\emptyset$ (Corollary 10.1: cut the other ends off at large coordinate spheres, which satisfy $\theta_+<0$ with respect to the normal pointing to the designated end). For simply connected $M$ and $E=B=0$ this is the theorem of Han–Khuri–Weinstein–Xiong [HKWX] (they also admit cylindrical ends and need only a weaker energy condition). With charge it seems to be new: Khuri and Weinstein [KW] proved that $m$ is at least the minimal energy $\mathcal F$ of maps with the given axis values, and call it "an important open question" whether $\mathcal F$ agrees with the right-hand side of (0.1). In general $\mathcal F$ is larger (for instance, if $J=Q=0$, but the axis values between the punctures are different from those at the two ends of the axis, then $\mathcal F>0$); but what is needed is only that $\mathcal F$ is at least the right-hand side of (0.1), with the total $J$ and $Q$. This is Proposition 13.8. Further ends may also be asymptotically cylindrical, with $\theta_+\le0$ on $\Sigma$ as before (Theorem 3″ in Section 14.8 [not included]). (See also Remark 6 [not included].)
3. *Equality is attained, so "$\ge$" is optimal.* For minimal boundary [BKS] prove the strict inequality, and Alaee and Yau [AY] for $H_\Sigma\le0$, both under conditions on the topology or on the outermost minimal surface (see Theorem 3′ [not included]). For weakly outer trapped boundary the strict inequality is false. Take the maximal slice of *extreme* Reissner–Nordström
$$g=\frac{dr^2}{(1-\frac Qr)^2+\frac{P^2}{r^4}}+r^2d\Omega^2,\qquad K=\frac P{r^3}(3\nu\otimes\nu-g),\qquad E=\frac Q{r^2}\nu,\quad B=0,\qquad r\ge Q>0,\ P>0. \tag{0.2}$$
These are smooth maximal electrovacuum data with one asymptotically flat end, $m=Q$, $J=0$. On $\Sigma=\{r=Q\}$ (where the slice crosses the horizon) $H_\Sigma=2P/Q^3>0$ and $\theta_+=0$. So all hypotheses hold and $m^2=Q^2=\frac12(Q^2+\sqrt{Q^4+4J^2})$. (Checked symbolically: `code/check_equality_case.py`.) Equality also occurs for rotating data (Section 9.3 [not included]: proof for small $|J|/Q^2$, numerical examples up to extreme Kerr, $Q=0$). In any case the constant in (0.1) cannot be improved for any $J,Q$: the slices $t=const$ of sub-extremal Kerr–Newman space-times, outside the bifurcation sphere, satisfy the hypotheses with $H_\Sigma=\mathrm{tr}_\Sigma K=0$, and $m$ tends to the right-hand side of (0.1) in the extremal limit.

*[Omitted from this document: Remarks 4–7 (equality, energy and mass, non-maximal data, boundaries with $H_\Sigma\le0$, pointwise conditions); they concern the complements of Sections 14.4–14.11 and the supplement, which are not part of this submission.]*

**Idea of the proof, Part I.** The known proof for a minimal boundary fails when $H_\Sigma>0$, because the boundary term in the mass formula has the wrong sign and $K(\nu,\nu)$ has to compensate it. I use a Jang-type deformation $\bar g=g+N^2df^2$, i.e. $(M,g)$ is regarded as the graph $t=f$ in the static space-time $-N^2dt^2+\bar g$. The function $f$ is very large (height $T$) at $\Sigma$. For the ordinary Jang equation ($N=1$) this loses a constant factor in the mass bound. To get the sharp constant, $N$ has to be (nearly) equal to $\bar\rho/|\eta|$, where $\bar\rho$ is the harmonic Weyl radius of the *deformed* metric. This gives a coupled system for $(f,\bar\rho)$, of the type that Cha and Khuri proposed in [CK1], [CK2], where the results are conditional on the solvability of the system. The new points are:

* a *clamped coupling* $N=N(\bar\rho/|\eta|,x)$, which equals $\bar\rho/|\eta|$ only in the range $2\delta\le\bar\rho/|\eta|\le \mathcal M$ and away from the axis and infinity. With it the system can be solved (Section 5), and the error caused by the clamping sits on sets that disappear in the limit;
* a gauge ($k=c/(c+S^2)$, $c\downarrow1$, plus a small capillarity term $\kappa f$) in which the mass formula has a favourable sign for *every* positive $N$ (Section 3), and in which the gradient of $f$ can be bounded by a maximum principle for the coupled system (Section 5);
* the boundary $\Sigma$ becomes a horizontal slit of radius $\varrho$ in the $(\bar\rho,\bar z)$ half-plane, all bad boundary terms are $\le C\varrho$, and $\varrho\to0$ as $T\to\infty$ by a capacity estimate (Section 6).

In the limit one obtains a finite-energy map on $\mathbb R^3\setminus\{0\}$ with the axis values of the extreme Kerr–Newman map and energy at most $m$ (Section 7), and the extreme Kerr–Newman map minimizes the energy in this class (Section 8).

**Idea of the proof, Part II.** For general $M$ the harmonic function $\bar\rho$ has critical points, and there are no global coordinates $(\bar\rho,\bar z)$. The new points are:

* The critical points and exceptional orbits give positive terms in the mass formula. The boundary term at $\Sigma$ is estimated without any information on the shape of the image of $\Sigma$: the region $\{f>T-1\}$ has small area in the flat metric $|\nabla\bar\rho|^2\bar q$, the level curves of $f$ in it have bounded length, and Stokes' theorem does the rest (Section 11).
* On the universal cover of the orbit surface, doubled across $\Sigma$, the energy of $U-\log(\bar\rho/\rho)$ is at most that of $U$ plus exactly the terms from the critical points, because $\bar\rho$ is the sum of the Poisson kernels of all lifts of the ends (Section 12). So one gets a map of $\mathbb R^3$ with energy at most $m$ (up to the clamping error), whose values on the axis are known outside a bounded number of intervals of bounded length.
* The energy of such a map is at least the right-hand side of (0.1), whatever happens on a bounded part of the axis (Section 13). This contains the energy inequality for several charged, rotating black holes. The proof moves the punctures together; the sign of the force comes from an inequality for the conformal factor $\alpha$ that Han, Khuri, Weinstein and Xiong found.

**Where the hypotheses enter.**

* $\theta_+\le0$: in exactly two places. In step (c) of the proof of Proposition 3.1 it gives the boundary term at $\Sigma$ the right sign, and in Case A of Proposition 5.1 it gives the gradient bound for $f$ at $\Sigma$. (For toroidal components of $\Sigma$ it also serves as a barrier in 9.2(b), 10.2.) Neither the sign of $H_\Sigma$ nor any minimizing or stability property of $\Sigma$ is used.
* $\mathrm{tr}K=0$: in the bound $0\le f\le T$, in the gauge (3.5), for $R\ge0$ in the region $r>R$, and, if $\Sigma$ has toroidal components, in the topology theorem [Ga, Theorem 3.1] (9.2(b), 10.2).
* $\mu_{em}\ge|J_{em}|$: in step (b) of the proof of Proposition 3.1. $\mathrm{div}E=\mathrm{div}B=0$ and $J_{em}(\eta)=0$: for the potentials (1.3) and for the conservation of $Q$ and $J$.
* Orientability of $M$ is assumed in Sections 1–14 (it excludes isotropy groups that contain reflections, so that the orbit space is a surface whose boundary is $\Gamma\cup(\Sigma/S^1)$). The non-orientable case follows by passing to the orientation covering (Corollary 10.1).

### Outline of Part I in formulas

*(A guide to Sections 1–8, for the case asked about: $M$ simply connected, $\Sigma$ connected. Constants, regularity and cut-offs are only indicated here.)*

**Setting (Section 1).** $\mathcal O=M/S^1$ is a half-plane without a half disc; $g=q+b^2(d\phi+A)^2$, $b=|\eta|$. The potentials $v,\chi,\psi$ of $K(\eta)$, $E$, $B$ are constant on the two parts of the axis, and the differences of these constants are $J,Q_e,Q_b$ (1.4). Put $\omega=dv+\chi d\psi-\psi d\chi$ and
$$8\pi I(U,v,\chi,\psi)=\int_{\mathbb R^3}\Big(|\nabla U|^2+\frac{e^{4U}}{\rho^4}|\omega|^2+\frac{e^{2U}}{\rho^2}(|d\chi|^2+|d\psi|^2)\Big)dx .$$

1. *Deformation (Section 2).* For functions $f$, $N>0$ let $\bar g=g+N^2df^2$, $S=N|\nabla f|$. Let $\bar\rho$ be the harmonic function on $\mathcal O$ for $\bar q=q+N^2df^2$ that vanishes on the axis, has zero normal derivative on $\Sigma$ and is asymptotic to $\rho$; $\bar z$ is its conjugate. $(\bar\rho,\bar z)$ maps $\mathcal O$ onto the half-plane without a slit $\{\bar z=0,\bar\rho\le\varrho\}$, which is the image of $\Sigma$. With $U=\log(\bar\rho/b)$ the mass formula in these coordinates is
$$16\pi m\ \ge\ \int_Me^U\bar R\,dV_{\bar g}+2\int|\nabla U|^2dx+\tfrac12\int_M e^Ub^2|F|^2_{\bar q}dV_{\bar g}-2\oint_\Sigma e^U\bar H\,dA+(\text{terms at }\partial B_R).$$
2. *Scalar curvature (Lemma 2.1).* $(M,g)$ is the graph $t=f$ in $-N^2dt^2+\bar g$. With its second fundamental form $h$, $K'=h-K$, $P=K'-(\mathrm{tr}K')g$, $\xi=-N^2\nabla f$ and $V^2=N^2+|\xi|^2$,
$$N\bar R\,dV_{\bar g}=\big[16\pi\mu V+16\pi J(\xi)+V(|K'|^2-(\mathrm{tr}K')^2)+2\,\mathrm{div}(P(\xi))\big]dV .$$
Insert this in 1. and integrate by parts with the factor $e^U/N=e^\Xi$, $\Xi=U-\log N$.
3. *Boundary term: the only place in the inequality where $\theta_+\le0$ is used.* Let $f=T$ on $\Sigma$ and $f\le T$. Then $\xi=\xi_\nu\nu$ with $\xi_\nu\ge0$ on $\Sigma$, and all boundary terms together are
$$-2\oint_\Sigma e^\Xi\big[(V-\xi_\nu)H_\Sigma+\xi_\nu(H_\Sigma+\mathrm{tr}_\Sigma K)\big]dA\ \ge\ -2\oint_\Sigma e^UH_\Sigma^+\,dA\ \ge\ -C\varrho ,$$
because $0<V-\xi_\nu\le N$. (For $H_\Sigma>0$ the first term is the bad one. It is small if $\varrho$ is small.)
4. *Gauge (Proposition 3.1).* Let $e_1=\nabla f/|\nabla f|$, $e_3=\eta/b$, and determine $f$ by $kK'_{11}+K'_{22}+K'_{33}=\kappa f$, $k=\frac c{c+S^2}$ (a quasilinear elliptic equation, similar to Jang's). Then the quadratic form in $K'$ and $\nabla\Xi$ is bounded from below for **every** $N$, and
$$16\pi m\ \ge\int\Big[2|\nabla U|^2-2\ell(S)|\nabla\Xi|^2+\frac{2|\omega|^2}{b^4}+\frac{2(|d\chi|^2+|d\psi|^2)}{b^2}\Big]dx-C\varrho-(\text{small}),\qquad0\le\ell\le\tfrac c4 .$$
Since $b=\bar\rho e^{-U}$, the integral is $16\pi I$ of $(U,v,\chi,\psi)$ in the coordinates $(\bar\rho,\bar z,\phi)$, if $\Xi=0$, i.e. if $N=\bar\rho/b$.
5. *Coupled system (Sections 4, 5).* So $N=\bar\rho/b$ is required, where $\bar\rho$ itself depends on $f$ and $N$. The coupling is switched off where $\bar\rho/b\notin[\delta,\mathcal M]$, near the axis and far out. For fixed parameters the system then has a solution (Leray–Schauder). The gradient bound comes from the maximum principle for $w=\log N+\Theta(\log S)$, $0\le\Theta'<a=\frac1{2\gamma+1}$: at an interior maximum with large $S$, away from the axis, $0\ge k\,e_1e_1w+e_2e_2w\ge\frac{a\kappa}{6\mathcal M}S-C_*>0$, a contradiction. (Near the axis $N$ is constant and the argument is simpler. At $\Sigma$ the bound uses $\theta_+\le0$ again.)
6. *The slit closes (Section 6).* The flux of the equation for $f$ and the isoperimetric inequality give $|\{f>t\}|\le A_0$ and a bound $\Phi_0$ for the flux through $\{f=t\}$, for $t\ge t_*$, with constants that do not depend on $T$. So $u=\min(1,\frac{(f-t_*)^+}{T-t_*})$, which is $1$ on the slit, has (up to a small correction) a Dirichlet integral $\le\frac{\mathcal M\Phi_0}{\delta(T-t_*)}$ in the flat space. The capacity of a disc of radius $\varrho$ is $8\varrho$. Hence $\varrho\to0$ for $T\to\infty$.
7. *Limit (Section 7).* Let the parameters tend to their limits in the order $\delta,\mathcal M;\ \varepsilon_2;\ T;\ R_1,R_3,R;\ j_a;\ \gamma;\ \varepsilon_1,\kappa$ (each may depend on the previous ones, never on later ones). The maps $(U,v,\chi,\psi)$, as functions of $(\bar\rho,\bar z)$, converge to a map $\Psi_\infty$ on $\mathbb R^3\setminus\{0\}$. Estimates on half circles show that the axis values are preserved, and by lower semicontinuity $m\ge I(\Psi_\infty)$.
8. *Extreme Kerr–Newman (Section 8).* Among all maps with these axis values the extreme Kerr–Newman map $\Psi_0$ has the least energy, by convexity along geodesics in the target. So $m\ge I(\Psi_0)=\big(\frac{Q^2+\sqrt{Q^4+4J^2}}2\big)^{1/2}$.


# Part I. $M$ simply connected, $\Sigma$ connected

## 1. Setting and conventions

### 1.1 Data
$G=c=1$. The conventions are those of [BKS]:
$$16\pi\mu_{em}=R+(\mathrm{tr}K)^2-|K|^2-2(|E|^2+|B|^2),\qquad 8\pi J_{em}=\mathrm{div}(K-(\mathrm{tr}K)g)+2E\times B .$$
I also use the total densities $16\pi\mu=R+(\mathrm{tr}K)^2-|K|^2$ and $8\pi J=\mathrm{div}(K-(\mathrm{tr}K)g)$, so that $16\pi\mu=16\pi\mu_{em}+2(|E|^2+|B|^2)$ and $16\pi J(\xi)=16\pi J_{em}(\xi)-4(E\times B)(\xi)$. (The letter $J$ is also the total angular momentum; the meaning is clear from the context.) $\eta$ is the axial Killing field; it generates an effective action of $S^1$ (period $2\pi$) under which all data are invariant and which in the asymptotically flat end is a rotation about an axis. Fall-off in the end, with some $\vartheta>3/2$ and some $\ell\ge5$:
$$g_{ij}=\delta_{ij}+o_\ell(r^{-1/2}),\quad \partial g\in L^2,\quad K,E,B=O_{\ell-1}(r^{-\vartheta}),\quad \mu_{em},J_{em}\in L^1 . \tag{1.1}$$
$m$ is the ADM mass computed from $g$, and $Q_e,Q_b$ are the electric and magnetic charges, i.e. $\frac1{4\pi}$ times the (conserved) fluxes of $E$ and $B$; $Q^2=Q_e^2+Q_b^2$. $J$ is the conserved axial angular momentum including the electromagnetic flux term, as in the statement of the problem; the precise formula is (1.4).

### 1.2 Coordinates
$\Sigma$ is a sphere, since $M$ is simply connected and $\partial M$ is connected. By [CN, Theorem 2.2], $M\cong\mathbb R^3\setminus B_{r_0}(0)$ with global coordinates $(\rho,z,\phi)$, $\eta=\partial_\phi$, $r=\sqrt{\rho^2+z^2}\ge r_0$, $\Sigma=\{r=r_0\}$, in which
$$g=q+b^2(d\phi+A)^2,\qquad q=e^{2\alpha_g-2U_g}(d\rho^2+dz^2),\qquad b=|\eta|=\rho e^{-U_g},\qquad A=A_\rho d\rho+A_zdz, \tag{1.2}$$
$U_g,\alpha_g,A_\rho/\rho,A_z$ are smooth functions on $M$, up to $\Sigma$ and across the axis. $\alpha_g=0$ on the axis, $U_g,\alpha_g=o(r^{-1/2})$ with derivatives $o(r^{-3/2})$, and $A_\rho=\rho\,o(r^{-5/2})$, $A_z=o(r^{-3/2})$ with corresponding derivatives. $q$ is the metric of the orbit space $\mathcal O=M/S^1=\{\rho\ge0,\ r\ge r_0\}$. Put $\beta=\log b$, $F=dA$, $\Gamma=\Gamma_+\cup\Gamma_-$ for the two components $\{\rho=0,\pm z>r_0\}$ of the axis, and $B_R=\{x\in M: r\le R\}$.

### 1.3 Potentials
Because $M$ is simply connected, $\mathrm{div}E=\mathrm{div}B=0$ and $J_{em}(\eta)=0$, there are functions $v,\chi,\psi$ on $M$ with ([BKS, Section 2])
$$d\chi=\iota_\eta\star E,\qquad d\psi=\iota_\eta\star B,\qquad \omega:=\star(K(\eta)\wedge\eta)=dv+\chi d\psi-\psi d\chi . \tag{1.3}$$
Here $\star$ and $\times$ refer to the same orientation, and the direction of $\eta$ is chosen so that $(\partial_\rho,\partial_z,\eta)$ is positively oriented; replacing $\eta$ by $-\eta$ only changes the sign of $J$. The three functions are constant on $\Gamma_+$ and on $\Gamma_-$; the constants are denoted by $v_\pm,\chi_\pm,\psi_\pm$. I normalize the free additive constants by $v_++v_-=\chi_++\chi_-=\psi_++\psi_-=0$. Then
$$J=\tfrac14(v_--v_+),\qquad Q_e=\tfrac12(\chi_--\chi_+),\qquad Q_b=\tfrac12(\psi_--\psi_+). \tag{1.4}$$
Along any arc in $\mathcal O$ from $\Gamma_+$ to $\Gamma_-$, i.e. for any axisymmetric sphere $S'$ around $\Sigma$, (1.3) and (1.4) give $J=\frac14\int\omega-\frac14\int(\chi d\psi-\psi d\chi)$; the first term is $\frac1{8\pi}\oint_{S'}K(\nu,\eta)dA$ and the second is the electromagnetic flux term. The sum does not depend on $S'$. (The symmetric normalization is essential if $Q\ne0$: replacing $\chi,\psi$ by $\chi+c_1,\psi+c_2$ in (1.3) and (1.4) would change $J$ to $J+\frac12(c_2Q_e-c_1Q_b)$, and (0.1) would be false for this quantity, e.g. for extreme Reissner–Nordström data. If the electromagnetic term tends to $0$ at infinity, $J$ is the usual limit of $\frac1{8\pi}\oint K(\nu,\eta)dA$; this limit is the definition used in [BKS].) If $M$ is not simply connected (Theorem 2), the potentials, their normalization and (1.4) refer to the end $\{r>R_0\}$, which is simply connected and contains two components of the axis; so $J$ and $Q$ are defined at infinity.

If $e_1,e_2$ is a $q$-orthonormal frame of $\eta^\perp$ and $e_3=\eta/b$, then, up to signs,
$$\omega(e_1)=\pm b^2K_{23},\quad \omega(e_2)=\pm b^2K_{13},\quad d\chi(e_1)=\pm bE_2,\quad d\chi(e_2)=\pm bE_1,\quad\text{same for }\psi,B. \tag{1.5}$$

### 1.4 Reduced energy
For $\Psi=(U,v,\chi,\psi)$ on $\mathbb R^3$ with cylindrical coordinates $(\rho,z,\phi)$ and flat measure $dx$ let
$$I(\Psi)=\frac1{8\pi}\int_{\mathbb R^3}\Big(|\nabla U|^2+\frac{e^{4U}}{\rho^4}|dv+\chi d\psi-\psi d\chi|^2+\frac{e^{2U}}{\rho^2}(|d\chi|^2+|d\psi|^2)\Big)dx . \tag{1.6}$$
$\Psi_0$ denotes the extreme Kerr–Newman map with the axis values (1.4). Section 8 contains the facts about $\Psi_0$ that are used, in particular $I(\Psi_0)^2=\frac12(Q^2+\sqrt{Q^4+4J^2})$.

### 1.5 Elementary facts about $(M,g)$
$C$ denotes constants that depend only on the given data $(M,g,K,E,B)$; other dependence is written explicitly. The following is clear from (1.1), (1.2):

* (a) $|\nabla\log r|\le C/r$. The $q$-area of $\{r\le R'\}\subset\mathcal O$ is $\le CR'^2$ and the volume of $B_{R'}$ is $\le CR'^3$ for $R'\ge r_0$. $K\in L^2(M)$.
* (b) The mean curvature $H_{R'}$ of $\partial B_{R'}$ satisfies $1/R'\le H_{R'}\le3/R'$ and $|\mathrm{tr}_{\partial B_{R'}}K|\le CR'^{-\vartheta}<\frac12H_{R'}$ for $R'\ge C$.
* (c) (relative isoperimetric inequality) there is $c_I>0$ with $c_I|\Omega|^{2/3}\le \mathcal H^2(\partial^*\Omega\cap\mathrm{int}M)$ for bounded sets $\Omega\subset M$ of finite perimeter. Indeed $M$ with the metric $g$ is bi-Lipschitz to the exterior of a Euclidean ball, for which this is standard.
* (d) for measurable $\Omega\subset M$ of finite volume, $\int_{\Omega}r^{-2}dV\le C|\Omega|^{1/3}$ (compare with a ball of the same volume).

### 1.6 Index of notation
| Symbol | Meaning | Defined in |
|---|---|---|
| $\eta$, $b=\lvert\eta\rvert$, $\beta=\log b$ | axial Killing field, its norm | 1.1, 1.2 |
| $q$, $\mathcal O$, $\Gamma_\pm$, $r$, $B_R$ | orbit metric, orbit space, the two parts of the axis, coordinate radius, $\{r\le R\}$ | 1.2 |
| $v,\chi,\psi$; $\omega=dv+\chi d\psi-\psi d\chi$ | twist, electric and magnetic potentials | (1.3) |
| $f$, $N$; $T$ | function whose graph is used, lapse; value of $f$ on $\Sigma$ | 2.1, (2.5) |
| $\bar g=g+N^2df^2$, $\bar q=q+N^2df^2$ | deformed metrics | (2.1) |
| $S=N\lvert\nabla f\rvert$, $C_S=\sqrt{1+S^2}$, $\tau=S/C_S$, $V=NC_S$ | slope and derived quantities | (2.1) |
| $h$, $K'=h-K^\varepsilon$, $\mathcal Q(\cdot)$ | second fundamental form of the graph; difference; $\lvert\cdot\rvert^2-(\mathrm{tr}\,\cdot)^2$ | 2.1, (2.2), 3.2 |
| $\bar Z=\bar\rho+i\bar z$; $D$, $\varrho$ | Weyl coordinates of $\bar q$; slit (disc) that represents $\Sigma$, its radius | Lemma 2.2 |
| $Y=\bar\rho/b$, $U=\log Y$, $\Xi=U-\log N$; $dx$ | deformed Weyl potential; its deviation from $\log N$; flat measure of the $(\bar\rho,\bar z,\phi)$ space | (2.6), Prop. 3.1 |
| $c$, $W=\sqrt{1+S^2/c}$, $k=W^{-2}$, $\kappa$, $\varepsilon_1$ | gauge parameters | 3.1, (3.3), (3.4) |
| $\delta,\mathcal M,\gamma$; $\varepsilon_2,R_1,R_3,R,j_a$ | parameters of the coupling and of its cut-offs | 4.1 |
| $\lambda=\lambda_{ax}+\lambda_r+\lambda_E$; $\mathsf g,\mathsf w$ | cut-off functions; factors in $\nabla\log N=\mathsf w(\mathsf g\nabla U-\nabla\lambda)$ | (4.2), (4.1), (4.4) |
| $\mathcal E$, $\mathcal E'$; $\mathcal A_{ax},\mathcal A_r$ | Dirichlet energy of $U$ and its part in the coupling region; cut-off errors | (4.5), Section 6 |
| $C$, $C_*$ | constants depending on the data only; on the data and all parameters | 1.5, Section 5 |
| $\theta_+$; $\theta$ | outer null expansion; polar angle ($\theta_1$ in (6.5) is a constant) | Section 0; 2.3, 7.1 |
| $\mathcal K$ | compact subsets of the open half-plane $\Pi$ | Section 7 |


## 2. The deformation and two identities

### 2.1 Notation
Let $f$ and $N>0$ be axisymmetric functions. Put
$$\bar g=g+N^2df^2,\quad \bar q=q+N^2df^2,\quad S=N|\nabla f|,\quad C_S=\sqrt{1+S^2},\quad \tau=S/C_S,\quad V=NC_S,\quad \xi=-N^2\nabla f, \tag{2.1}$$
$$h_{ij}=-\frac1V\nabla_{(i}\xi_{j)}=\frac N{C_S}\,(f_{ij}+n_if_j+n_jf_i),\qquad n=\nabla\log N . \tag{2.2}$$
Norms and covariant derivatives without bar refer to $g$. Since $df(\eta)=0$, $\bar g=\bar q+b^2(d\phi+A)^2$ with the same $b$ and $A$. Volume elements: $dV_{\bar g}=C_S\,dV$. For a symmetric tensor $P'$ let $\mathcal Q(P')=|P'|^2-(\mathrm{tr}P')^2$.

At points with $\nabla f\neq0$ I use the orthonormal frame $e_1=\nabla f/|\nabla f|$, $e_2\perp e_1,\eta$, $e_3=\eta/b$; indices $1,2,3$ refer to it. ($e_1,e_2$ also denote the projected frame on $\mathcal O$.) Then $\xi=-NS\,e_1$, $|\xi|/V=\tau<1$, $V^2=N^2+|\xi|^2$, and
$$h_{33}=\tfrac N{C_S}|\nabla f|\,\beta_1,\qquad h_{13}=0,\qquad h_{23}=\tau y,\quad y:=\pm\tfrac12bF(e_1,e_2). \tag{2.3}$$
($h_{13}=0$ because $\nabla^2f(e_1,e_3)=e_3(e_1f)-(\nabla_{e_3}e_1)f=0$; $h_{23}$ follows from $\langle\nabla_{e_3}e_2,e_1\rangle=\frac12\langle [e_2,e_1],e_3\rangle\cdot(\pm1)=\pm\frac12bF(e_1,e_2)$ for the Riemannian submersion $M\to\mathcal O$.)

### 2.2 Pointwise identity
**Lemma 2.1.** For $f\in C^3$, $N\in C^2$, with $K'=h-K$ and $P=K'-(\mathrm{tr}K')g$,
$$N\,\bar R\,dV_{\bar g}=\big[16\pi\mu\,V+16\pi J(\xi)+V\mathcal Q(K')+2\,\mathrm{div}(P(\xi))\big]dV . \tag{2.4}$$

*Proof.* In the static Lorentzian metric $-N^2dt^2+\bar g$ the graph $t=f$ has induced metric $\bar g-N^2df^2=g$. With $\mathbf n$ its future unit normal, $\partial_t=V\mathbf n+\xi$ along the graph, with $V,\xi$ as in (2.1). $\partial_t$ is a Killing field, so the second fundamental form of the graph is $-V^{-1}\nabla_{(i}\xi_{j)}=h_{ij}$. Let $\mathbf G$ be the Einstein tensor. For the slices $t=const$, which are totally geodesic with unit normal $\partial_t/N$: $\mathbf G(\partial_t/N,\partial_t/N)=\frac12\bar R$ and $\mathbf G(\partial_t,X)=0$ for $X\perp\partial_t$. Since $\mathbf n=\frac{V}{N}\cdot\frac{\partial_t}{N}+(\text{part}\perp\partial_t)$, this gives $\mathbf G(\partial_t,\mathbf n)=\frac12V\bar R$. The Gauss and Codazzi equations of the graph give $\mathbf G(\mathbf n,\mathbf n)=\frac12(R-|h|^2+(\mathrm{tr}h)^2)$ and $\mathbf G(\mathbf n,X)=\mathrm{div}(h-(\mathrm{tr}h)g)(X)$. Hence
$$V\bar R=V(R-\mathcal Q(h))+2\,\mathrm{div}(h-(\mathrm{tr}h)g)(\xi).$$
Insert $R=16\pi\mu+\mathcal Q(K)$ and $\mathrm{div}(h-(\mathrm{tr}h)g)=8\pi J+\mathrm{div}P$, and use $\mathrm{div}(P)(\xi)=\mathrm{div}(P(\xi))-\langle P,\nabla\xi\rangle=\mathrm{div}(P(\xi))+V\langle P,h\rangle$. The terms without derivative are $V$ times
$$\mathcal Q(K)-\mathcal Q(h)+2\langle K',h\rangle-2\,\mathrm{tr}K'\,\mathrm{tr}h=\mathcal Q(h-K).$$
Finally $N\,dV_{\bar g}=V\,dV$. $\square$

(Independent check with computer algebra at 40 digits: `code/check_identity.py`.)

### 2.3 Weyl coordinates of the deformed metric
From now on let $R>4r_0$ and let $f$ satisfy
$$f=T \text{ on }\Sigma,\qquad 0\le f\le T,\qquad f=0\text{ on }\partial B_R,\qquad f:=0\text{ on }M\setminus B_R, \tag{2.5}$$
where $f$ is smooth on $\overline{B_R}$, $N$ is smooth on $M$, and $N$ is constant near the axis and for $r\ge R/4$. So $\bar q$ is smooth on both sides of $\partial B_R$ and equal to $q$ outside; its normal component may jump there. (Lemma 2.2 only needs $f\in C^2(\overline{B_R})$, $N\in C^1$; it is used in this generality in Section 5.)

**Lemma 2.2.** (i) There are a number $\varrho>0$ and a homeomorphism $\bar Z=\bar\rho+i\bar z$ of $\mathcal O\setminus\Sigma$ onto $\{\mathrm{Re}\,\bar Z\ge0\}\setminus\{\bar z=0,\,0\le\bar\rho\le\varrho\}$ that is conformal for $\bar q$, maps $\Gamma_\pm$ to $\{\bar\rho=0,\pm\bar z>0\}$, and satisfies $\bar Z=Z+ia_0+O(1/Z)$, $a_0\in\mathbb R$, at infinity ($Z=\rho+iz$). $\bar Z$ extends continuously to $\Sigma$, which is mapped onto the two sides of the slit. In particular $\bar\rho$ is the $\bar q$-harmonic function on $\mathcal O$ with $\bar\rho=0$ on $\Gamma$, conormal derivative zero on $\Sigma$, and $\bar\rho-\rho\to0$ at infinity, and $\varrho=\max_\Sigma\bar\rho$.
(ii) $0\le\bar\rho\le4R$ and $|\bar z|\le8R$ on $B_R$.

*Proof.* (i) Extend the conformal structure of $\bar q$ by the reflection $\rho\mapsto-\rho$ to $\{Z\in\mathbb C:|Z|\ge r_0\}$, and then by the inversion in the circle $|Z|=r_0$ to $\mathbb C\setminus\{0\}$. This is a measurable conformal structure of bounded eccentricity, standard for $|Z|>R$. The measurable Riemann mapping theorem gives a homeomorphism $\Upsilon$ of the Riemann sphere, conformal for this structure, with $\Upsilon(0)=0$, $\Upsilon(\infty)=\infty$. It is unique up to a complex factor, so the factor can be chosen such that $\Upsilon$ commutes with the reflection in the imaginary axis and maps $\{|Z|\ge r_0\}$ onto $\{|\Upsilon|\ge1\}$; then $\Upsilon=(Z+ia_0+O(1/Z))/c'$ near infinity, with $c'>0$ (if necessary, replace $\Upsilon$ by $-\Upsilon$). Put $\bar Z=c'(\Upsilon+1/\Upsilon)$ and $\varrho=2c'$. The Joukowski map is injective on $|\Upsilon|>1$ and maps $|\Upsilon|=1$ onto the two-sided segment $[-2c',2c']$. This gives all assertions; $\bar z=0$ on $\Sigma$ means that the conjugate function $\bar\rho$ has zero conormal derivative there.

(ii) Let $\mathsf m=\max_{B_R}\bar\rho$. By the maximum principle (Neumann condition on $\Sigma$) it is attained at a point of $\partial B_R$ with polar angle $\theta$. There the conormal derivative from inside is $\ge0$; it equals $\partial_r\bar\rho$ from outside, up to a positive factor. Outside, $\bar\rho=\rho(1-R^2/r^2)+w_1$ with $w_1$ harmonic, bounded, $0$ on the axis, and $w_1\le \mathsf m$ on $r=R$. Let $w_2$ be the bounded harmonic function on $\{r>R,\rho>0\}$ with values $\mathsf m$ on $r=R$ and $0$ on the axis. Then $w_1\le w_2$ with equality at the maximum point, so $0\le\partial_r\bar\rho\le2\sin\theta+\partial_rw_2=2\sin\theta-\frac{2\mathsf m}{\pi R\sin\theta}$, since $w_2=\sum_{n\text{ odd}}\frac{4\mathsf m}{n\pi}(R/r)^n\sin n\theta$ and $\sum_{n\ \rm odd}\sin n\theta=\frac1{2\sin\theta}$ (Abel sum). Hence $\mathsf m\le\pi R$. For $\bar z$ let $\mathsf m_\pm$ be the maximum and minimum over $B_R$; $\mathsf m_-<0<\mathsf m_+$ because $\pm\bar z>0$ on $\Gamma_\pm$. Since $\bar z$ is harmonic, zero on $\Sigma$, and has zero conormal derivative on $\Gamma$, they are attained on $\partial B_R$. Outside, $\bar z=z(1-R^2/r^2)+w_3$ with $w_3$ bounded harmonic, Neumann condition on the axis, and limit $a_0=$ mean value of $w_3$ over the (doubled) circle $r=R$. At the maximum point $\partial_rw_3=-\frac1{4\pi R}\int_0^{2\pi}\frac{w_3(\theta)-w_3(\theta')}{\sin^2((\theta-\theta')/2)}d\theta'\le-\frac{\mathsf m_+-a_0}{2R}$, so $0\le 2-\frac{\mathsf m_+-a_0}{2R}$, i.e. $\mathsf m_+\le a_0+4R$; likewise $\mathsf m_-\ge a_0-4R$. With $\mathsf m_-<0<\mathsf m_+$ this gives $|a_0|\le4R$ and $|\bar z|\le8R$. $\square$

In $\mathbb R^3$ with cylindrical coordinates $(\bar\rho,\bar z,\phi)$ let $D=\{\bar z=0,\bar\rho\le\varrho\}$ (a disc) and let $dx$ be the flat measure. Functions on $M$ are regarded as axisymmetric functions on $\mathbb R^3\setminus D$ through $\bar Z$. Put
$$Y=\frac{\bar\rho}{b}>0,\qquad U=\log Y,\qquad \bar q=e^{2\alpha-2U}(d\bar\rho^2+d\bar z^2). \tag{2.6}$$
The Dirichlet density of a 1-form $\zeta$ on $\mathcal O$ is conformally invariant. Since $dV_{\bar g}=e^{2\alpha-3U}dx$ and $dV_{\bar g}=C_SdV$,
$$|\zeta|^2_{\rm flat}\,dx=|\zeta|^2_{\bar q}\;YC_S\,dV,\qquad |\zeta|^2_{\bar q}=\frac{\zeta(e_1)^2}{C_S^2}+\zeta(e_2)^2 . \tag{2.7}$$
I write $\int|\zeta|^2dx$ for the integral of this density, over $\mathbb R^3\setminus D$ or over the corresponding subset of $M$. (Only for such densities, and for the volume of sets in the flat space, is $dx$ used.)

### 2.4 Mass formula
**Lemma 2.3.** Let $f,N$ be as in 2.3 and let $\bar H$ be mean curvatures with respect to $\bar g$ (normal pointing to infinity). Then
$$16\pi m=\int_Me^U\bar R\,dV_{\bar g}+2\int|\nabla U|^2dx+\frac12\int_Me^Ub^2|F|^2_{\bar q}\,dV_{\bar g}-2\oint_\Sigma e^U\bar H\,dA_{\bar g}+2\oint_{\partial B_R}e^U(\bar H_{in}-\bar H_{out})\,dA_{\bar g}+4\pi^2\varrho, \tag{2.8}$$
where $|F|^2_{\bar q}=F(e_1,e_2)^2/C_S^2$.

*Proof.* On each side of $\partial B_R$ the metric $\bar g$ has the form (1.2) in the coordinates $(\bar\rho,\bar z,\phi)$, with $U,\alpha$ from (2.6). The scalar curvature formula for metrics of this form ([BKS, Section 2]) gives
$$e^U\bar R\,dV_{\bar g}=\Big[4\Delta U-2\Delta_2\alpha-2|\nabla U|^2\Big]dx-\tfrac12e^Ub^2|F|^2_{\bar q}dV_{\bar g},$$
$\Delta$ the Laplacian of $\mathbb R^3$, $\Delta_2=\partial_{\bar\rho}^2+\partial_{\bar z}^2$. With $X=4\nabla U-2\nabla\alpha+2\alpha\nabla\log\bar\rho$ one has $\mathrm{div}X=4\Delta U-2\Delta_2\alpha$. So one has to compute the fluxes of $X$.

*Infinity.* In the Cartesian coordinates belonging to $(\bar\rho,\bar z,\phi)$ the metric is asymptotically flat with the fall-off (1.1) (these coordinates differ from those belonging to $(\rho,z+a_0,\phi)$ by $O(1/r)$, with corresponding derivatives). Up to terms whose contribution to the mass integral vanishes, $g_{ij}-\delta_{ij}=-2U\delta_{ij}+2\alpha(\delta_{ij}-\hat\phi_i\hat\phi_j)$, and $\partial_ig_{ij}-\partial_jg_{ii}=4\partial_jU-2\partial_j\alpha+2\alpha\,\partial_j\log\bar\rho=X_j$. (The $A$-terms contribute only in the direction $\hat\phi$.) So the flux at infinity is $16\pi m$.

*Axis.* $\alpha=0$ on $\{\bar\rho=0\}$, because $\bar g$ is regular there; hence $\alpha=O(\bar\rho)$, and the flux through $\{\bar\rho=\epsilon\}$ tends to $0$. (The two poles of $\Sigma$ do not contribute either, see the proof of Lemma 11.2.)

*$\Sigma$.* On the slit $\partial_{\mathsf n}\bar\rho=0$ for the flat unit normal $\mathsf n=\pm\partial_{\bar z}$. The area element of $\Sigma$ is $dA_{\bar g}=e^{\alpha-2U}\bar\rho\,d\bar\rho\,d\phi$ and $\bar H=e^{U-\alpha}\partial_{\mathsf n}(\alpha-2U)$. So $\oint X\cdot\mathsf n\,\bar\rho d\bar\rho d\phi=-2\oint_\Sigma e^U\bar H\,dA_{\bar g}$, and this enters with the sign $-1$ since $\mathsf n$ points into the domain.

*Tip of the slit.* Near $\bar Z=\varrho$ we have $\bar Z-\varrho=c''\mathsf t^2(1+O(\mathsf t))$ with a conformal coordinate $\mathsf t$ that is regular up to the boundary. $U$ has bounded gradient with respect to $\mathsf t$, and $\bar q=e^{2\beta'}|d\mathsf t|^2$ with $\beta'$ bounded with bounded gradient, so $\alpha=-\frac12\log|\bar Z-\varrho|+\alpha'$, $|\nabla\alpha'|=O(|\bar Z-\varrho|^{-1/2})$. The flux of $X$ into a circle of radius $\epsilon$ around the tip gives $2\pi\varrho\cdot2\pi\epsilon\cdot2\partial_\epsilon(-\frac12\log\epsilon)+o(1)=-4\pi^2\varrho+o(1)$, i.e. $\int\mathrm{div}X\,dx$ contains the term $-4\pi^2\varrho$.

*$\partial B_R$.* $\bar Z$ solves a transmission problem with smooth interface and smooth coefficients on both sides, so it is smooth up to $\partial B_R$ from both sides. Moreover $d\bar Z\ne0$ there: the tangential derivatives from both sides agree and $\bar Z$ is conformal on each side, so a zero of $d\bar Z$ at $p\in\partial B_R$ from one side is a zero from both sides; outside we would have $\bar Z-\bar Z(p)=c(Z-p)^k+\dots$ with $c\ne0$ and $2\le k<\infty$ ($\bar Z^{-1}$ is Hölder continuous), so the image of the outer side would already fill the full angle around $\bar Z(p)$, and $\bar Z$ would not be injective. Hence $\partial B_R$ is a smooth curve in the $\bar Z$-plane. The tangential parts of $\bar q$ agree on both sides, so $U$ and $\alpha$ are continuous. With $\kappa_c$ the curvature of the curve, $\bar H=e^{U-\alpha}(\partial_{\mathsf n}(\alpha-2U)+\kappa_c+\partial_{\mathsf n}\log\bar\rho)$ on both sides. So the jump of the flux of $X$ is $\oint(X_{in}-X_{out})\cdot\mathsf n=-2\oint e^U(\bar H_{in}-\bar H_{out})dA_{\bar g}$.

*Convergence.* $e^U\bar R\,dV_{\bar g}$ is integrable: its density is bounded on $B_R$, and outside $B_R$ it is $Y R\,dV$ with $Y$ bounded and $R=16\pi\mu_{em}+2(|E|^2+|B|^2)+|K|^2\in L^1$ by (1.1). The other two volume integrals in (2.8) have nonnegative integrands. All fluxes have finite limits, so these integrals are finite. In particular
$$\mathcal E:=\int|\nabla U|^2dx<\infty. \tag{2.9}$$
Adding everything up gives (2.8). $\square$

(Numerical check on explicit spherically symmetric examples with $K\ne0$, variable $N$, slit and corner terms, error $<10^{-8}$: `code/check_mass_identity.py`. A consistency check with the literature: for $f=0$ one has $\bar Z=Z+r_0^2/Z$ and $\varrho=2r_0$, and if $R_g\ge0$, $H_\Sigma\le0$, then (2.8) gives $m\ge\frac\pi4\varrho$. This is the bound of [CN, Theorem 1.1], whose constant $m_1$ is $2r_0$.)

## 3. The mass inequality

### 3.1 Making the trapping strict
Let $d_\Sigma$ be the distance to $\Sigma$, $\nu=\nabla d_\Sigma$ in a collar of $\Sigma$, and let $\chi_\Sigma\in[0,1]$ be a smooth function of $d_\Sigma$, equal to $1$ near $\Sigma$, with support in the collar. For $\varepsilon_1\in(0,1]$ put
$$K^\varepsilon=K+\tfrac{\varepsilon_1}2\chi_\Sigma\,(3\nu\otimes\nu-g). \tag{3.1}$$
Then $\mathrm{tr}K^\varepsilon=0$; $K^\varepsilon(\eta,X)=K(\eta,X)$ for $X\perp\eta$ (since $\nu\perp\eta$), so $\omega$, $v$, $J$ are unchanged; $\mathrm{tr}_\Sigma K^\varepsilon=\mathrm{tr}_\Sigma K-\varepsilon_1$, so
$$\theta^\varepsilon_+:=H_\Sigma+\mathrm{tr}_\Sigma K^\varepsilon\le-\varepsilon_1\quad\text{on }\Sigma; \tag{3.2}$$
and the densities $\mu^\varepsilon,J^\varepsilon$ of $(g,K^\varepsilon)$ satisfy $|16\pi(\mu^\varepsilon-\mu)|+|16\pi(J^\varepsilon-J)|\le C\varepsilon_1\mathbf 1_{\mathrm{supp}\chi_\Sigma}$.

### 3.2 Gauge condition
Fix $c\in[1,\frac{11}{10}]$ and $\kappa\ge0$, and put
$$W=\sqrt{1+S^2/c},\qquad k=\frac{c}{c+S^2}=W^{-2}. \tag{3.3}$$
For $K'=h-K^\varepsilon$ I impose
$$k\,K'_{11}+K'_{22}+K'_{33}=\kappa f\quad\text{in }B_R . \tag{3.4}$$
Invariantly this is $\big(g^{ij}-\frac{N^2f^if^j}{c+S^2}\big)K'_{ij}=\kappa f$; it makes sense at points with $\nabla f=0$ (there $k=1$). By (2.2) and $\mathrm{tr}K^\varepsilon=0$, (3.4) is the equation
$$k f_{11}+f_{22}+f_{33}+2k\,n_1f_1=\frac{C_S}{N}\big(\kappa f-(1-k)K^\varepsilon_{11}\big), \tag{3.5}$$
where $f_1=|\nabla f|$ and $f_{ij}$ is the covariant Hessian. An equivalent divergence form is
$$\mathrm{div}\Big(\frac{N\nabla f}{W}\Big)=\frac{C_S}{W}\big(\kappa f-(1-k)K^\varepsilon_{11}\big)-k\,\frac SW\,n_1 . \tag{3.6}$$
[Proof of (3.6): $e_1(S)=Nf_{11}+Sn_1$, so $\mathrm{div}(N\nabla f/W)=\frac1W\big[N\Delta f+Sn_1-(1-k)(Nf_{11}+Sn_1)\big]=\frac1W\big[N(kf_{11}+f_{22}+f_{33})+kSn_1\big]$; insert (3.5).]

### 3.3 The inequality
**Proposition 3.1.** Let $R$ be so large that 1.5(b) holds for $R'=R$ and $\mathrm{supp}\chi_\Sigma\subset B_R$. Let $f,N$ be as in 2.3, let (3.4) hold with $\kappa T\le\varepsilon_1$, and put $\Xi=U-\log N$. Then
$$\boxed{\;16\pi m\ \ge\int\Big[2|\nabla U|^2-2\ell(S)\,|\nabla\Xi|^2+\frac{2|\omega|^2}{b^4}+\frac{2(|d\chi|^2+|d\psi|^2)}{b^2}\Big]dx-2\oint_\Sigma e^UH^+_\Sigma\,dA-\mathrm{err}_R-\mathrm{err}_{\varepsilon_1}\;} \tag{3.7}$$
with $H^+=\max(H,0)$, $\ell(S)=0$ for $r>R$, and
$$0\le\ell(S)\le\min\Big(\frac c4,\frac{3S^2}8\Big),\qquad 0\le\mathrm{err}_R\le CR^{3-2\vartheta},\qquad 0\le\mathrm{err}_{\varepsilon_1}\le C\varepsilon_1\int_{\mathrm{supp}\chi_\Sigma}YC_S\,dV. \tag{3.8}$$
Here $1/b=e^U/\bar\rho$, so apart from the $\ell$-term the integral is $16\pi I(\Psi)$ for $\Psi=(U,v,\chi,\psi)$, the integration being over $\mathbb R^3\setminus D$.

*Proof.* **(a) Region $r>R$.** Here $S=0$, $\bar g=g$, and $e^UR=e^U(16\pi\mu+|K|^2)$ with $16\pi\mu\ge2(|E|^2+|B|^2)$ and $|K|^2\ge2K_{13}^2+2K_{23}^2$ in any orthonormal frame with $e_3=\eta/b$. By (1.5) and (2.7) this gives the last two terms of (3.7) on $r>R$.

**(b) Region $r<R$.** Since $e^U\bar RdV_{\bar g}=\frac{e^U}N\,N\bar RdV_{\bar g}$ and $e^U/N=e^\Xi$, (2.4) for $(g,K^\varepsilon)$ gives
$$e^U\bar R\,dV_{\bar g}=e^\Xi\big[16\pi\mu^\varepsilon V+16\pi J^\varepsilon(\xi)+V\mathcal Q(K')-2P(\nabla\Xi,\xi)\big]dV+2\,\mathrm{div}(e^\Xi P(\xi))dV .$$
I add and subtract $2\,\mathrm{div}(e^\Xi\kappa f\xi)$. Write $E_\kappa=\kappa f$. With $\mathrm{div}\xi=-V\mathrm{tr}h$, $\xi=-NSe_1$, $V=NC_S$, $\mathrm{tr}h=\mathrm{tr}K'=(1-k)K_{11}'+E_\kappa$, and $u=K'_{22}+K'_{33}=E_\kappa-kK'_{11}$, $x=K'_{11}$,
$$e^U\bar RdV_{\bar g}=e^\Xi V\,\mathcal B\,dV+2\,\mathrm{div}\big(e^\Xi(P(\xi)+\kappa f\xi)\big)dV,$$
$$\mathcal B=16\pi\mu^\varepsilon+16\pi J^\varepsilon(\tfrac\xi V)+\mathcal Q(K')+2\tau[-\Xi_1u+\Xi_2K'_{12}]+2E_\kappa\big((1-k)x+E_\kappa\big)+\frac{2\kappa S^2}{V}+2\tau E_\kappa\Xi_1 .$$
Drop $2\kappa S^2/V\ge0$. Since $K_{22}'^2+K_{33}'^2\ge u^2/2$,
$$\mathcal Q(K')\ge-\tfrac12u^2-2xu+2K_{12}'^2+2K_{13}'^2+2K_{23}'^2 .$$
Inserting $u=E_\kappa-kx$, the terms with $x,E_\kappa,\Xi_1$ add up to
$$\big(2k-\tfrac12k^2\big)x^2-kE_\kappa x+\tfrac32E_\kappa^2+2k\tau\Xi_1x\ \ge\ \tfrac{2k(3-k)}3x^2+2k\tau\Xi_1x\ \ge\ -\frac{3k\tau^2}{2(3-k)}\Xi_1^2, $$
and $2K_{12}'^2+2\tau\Xi_2K'_{12}\ge-\frac12\tau^2\Xi_2^2$. Because $\frac{3k\tau^2C_S^2}{2(3-k)}=\frac{3cS^2}{2(2c+3S^2)}$, the sum of these terms is
$$\ge-2\ell(S)\Big(\frac{\Xi_1^2}{C_S^2}+\Xi_2^2\Big),\qquad \ell(S)=\max\Big(\frac{3cS^2}{4(2c+3S^2)},\frac{S^2}{4(1+S^2)}\Big)\le\min\Big(\frac c4,\frac{3S^2}8\Big).$$

*Twist.* $K'_{13}=-K_{13}$, $K'_{23}=\tau y-K_{23}$ by (2.3), and the $F$-term of (2.8) equals $\frac12e^U\frac{b^2F_{12}^2}{C_S^2}dV_{\bar g}=e^\Xi V\cdot\frac{2y^2}{C_S^2}dV$. Since $\tau^2+C_S^{-2}=1$,
$$2K_{13}^2+2(\tau y-K_{23})^2+\frac{2y^2}{C_S^2}=2K_{13}^2+2(y-\tau K_{23})^2+\frac{2K_{23}^2}{C_S^2}\ \ge\ 2\Big(K_{13}^2+\frac{K_{23}^2}{C_S^2}\Big)=\frac{2|\omega|^2_{\bar q}}{b^4}.$$

*Matter.* $16\pi\mu+16\pi J(\xi/V)=16\pi(\mu_{em}+J_{em}(\xi/V))+2(|E|^2+|B|^2)+4\tau(E\times B)_1$. The first bracket is $\ge0$ since $|\xi|/V<1$. Minimizing over $E_3,B_3$,
$$2(|E|^2+|B|^2)+4\tau(E_2B_3-E_3B_2)\ \ge\ 2(E_1^2+B_1^2)+\frac{2(E_2^2+B_2^2)}{C_S^2}=\frac{2(|d\chi|^2_{\bar q}+|d\psi|_{\bar q}^2)}{b^2}.$$
The change from $\mu,J$ to $\mu^\varepsilon,J^\varepsilon$ costs at most $C\varepsilon_1\int_{\mathrm{supp}\chi_\Sigma}e^\Xi V\,dV$. Since $e^\Xi V=YC_S$, (2.7) turns all densities into the form of (3.7).

**(c) Boundary terms at $\Sigma$.** $f=T\ge f$ on $\Sigma$, so $\nabla f=-|\nabla f|\nu$ and $\xi=\xi_\nu\nu$ with $\xi_\nu=NS\ge0$. Moreover $dA_{\bar g}=dA$, $\bar H=H/C_S$, and $P(\nu,\xi)=-\xi_\nu(\mathrm{tr}_\Sigma h-\mathrm{tr}_\Sigma K^\varepsilon)$ with $\mathrm{tr}_\Sigma h=\frac N{C_S}H\,\partial_\nu f=-\frac{\xi_\nu H}V$. So the boundary terms, from (2.8) and from the divergence, are
$$-2\oint_\Sigma e^\Xi\Big[\frac{NH}{C_S}+\frac{\xi_\nu^2H}{V}+\xi_\nu\mathrm{tr}_\Sigma K^\varepsilon+\kappa T\xi_\nu\Big]dA=-2\oint_\Sigma e^\Xi\big[(V-\xi_\nu)H+\xi_\nu(\theta^\varepsilon_++\kappa T)\big]dA ,$$
because $N^2+\xi_\nu^2=V^2$. The last term is $\ge0$ by (3.2) and $\kappa T\le\varepsilon_1$, and $0<V-\xi_\nu=N(C_S-S)\le N$. This gives $\ge-2\oint_\Sigma e^UH^+dA$.

**(d) Boundary terms at $\partial B_R$.** Here $f=0$ (no $\kappa$-term), $\bar H_{in}=H_R/C_S$, $\bar H_{out}=H_R$, and with the same computation as in (c) the total is
$$2\oint_{\partial B_R}e^U\big[H_R(C_S-1)+S\,\mathrm{tr}_{\partial B_R}K\big]dA\ \ge\ -2\oint_{\partial B_R}Y\frac{|\mathrm{tr}_{\partial B_R}K|^2}{H_R}dA,$$
since $\min_{S\ge0}(H_R\sqrt{1+S^2}-S|t|)=\sqrt{H_R^2-t^2}\ge H_R-t^2/H_R$ for $|t|<H_R$. By 1.5(b), Lemma 2.2(ii) and $Y\,dA=2\pi\bar\rho\,d\mathrm{l}$ the last integral is $\le CR^{1-2\vartheta}\cdot R\cdot R$.

Dropping $4\pi^2\varrho\ge0$ in (2.8) gives (3.7). $\square$

(Independent check of (b), symbolically and with $2\cdot10^6$ random samples: `code/check_bulk.py`.)

**The point of (3.7).** It holds for *every* $N$. If $N=Y$, then $\Xi=0$ and the integral is exactly $16\pi I(\Psi)$. For any other $N$ one loses at most $\frac c2\int|\nabla\Xi|^2dx$, i.e. (up to the factor $c$, which is close to $1$) one quarter of the energy $2\int|\nabla\Xi|^2dx$ of $\Xi$.

## 4. The clamped coupling

### 4.1 Definition
Fix once and for all smooth functions

* $\chi_0:\mathbb R\to[0,1]$, $\chi_0=0$ on $(-\infty,1]$, $\chi_0=1$ on $[2,\infty)$, $0\le\chi_0'\le2$;
* $\varpi:\mathbb R\to[0,\infty)$ convex, $\varpi(t)=0$ for $t\le0$, $\varpi(t)=t-\frac12$ for $t\ge1$ (so $0\le\varpi'\le1$, $\varpi(t)\le t^+$);
* for $\mathcal M>1$: $\tilde c_{\mathcal M}:[0,\infty)\to[0,2\mathcal M]$ concave, nondecreasing, $\tilde c_{\mathcal M}(y)=y$ for $y\le\mathcal M$, constant for $y\ge2\mathcal M$. For $\gamma>3$ put $G_\gamma(Y)=\int_0^Y\gamma\,\tilde c_{\mathcal M}(y)^{\gamma-1}dy$ for $Y\ge 0$ and $G_\gamma(Y)=0$ for $Y<0$.

Then $G_\gamma$ is convex, $G_\gamma(Y)=Y^\gamma$ for $0\le Y\le\mathcal M$, and
$$0<\mathsf g(Y):=\frac{YG_\gamma'(Y)}{\gamma G_\gamma(Y)}\le1,\quad \mathsf g=1\text{ for }Y\le\mathcal M,\qquad G_\gamma(Y)^{1/\gamma}\le2\mathcal M\Big(\frac{\gamma Y}{2\mathcal M}\Big)^{1/\gamma}. \tag{4.1}$$
[$(\gamma G_\gamma-YG_\gamma')'=\gamma(\gamma-1)\tilde c^{\gamma-2}(\tilde c-Y\tilde c')\ge0$ by concavity.]

**Parameters:** $0<\delta<1<\mathcal M$ with $2\delta<\mathcal M$; $\varepsilon_2$; $T$; $R_1<R_3$, $R=4R_3e^{1/\varepsilon_2}$; $j_a$; $\gamma$, $c=1+\frac1\gamma$; $\varepsilon_1$, $\kappa=\frac{\varepsilon_1}{2T}$. They are chosen in this order; each may depend on all previous ones. Put
$$\lambda_1=\log\frac{2\mathcal M}\delta+1,\qquad \mathcal E_1=2(16\pi m^++3),\qquad m^+=\max(m,0) .$$
(The sign of $m$ is not known at this stage.)

**Cut-off functions:** for $x\in M$, $e\in\mathbb R$ let $\lambda(x,e)=\lambda_{ax}+\lambda_r+\lambda_E$ with
$$\lambda_{ax}=\lambda_1\chi_0\Big(\frac{-\beta}{j_a}\Big),\qquad \lambda_r=\lambda_1\chi_0\Big(1+\varepsilon_2\log\frac r{R_3}\Big),\qquad \lambda_E=\lambda_1\chi_0\Big(\frac e{\mathcal E_1}\Big). \tag{4.2}$$
So $\lambda_{ax}=0$ where $b\ge e^{-j_a}$ and $=\lambda_1$ where $b\le e^{-2j_a}$; $\lambda_r=0$ for $r\le R_3$, $=\lambda_1$ for $r\ge R/4$, and $|\nabla\lambda_r|\le C\lambda_1\varepsilon_2/r$; $\lambda_E$ is a constant function of $x$.

**Coupling:** $N=N[Y,e]$ is defined by
$$\Big(\frac N\delta\Big)^\gamma=1+\varpi(\mathcal G-1),\qquad \mathcal G=\delta^{-\gamma}e^{-\gamma\lambda(x,e)}G_\gamma(Y),\qquad Y=\frac{\bar\rho}b . \tag{4.3}$$

### 4.2 Properties
Let $Y_{max}:=8R\,e^{2j_a}$ and assume that $\gamma\ge\gamma_0(\mathcal M,\delta,Y_{max})$ is so large that $\big(4\gamma Y_{max}/\mathcal M\big)^{1/\gamma}\le\frac54$; let $\gamma_0\ge10$, so that $c\le\frac{11}{10}$. For $0\le Y\le2Y_{max}$:

* (N1) $\delta\le N\le3\mathcal M$. [$N=\delta$ if $\mathcal G\le1$; otherwise $N^\gamma\le\delta^\gamma\mathcal G\le G_\gamma(Y)$ and $N\le2\mathcal M(\gamma Y/2\mathcal M)^{1/\gamma}\le\frac52\mathcal M$ by (4.1).]
* (N2) If $\lambda(x,e)\ge\lambda_1$, then $N=\delta$. [$e^{-\lambda_1}G_\gamma^{1/\gamma}\le\frac{\delta}{2e\mathcal M}\cdot\frac52\mathcal M\le\delta$ gives $\mathcal G\le1$.] So $N=\delta$ where $b\le e^{-2j_a}$, where $r\ge R/4$, and everywhere if $e\ge2\mathcal E_1$.
* (N3) For $Y>0$,
$$\nabla\log N=\mathsf w\,(\mathsf g\nabla U-\nabla\lambda),\qquad \mathsf w=\frac{\varpi'(\mathcal G-1)\,\mathcal G}{1+\varpi(\mathcal G-1)}\in[0,2],\qquad \nabla\Xi=(1-\mathsf w\mathsf g)\nabla U+\mathsf w\nabla\lambda . \tag{4.4}$$
[For $\mathcal G\le2$: $\varpi'\mathcal G\le2$. For $\mathcal G\ge2$: $\mathsf w=\mathcal G/(\mathcal G-\frac12)\le\frac43$.] In particular $|1-\mathsf w\mathsf g|\le1$ always.
* (N4) $\mathsf w>0$ implies $\mathcal G>1$, hence $Y>\delta$, $b>e^{-2j_a}$, $r<R/4$ and $e<2\mathcal E_1$.
* (N5) If $\lambda(x,e)=0$ and $2\delta\le Y\le\mathcal M$, then $\mathcal G=(Y/\delta)^\gamma\ge2^\gamma$, $\mathsf g=1$ and $0\le\mathsf w-1=\frac1{2\mathcal G-1}\le2^{-\gamma}$.
* (N6) At fixed $x$ and $e$, $N^\gamma$ is a convex nondecreasing function of $\bar\rho$.

Formula (4.3) will be used on the set $D_a=\{b\ge\frac12e^{-2j_a},\ r\le\frac R2\}$, on which $Y\le Y_{max}$ by Lemma 2.2(ii). ($j_a$ is always taken so large that $\{b\le e^{-j_a},r\le R\}$ is a thin neighbourhood of the axis in which $\partial_\rho b>0$; then the curves $b=const$ in it are smooth graphs over the axis.) Outside $D_a$ I define $N:=\delta$. By (N2) both definitions agree near the boundary of $D_a$, so $N$ is as smooth as $Y$.

So $N\approx Y$ where $2\delta\le Y\le\mathcal M$ and $\lambda=0$; near the axis, far out, and for too large energy the coupling is switched off completely.

### 4.3 The coupled system
Let $\zeta_a:M\to[0,1]$ be a smooth axisymmetric cut-off function, $\zeta_a=1$ on $\{b\ge e^{-2j_a},r\le R/4\}$, $\mathrm{supp}\zeta_a\subset D_a$. Let $\chi_1:\mathbb R\to[0,1]$ be smooth, $\chi_1(t)=0$ for $t\le\frac12$ and $\chi_1=1$ for $t\ge1$. The unknowns are $f$ and $\bar\rho$; the equations are

* (S1) $f$ solves (3.5) in $B_R$ with $f=T$ on $\Sigma$, $f=0$ on $\partial B_R$ ($f:=0$ outside);
* (S2) $\bar\rho$ is the $\bar q$-harmonic function of Lemma 2.2 for $\bar q=q+N^2df^2$;
* (S3) $N=N[\bar\rho/b,\mathcal E']$ as in (4.3), where
$$\mathcal E'=\int\zeta_a\,\chi_1(Y/\delta)\,|\nabla U|^2dx\ \le\ \mathcal E=\int_{\mathbb R^3\setminus D}|\nabla U|^2dx<\infty \tag{4.5}$$
(finite by (2.9)).

By (N4), $\int_{\{\mathsf w>0\}}|\nabla U|^2dx\le\mathcal E'$. If $\mathcal E'\ge2\mathcal E_1$ then $N\equiv\delta$.

**Theorem 4.1 (existence).** For all parameters as above with $R\ge C$, $\gamma\ge\gamma_0(\mathcal M,\delta,R,j_a)$ and $\kappa T=\varepsilon_1/2$, the system (S1)–(S3) has an axisymmetric solution with $f\in C^\infty(\overline{B_R})$, $0\le f\le T$, and $N\in C^\infty(M)$.

## 5. Existence for fixed parameters (proof of Theorem 4.1)

In this section all parameters are fixed. $C_*$ denotes constants that may depend on **all** parameters (including $\varepsilon_1,\kappa$), and $\epsilon(S)$ denotes functions with $\epsilon(S)\to0$ as $S\to\infty$, for fixed parameters. $c=1+\frac1\gamma$ and
$$a:=\frac{c-1}{c+1}=\frac1{2\gamma+1},\qquad\text{so}\quad \gamma a<\tfrac12 . \tag{5.1}$$

### 5.1 The homotopy
For $\sigma\in[0,1]$ let (S)$_\sigma$ be the system (S1)–(S3) with boundary value $T_\sigma=\min(1,2\sigma)T$ instead of $T$ and with $\lambda+\lambda_1\min(1,2-2\sigma)$ instead of $\lambda$. For $\sigma\le\frac12$ the coupling is off ($N\equiv\delta$); for $\sigma=1$ this is the original system. (N1)–(N6) hold for all $\sigma$ (in (N5) for $\sigma=1$ only).

**Fixed-point map.** Let $\mathfrak c:\mathbb R\to\mathbb R$ be smooth, nondecreasing, with $\mathfrak c(Y)=Y$ for $0\le Y\le Y_{max}$, $\mathfrak c\le2Y_{max}$, $\mathfrak c(Y)\le 0$ for $Y\le0$. Let
$$\mathcal X=C^2_{ax}(\overline{B_R})\times C^1_{ax}(D_a)\times\mathbb R .$$
For $(f,Y,e)\in\mathcal X$: let $N=N_\sigma[\mathfrak c(Y),e]$ on $D_a$ and $N=\delta$ elsewhere (consistent by (N2)). Let $\hat\rho$ be the harmonic function of Lemma 2.2 for $\bar q=q+N^2df^2$ (here $f$ need not satisfy the boundary conditions in (2.5); part (i) of the lemma and its proof only use that $\bar q$ is bounded and measurable, uniformly elliptic on $B_R$, and equal to $q$ outside); $\hat Y=\hat\rho/b$ on $D_a$; $\hat e=\int_{D_a}\zeta_a\chi_1(\hat Y/\delta)|\nabla\log\hat Y|^2_{\bar q}\,\hat YC_S\,dV$ (cf. (4.5), (2.7)). Let $\hat N=N_\sigma[\mathfrak c(\hat Y),\hat e]$, $\hat S=\hat N|\nabla f|$, $\hat k=c/(c+\hat S^2)$, and let $\hat f$ be the solution of the *linear* Dirichlet problem
$$\Big(g^{ij}-\frac{\hat N^2f^if^j}{c+\hat S^2}\Big)\hat f_{ij}+2\hat k\langle\nabla\log\hat N,\nabla\hat f\rangle+\frac{C_{\hat S}\hat N}{c+\hat S^2}K^\varepsilon(\nabla f,\nabla\hat f)-\frac{C_{\hat S}\,\kappa}{\hat N}\hat f=0,\qquad \hat f|_\Sigma=T_\sigma,\ \hat f|_{\partial B_R}=0 . \tag{5.2}$$
Put $\mathcal T_\sigma(f,Y,e)=(\hat f,\hat Y,\hat e)$. If $(f,Y,e)=\mathcal T_\sigma(f,Y,e)$, then $f$, $\bar\rho=\hat\rho$ solve (S)$_\sigma$, provided $0\le Y\le Y_{max}$ on $D_a$. This holds by Lemma 2.2(ii).

$\mathcal T:[0,1]\times\mathcal X\to\mathcal X$ is continuous and compact: $(f,N)\in C^2\times C^1$ gives coefficients of the equation for $\hat\rho$ in $C^1(\overline{B_R})$; the solution depends continuously on them in the energy norm, and elliptic regularity (interior and at the Neumann boundary $\Sigma$, away from the axis) gives bounds and continuity of $\hat Y$ in $C^{1,\alpha}(D_a)$. [Energy norm: write $\hat\rho=\chi_c\rho+u'$ with a fixed cut-off function $\chi_c(r)$, $\chi_c=0$ near $\Sigma$ and $\chi_c=1$ for large $r$. The equation is $\mathrm{div}_q(\mathbf a\nabla\hat\rho)=0$ with $\mathbf a=I$ outside $B_R$. So $u'$ is the solution in the space of functions with $\int|\nabla u'|^2dA_q<\infty$ and $u'=0$ on $\Gamma$ (a Hilbert space by Hardy's inequality) of $\int\langle\mathbf a\nabla u',\nabla\varphi\rangle=-\int\langle\mathbf a\nabla(\chi_c\rho),\nabla\varphi\rangle$, a bounded functional of $\varphi$, since $\rho$ is harmonic. For two coefficients $\|\nabla(u_1'-u_2')\|_{L^2}\le C'\sup|\mathbf a_1-\mathbf a_2|$, where $C'$ is uniform as long as $f$ is bounded in $C^1$.] $\hat e$ is then continuous. In (5.2) the coefficients are bounded in $C^{0,\alpha}(\overline{B_R})$, the zero order coefficient is $\le0$, so $\hat f$ is unique (hence axisymmetric) and bounded in $C^{2,\alpha}$ by Schauder theory, with continuous dependence.

**Degree at $\sigma=0$.** Here $T_0=0$, so $\hat f=0$, and $N\equiv\delta$, so $\hat Y,\hat e$ depend on $f$ only: $\mathcal T_0(f,Y,e)=(0,\hat Y[f],\hat e[f])$. The homotopy $(0,\hat Y[sf],\hat e[sf])$, $s\in[0,1]$, has only the fixed point $(0,\hat Y[0],\hat e[0])$ and ends at a constant map. So the Leray–Schauder degree of $\mathrm{id}-\mathcal T_0$ on a large ball is $1$. It remains to bound all fixed points in $\mathcal X$ uniformly in $\sigma$; then (S)$_1$ has a solution.

### 5.2 Bounds for $f$ and $\bar\rho$
For a fixed point, the maximum principle for (5.2) gives $0\le f\le T_\sigma\le T$. Lemma 2.2(ii) gives $0\le\bar\rho\le4R$ in $B_R$, so $0<Y\le Y_{max}$ on $D_a$ and $\delta\le N\le3\mathcal M$. Fixed points are smooth: $f\in C^{2,\alpha}$ and $\bar\rho\in C^{1,\alpha}$ first, then one alternates between the two equations.

### 5.3 Two identities
Away from the axis consider a point with $\nabla f\ne0$. For functions $u$ on $\mathcal O$ write $u_i=e_i(u)$, and
$$L=\log S,\quad p=\log N,\quad \kappa_1=\langle\nabla_{e_1}e_1,e_2\rangle,\quad \kappa_2=\langle\nabla_{e_2}e_2,e_1\rangle,\quad m_S=(1-k)\frac{C_S}S .$$
(connection of $q$; $K_{11}$ means $K^\varepsilon_{11}$.) Then
$$\kappa_1=L_2-p_2,\qquad \kappa_2=k(L_1+p_1)+\beta_1+m_SK_{11}-\tfrac{C_S}S\kappa f, \tag{5.3}$$
$$k\,e_1e_1L+e_2e_2L+k\,e_1e_1p-e_2e_2p=\mathcal R:=K_q+\kappa_1^2+\kappa_2^2-e_1(k)(L_1+p_1)-e_1(\beta_1)-e_1(m_SK_{11})+e_1\big(\tfrac{C_S}S\kappa f\big), \tag{5.4}$$
$$e_1e_1\bar\rho+C_S^2\,e_2e_2\bar\rho=(\tau^2L_1+\kappa_2)\bar\rho_1+C_S^2(\kappa_1-\tau^2L_2)\bar\rho_2, \tag{5.5}$$
with $K_q$ the Gauss curvature of $q$.

*Proof.* $e_2f=0$ and $e_1f=S/N$. Evaluating $[e_1,e_2]=-\kappa_1e_1+\kappa_2e_2$ on $f$ gives $-e_2(S/N)=-\kappa_1S/N$, i.e. the first formula in (5.3). Moreover $f_{22}=-\kappa_2f_1$, $f_{33}=\beta_1f_1$, $f_{11}=(L_1-p_1)f_1$; inserting this into (3.5) gives the second. The Gauss equation for the frame is $e_1(\kappa_2)+e_2(\kappa_1)=K_q+\kappa_1^2+\kappa_2^2$; inserting (5.3) gives (5.4). Finally $\bar\rho$ is $\bar q$-harmonic iff $\mathrm{div}_q\big(\frac{\bar\rho_1}{C_S}e_1+C_S\bar\rho_2e_2\big)=0$; with $\mathrm{div}e_1=-\kappa_2$, $\mathrm{div}e_2=-\kappa_1$, $e_i(C_S)=C_S\tau^2L_i$ this is (5.5). $\square$ (Numerical check on random jets with 60 digits: `code/check_jets.py`.)

### 5.4 Gradient bound
**Proposition 5.1.** For all fixed points of $\mathcal T_\sigma$, $\sigma\in[0,1]$: $S\le C_*$ in $B_R$.

*Proof.* Let
$$w=\log N+\Theta(L),\qquad \Theta=\frac a2\log\Big(1+\frac{(c+1)S^2}{2c}\Big),\qquad \Theta'(L)=\frac{(c-1)S^2}{2c+(c+1)S^2}=\frac{kC_S^2-1}{kC_S^2+1}. \tag{5.6}$$
$w$ is smooth, $0\le\Theta'<a$, $\Theta'=a+O(S^{-2})$, $0\le\Theta''(L)=O(S^{-2})$, and
$$1+\Theta'=(1-\Theta')\,kC_S^2,\qquad 1\le kC_S^2\le c . \tag{5.7}$$
Let $x_0$ be a maximum point of $w$ on $\overline{B_R}$. I show that $S(x_0)\le C_*$. Since $\delta\le N\le3\mathcal M$ and $\Theta\to\infty$ as $S\to\infty$, this bounds $S$ everywhere. Suppose that $S(x_0)$ is large.

**Case A: $x_0\in\Sigma$.** $\partial_\nu f=-|\nabla f|<0$, so $e_1=-\nu$. On $\Sigma$ we have $f_{22}+f_{33}=H_\Sigma\partial_\nu f=-H_\Sigma f_1$ and $K_{11}=K^\varepsilon(\nu,\nu)=-\mathrm{tr}_\Sigma K^\varepsilon$, so (3.5) gives, also on the axis,
$$k(L_1+p_1)=H_\Sigma+m_S\,\mathrm{tr}_\Sigma K^\varepsilon+\tfrac{C_S}S\kappa T_\sigma\le\theta_+^\varepsilon+\kappa T+C_*S^{-2}\le-\tfrac{\varepsilon_1}2+C_*S^{-2} . \tag{5.8}$$
So $L_1+p_1\le-\frac{\varepsilon_1}{4k}$ if $S$ is large. Furthermore $p_1=\mathsf w(\mathsf g(\log\bar\rho)_1-\mathsf g\beta_1-\lambda_1')$, where $\lambda_1'=e_1(\lambda)$. The conormal derivative of $\bar\rho$ vanishes on $\Sigma$, and since $\Sigma$ is a level set of $f$ the $\bar q$-normal of $\Sigma$ is proportional to $\nu$; so $\bar\rho_1=0$. Where $\mathsf w>0$ we have $b>e^{-2j_a}$, hence $|p_1|\le C_*$. Therefore $e_1(w)=\Theta'(L_1+p_1)+(1-\Theta')p_1<0$ for $S$ large: $w$ increases in the direction $\nu=-e_1$ into the domain. Contradiction.

**Case B: $x_0\in\partial B_R$.** Again $e_1=-\nu$ ($f=0\le f$ inside; $\nu$ points outward now), $N=\delta$ nearby, and (3.5) gives $kL_1=H_R+m_S\mathrm{tr}_{\partial B_R}K>0$ by 1.5(b), because $0\le m_S=\frac{SC_S}{c+S^2}\le1$. So $e_1(w)=\Theta'L_1>0$ and $w$ increases into the domain. Contradiction.

**Case C: $x_0$ interior, $b(x_0)<e^{-2j_a}$ (or on the axis).** Then $N=\delta$ near $x_0$, and $|\nabla f|$ has a maximum at $x_0$. I use normal coordinates of $(M,g)$ and the frame $e_1=\nabla f/|\nabla f|$ (any completion). At $x_0$, $f_{1i}=0$ for all $i$, so $e_1(S)=0$ and $\nabla_{e_1}e_1=0$. Differentiating (3.5), written as $a^{ij}f_{ij}=\frac{C_S}\delta(\kappa f-(1-k)K_{11})$ with $a^{ij}=g^{ij}-(1-k)e_1^ie_1^j$, in the direction $e_1$, one gets $a^{ij}f_{ij;1}=\frac{C_S}\delta(\kappa f_1-(1-k)(\nabla_{e_1}K^\varepsilon)_{11})$. So
$$0\ge a^{ij}\nabla^2_{ij}\tfrac12|\nabla f|^2\ge f_1a^{ij}f_{1;ij}\ge f_1\tfrac{C_S}\delta\big(\kappa f_1-|\nabla K^\varepsilon|\big)-C|\mathrm{Riem}|f_1^2 .$$
As $S=\delta f_1\le C_S$, this gives $\kappa f_1\le|\nabla K^\varepsilon|+C|\mathrm{Riem}|$, i.e. $S(x_0)\le C_*$.

**Case D: $x_0$ interior, $b(x_0)\ge e^{-2j_a}$.** All background quantities ($q$, $\beta$, $K^\varepsilon$, $\lambda$ and their derivatives) are $O_*(1)$ near $x_0$. At $x_0$ we have $w_1=w_2=0$, i.e. $p_i=-\Theta'L_i$, and $e_ie_iw=\nabla^2w(e_i,e_i)\le0$, so
$$\mathcal D(w):=k\,e_1e_1w+e_2e_2w\le0 .$$
I show that $\mathcal D(w)>0$ if $S(x_0)$ is large. Let $\mathcal O_*$ denote any term with $|\mathcal O_*|\le C_*(1+|L_2|+k|L_1|)+\epsilon(S)(L_2^2+kL_1^2)$. By (5.4) and (5.7),
$$\mathcal D(w)=(1-\Theta')\,k\,\big(e_1e_1p+C_S^2\,e_2e_2p\big)+\Theta'\mathcal R+\Theta''(kL_1^2+L_2^2). \tag{5.9}$$

*The term $\Theta'\mathcal R$.* By (5.3), $\kappa_1=(1+\Theta')L_2$ and $\kappa_2=(1-\Theta')kL_1+O_*(1)$. Further $e_1(k)=-2k(1-k)L_1$; $e_1(\beta_1)=\nabla^2\beta(e_1,e_1)+\kappa_1\beta_2=\mathcal O_*$; $e_1(K_{11})=(\nabla_{e_1}K)_{11}+2\kappa_1K_{12}=\mathcal O_*$, $e_1(m_S)=O(S^{-2})L_1=\mathcal O_*$; and $e_1(\frac{C_S}S\kappa f)=\kappa\frac{C_S}N-\frac{\kappa f}{SC_S}L_1=\kappa\frac{C_S}N+\mathcal O_*$. Dropping $\kappa_2^2\geq 0$,
$$\Theta'\mathcal R\ \ge\ \Theta'(1+\Theta')^2L_2^2+2\Theta'(1-\Theta')(1-k)\,kL_1^2+\Theta'\kappa\frac{C_S}N+\mathcal O_* . \tag{5.10}$$

*The term with $p$.* Regard $\mathcal G$ in (4.3) as a function of $(\bar\rho,x)$, denote derivatives with respect to the explicit $x$-dependence (at fixed $\bar\rho$) by $\partial_i$, and let $\Phi=(N/\delta)^\gamma=1+\varpi(\mathcal G-1)$, $\gamma p=\log\Phi$. Then $\gamma e_ie_ip=\Phi^{-1}e_ie_i\Phi-\gamma^2p_i^2$, $e_ie_i\Phi\ge\varpi'e_ie_i\mathcal G$ since $\varpi''\ge0$, and
$$e_ie_i\mathcal G=\mathcal G_{\bar\rho\bar\rho}\bar\rho_i^2+2(\partial_i\mathcal G_{\bar\rho})\bar\rho_i+\mathcal G_{\bar\rho}\,e_ie_i\bar\rho+\partial_i\partial_i\mathcal G,\qquad\mathcal G_{\bar\rho\bar\rho}\ge0 .$$
From $\mathcal G=\delta^{-\gamma}e^{-\gamma\lambda}G_\gamma(\bar\rho/b)$: $\partial_i\mathcal G=-\gamma(\lambda_i+\mathsf g\beta_i)\,\mathcal G$; $\partial_i\mathcal G_{\bar\rho}=-\big(\gamma\lambda_i+\beta_i+\frac{YG''_\gamma}{G'_\gamma}\beta_i\big)\mathcal G_{\bar\rho}$ with $0\le YG''_\gamma/G'_\gamma\le\gamma-1$; and $\partial_i\partial_i\mathcal G=O_*(1+|\kappa_i|)\,\mathcal G$ (second derivatives $e_ie_i\lambda=\nabla^2\lambda(e_i,e_i)+(\nabla_{e_i}e_i)\lambda$, same for $\beta$). Since $\varpi'\mathcal G/\Phi=\mathsf w\in[0,2]$ and $\varpi'e_i(\mathcal G)/\Phi=\gamma p_i$, also
$$\frac{\varpi'\mathcal G_{\bar\rho}\bar\rho_i}{\gamma\Phi}=p_i-\frac{\varpi'\partial_i\mathcal G}{\gamma\Phi}=p_i+O_*(1), \tag{5.11}$$
and therefore
$$e_ie_ip\ \ge\ \frac{\varpi'\mathcal G_{\bar\rho}}{\gamma\Phi}e_ie_i\bar\rho-\gamma p_i^2-C_*(1+|p_i|+|\kappa_i|).$$
Now insert (5.5) and (5.11). With $C_S^2(\kappa_1-\tau^2L_2)=L_2-C_S^2p_2$,
$$e_1e_1p+C_S^2e_2e_2p\ \ge\ (\tau^2L_1+\kappa_2)p_1+(L_2-C_S^2p_2)p_2-\gamma p_1^2-\gamma C_S^2p_2^2-C_*\big(1+|L_1|+|\kappa_2|+C_S^2(1+|L_2|+|\kappa_2|)\big).$$
Multiply by $(1-\Theta')k$ and use $kC_S^2\le c$, $\kappa_2=O_*(1+k|L_1|)$, $p_i=-\Theta'L_i$, (5.7):
$$(1-\Theta')k(e_1e_1p+C_S^2e_2e_2p)\ \ge\ -(1+\Theta')(1+\gamma)\Theta'^2L_2^2-(1-\Theta')\Theta'(\tau^2+\gamma\Theta')\,kL_1^2+\mathcal O_* . \tag{5.12}$$
(The terms $k\kappa_2p_1$ and $kL_2p_2$ are $\mathcal O_*$ because $k=\epsilon(S)$.)

*Sum.* Adding (5.10) and (5.12) and using $\Theta''\ge0$,
$$\mathcal D(w)\ \ge\ \Theta'(1+\Theta')(1-\gamma\Theta')L_2^2+\Theta'(1-\Theta')\big(2(1-k)-\tau^2-\gamma\Theta'\big)kL_1^2+\Theta'\kappa\frac{C_S}N+\mathcal O_* .$$
As $S\to\infty$ the two coefficients tend to $a(1+a)(1-\gamma a)\ge\frac a2$ and $a(1-a)(1-\gamma a)\ge\frac a4$ by (5.1). The linear terms in $\mathcal O_*$ are absorbed ($k|L_1|\le\epsilon kL_1^2+k/\epsilon$), and $N\le3\mathcal M$, so for $S\ge C_*$
$$\mathcal D(w)\ \ge\ \frac{a\kappa}{6\mathcal M}\,S-C_*,$$
which is positive if $S(x_0)$ is large. Contradiction. $\square$

(The quadratic form was checked by computer algebra, `code/check_maxprinciple.py`; the full inequality including the coupling was checked on random jets, `code/check_gradient.py`.)

### 5.5 Higher regularity
Near the axis ($b<e^{-2j_a}$) and for $r>R/4$ we have $N=\delta$, and (3.5) is a quasilinear elliptic equation for $f$ alone on a smooth 3-manifold with smooth boundary, uniformly elliptic by Proposition 5.1. The standard theory (Hölder estimate for the gradient, then Schauder estimates) gives bounds in $C^{2,\alpha}$.

On $\{b\ge\frac14e^{-2j_a},r\le\frac34R\}$, a neighbourhood of $D_a$ (recall that $N=\delta$ outside $D_a$), the problem is two-dimensional. By Proposition 5.1 the equation $\mathrm{div}_q(C_S\bar q^{-1}d\bar\rho)=0$ is uniformly elliptic with bounded measurable coefficients. De Giorgi–Nash–Moser and Meyers' theorem (interior and at the Neumann boundary $\Sigma$) bound $\bar\rho$ in $C^{0,\alpha}$ and $\nabla\bar\rho$ in $L^{2+\epsilon}$; hence $N\in C^{0,\alpha}$ and $\nabla\log N\in L^{2+\epsilon}$ with bounds. (3.5) then is a linear non-divergence equation in two variables with bounded measurable, uniformly elliptic coefficients and right-hand side in $L^{2+\epsilon}$; the $W^{2,p}$-theory in two dimensions for $p$ near $2$ bounds $f$ in $W^{2,2+\epsilon'}\subset C^{1,\alpha'}$, up to $\Sigma$. [For a symmetric positive $2\times2$ matrix $\mathbf a$ and $t=\mathrm{tr}\,\mathbf a/|\mathbf a|^2$ one has $|I-t\mathbf a|^2=1-2\det\mathbf a/|\mathbf a|^2\le\theta<1$. So $\Delta u=t\,\mathbf a\cdot D^2u+(I-t\mathbf a)\cdot D^2u$ and $\|D^2u\|_{L^2}\le\|\Delta u\|_{L^2}$ for $u\in C_c^\infty(\mathbb R^2)$ give an $L^2$ bound for $D^2u$ in terms of $\mathbf a\cdot D^2u$; since the norm of $\Delta u\mapsto D^2u$ on $L^p$ is continuous in $p$, the same holds for $p$ slightly larger than $2$. In the coordinates $(\log r,\theta)$ the curve $\Sigma$ is a straight line; odd reflection of $f-T_\sigma$, and even reflection of $\bar\rho$, reduce the estimates at $\Sigma$ to interior estimates.] So the coefficients of the $\bar\rho$-equation are in $C^{0,\alpha'}$, $\bar\rho$ is bounded in $C^{1,\alpha'}$, and by Schauder theory for (3.5) $f$ is bounded in $C^{2,\alpha'}$.

So all fixed points satisfy $\|f\|_{C^2}+\|Y\|_{C^1(D_a)}+|\mathcal E'|\le C_*$ uniformly in $\sigma$. With 5.1 this proves Theorem 4.1. $\square$

## 6. Estimates that are uniform in the parameters

$(f,\bar\rho)$ is now a solution given by Theorem 4.1. $C$ depends only on the data (including $m$); other dependence is indicated. Recall $c\in(1,\frac{11}{10}]$, $1\le W\le C_S\le\sqrt c\,W$, and note the elementary inequalities
$$\min(1,S^2)\,C_S\le\frac{2S^2}W,\qquad C_S\le2+\frac{2S^2}W,\qquad \frac{S^2}{c+S^2}\cdot\frac{C_S}W\le\min\Big(\frac{S^2}W,\ 1.1\min(1,S^2)\Big),\qquad \frac SW\le1.1\min(1,S). \tag{6.1}$$
Let
$$\mathcal A_{ax}=\int\mathsf w^2|\nabla\lambda_{ax}|^2dx,\qquad \mathcal A_r=\int\min(1,S^2)\,\mathsf w^2|\nabla\lambda_r|^2dx .$$

### 6.1 First consequence of the mass inequality
By (4.4) and $(x+y)^2\le\frac32x^2+3y^2$, $|\nabla\Xi|^2\le\frac32|\nabla U|^2+6\mathsf w^2(|\nabla\lambda_{ax}|^2+|\nabla\lambda_r|^2)$. In (3.7) $2\ell(S)\cdot\frac32\le\frac{3c}4<1$ and $\ell(S)\le\frac38\min(1,S^2)$. Also $2\oint_\Sigma e^UH^+dA=4\pi\oint\bar\rho H^+d\mathrm l\le C\varrho$. Hence
$$\mathcal E+\int\Big[\frac{2|\omega|^2}{b^4}+\frac{2(|d\chi|^2+|d\psi|^2)}{b^2}\Big]dx\ \le\ 16\pi m+5\mathcal A_{ax}+5\mathcal A_r+C\varrho+\mathrm{err}_R+\mathrm{err}_{\varepsilon_1} . \tag{6.2}$$

### 6.2 Cut-off near the axis
**Lemma 6.1.** $\mathcal A_{ax}\le C\big(\frac{\lambda_1}{j_a}\big)^2(j_aR+\mathcal E)$.

*Proof.* Let $\Omega_a=\{\mathsf w>0,\ e^{-2j_a}\le b\le e^{-j_a}\}$. There $|\nabla\lambda_{ax}|\le\frac{2\lambda_1}{j_a}|\nabla\beta|$, $\beta=\log\bar\rho-U$, so $\mathsf w^2|\nabla\lambda_{ax}|^2\le32\frac{\lambda_1^2}{j_a^2}(\bar\rho^{-2}+|\nabla U|^2)$ in flat norms, and I have to bound $\int_{\Omega_a}\bar\rho^{-2}dx=2\pi\int d\bar z\int_{\Omega_a(\bar z)}\frac{d\bar\rho}{\bar\rho}$. By (N4) and Lemma 2.2 $|\bar z|\le8R$ on $\Omega_a$. Fix $\bar z\neq0$ and use $t=\log\bar\rho$ on the line. If $t_1<t_2$ are two points of $\Omega_a(\bar z)$, then
$$t_2-t_1=\beta(t_2)-\beta(t_1)+U(t_2)-U(t_1)\le j_a+(t_2-t_1)^{1/2}\mathcal E_{\bar z}^{1/2},\qquad\mathcal E_{\bar z}=\int(\partial_tU)^2dt=\int\bar\rho\,|\partial_{\bar\rho}U|^2d\bar\rho ,$$
so $t_2-t_1\le2j_a+\mathcal E_{\bar z}$. Integrating over $|\bar z|\le8R$ and using $2\pi\int\mathcal E_{\bar z}d\bar z\le\mathcal E$ gives the claim. $\square$

### 6.3 Weighted energy of $f$
**Lemma 6.2.** Let $\zeta\ge0$ be a Lipschitz axisymmetric function on $M$, and $\zeta_1=e_1(\zeta)$. There is $R_*=R_*(T,\mathcal M,\delta,\varepsilon_2)$ such that for $R_3\ge R_*$:

(i) if $\mathrm{supp}\zeta\subset\{r\ge R_*\}$, then $\displaystyle\int\zeta^2\frac{YS^2}WdV\le CT^2\mathcal M^2\Big(\mathcal E+\mathcal A_{ax}+\int\zeta_1^2\frac Y{C_S}dV\Big)$;

(ii) $\displaystyle\int_{\mathrm{supp}\chi_\Sigma}YC_S\,dV\le C(R,T,\mathcal M)(1+\mathcal E+\mathcal A_{ax})$, with a constant independent of $\varepsilon_1$.

*Proof.* Multiply (3.6) by $\zeta^2fYN$ and integrate. Since $N\nabla f=Se_1$, $f=T$ on $\Sigma$ and $f=0$ on $\partial B_R$,
$$\int\zeta^2\frac{YS^2}W=\oint_\Sigma\zeta^2TYN\frac SW-\int\zeta^2fYN\frac SW\big(U_1+(1-k)n_1\big)-2\int\zeta\zeta_1fYN\frac SW-\int\zeta^2fYN\frac{C_S}W\big(\kappa f-(1-k)K^\varepsilon_{11}\big). \tag{6.3}$$
Let $\mathcal J$ be the left-hand side. Use $fN\le3T\mathcal M$ and drop the term with $\kappa f^2$.
By Cauchy–Schwarz and $1/W\le\sqrt c/C_S$, the $U_1$-term is $\le\frac18\mathcal J+CT^2\mathcal M^2\int\zeta^2\frac{YU_1^2}{C_S}dV$, and $\int\frac{YU_1^2}{C_S}dV\le\mathcal E$ by (2.7). By (4.4) $|n_1|\le2|U_1|+\mathsf w|e_1\lambda_{ax}|+\mathsf w|e_1\lambda_r|$; the first two parts give $\frac14\mathcal J+CT^2\mathcal M^2(\mathcal E+\mathcal A_{ax})$ in the same way. For the third part, $(1-k)S\le S^2$ and $|e_1\lambda_r|\le C\lambda_1\varepsilon_2/R_3$, so it is $\le CT\mathcal M\lambda_1\varepsilon_2R_3^{-1}\mathcal J\le\frac18\mathcal J$. The $\zeta_1$-term is $\le\frac18\mathcal J+CT^2\mathcal M^2\int\zeta_1^2\frac Y{C_S}$. By (6.1) the $K$-term is $\le3T\mathcal M\sup_{\mathrm{supp}\zeta}|K^\varepsilon|\,\mathcal J$, which is $\le\frac18\mathcal J$ if $\mathrm{supp}\zeta\subset\{r\ge R_*\}$. In (i) the boundary term vanishes. This proves (i).

(ii) Take $\zeta=1$ on a ball $B_{r_1}\supset\mathrm{supp}\chi_\Sigma$ and $\zeta=0$ outside $B_{2r_1}$, $2r_1<R_3$ (so $\lambda_r=0$ there). The boundary term is $\le CT\mathcal M\oint_\Sigma Y\,dA\le CT\mathcal M\varrho\le CT\mathcal MR$; the $K$-term is now $\le CT\mathcal M\int_{B_{2r_1}}Y\,dV$; and $\int_{B_{2r_1}}Y\,dV=2\pi\int\bar\rho\,dA_q\le CR$. With $C_S\le2+2S^2/W$ this gives (ii). $\square$

**Corollary.** Apply (i) with $\zeta=\zeta(r)$, $\zeta=1$ for $r\ge R_3$, $\zeta=0$ for $r\le R_3/2$ (let $R_3\ge2R_*$). Since $\int_{\{R_3/2\le r\le R_3\}}Y\,dV=2\pi\int\bar\rho\,dA_q\le CRR_3^2$ and $R=4e^{1/\varepsilon_2}R_3$, (6.1) and $|\nabla\lambda_r|\le C\lambda_1\varepsilon_2/r$ give
$$\mathcal A_r\le C\Big(\frac{\lambda_1\varepsilon_2}{R_3}\Big)^2\int_{r\ge R_3}\frac{YS^2}WdV\le C\Big(\frac{\lambda_1\varepsilon_2T\mathcal M}{R_3}\Big)^2\big(\mathcal E+\mathcal A_{ax}+e^{1/\varepsilon_2}R_3\big). \tag{6.4}$$

### 6.4 The volume of $\{f>t\}$
**Lemma 6.3.** Assume $\mathcal A_{ax}\le1$. There are $\varepsilon_2^0,A_0,t_*,\Phi_0$, depending only on the data and on $\delta,\mathcal M$, such that for $\varepsilon_2\le\varepsilon_2^0$ and almost all $t\in(t_*,T)$
$$|\{f>t\}|\le A_0,\qquad \Phi(t):=\int_{\{f=t\}}\frac SW\,dA\le\Phi_0 .$$
In particular the constants do not depend on $T,R_3,j_a,\gamma,\varepsilon_1$.

*Proof.* For $0<t<T$ let $A(t)=|\{f>t\}|$ and $\hat y(t)=\int_{\{f>t\}}\min(1,S^2)dV\le A(t)$.

*(i) Flux.* Let $t$ be a regular value. Integrate (3.6) over $\{f>t\}$, a set that contains a collar of $\Sigma$ and stays away from $\partial B_R$. As $S/W\le\sqrt c$ and $\kappa f\ge0$,
$$\Phi(t)\le\sqrt c\,|\Sigma|+\int_{\{f>t\}}\Big[(1-k)\frac{C_S}W|K^\varepsilon|+k\frac SW|n_1|\Big]dV .$$
By (6.1) the $K$-term is $\le C\|K^\varepsilon\|_{L^2}\hat y^{1/2}\le C\hat y^{1/2}$. In the last term $|n_1|\le2\,\mathbf 1_{\{\mathsf w>0\}}|U_1|+\mathsf w|e_1\lambda_{ax}|+\mathsf w|e_1\lambda_r|$. Since $k^2\le k\leq c/C_S$, and $Y>\delta$ where $\mathsf w>0$,
$$\int_{\{f>t\}}k\frac SW2\,\mathbf 1_{\{\mathsf w>0\}}|U_1|\,dV\le C\hat y^{1/2}\Big(\int_{\{\mathsf w>0\}}\frac{Y}{\delta}\frac{U_1^2}{C_S}dV\Big)^{1/2}\le C\hat y^{1/2}\Big(\frac{\mathcal E'}\delta\Big)^{1/2},$$
and $\mathsf w>0$ occurs only if $\mathcal E'<2\mathcal E_1$, by (N4). The $\lambda_{ax}$-term is $\le C\hat y^{1/2}(\mathcal A_{ax}/\delta)^{1/2}$. The $\lambda_r$-term is $\le C\lambda_1\varepsilon_2\hat y^{1/2}\big(\int_{\{f>t\}}r^{-2}dV\big)^{1/2}\le C\lambda_1\varepsilon_2\hat y^{1/2}A^{1/6}$ by 1.5(d). Altogether
$$\Phi\le C_1+C_2\hat y^{1/2}+\theta_1A^{1/6}\hat y^{1/2},\qquad C_2=C_2(\delta),\quad\theta_1=C_3\lambda_1\varepsilon_2 . \tag{6.5}$$

*(ii) Isoperimetric inequality.* The boundary of $\{f>t\}$ inside $M$ is $\{f=t\}$. On $\{S\ge1\}$ we have $1\le\sqrt2\,S/W$, on $\{S<1\}$ $S\le\sqrt2\,S/W$, and $-A'(t)\ge\int_{\{f=t\}}|\nabla f|^{-1}dA\ge\delta\int_{\{f=t\}}S^{-1}dA$ for a.e. $t$. So by 1.5(c) and Cauchy–Schwarz on $\{S<1\}$
$$c_IA^{2/3}\le\int_{\{f=t\}}dA\le\sqrt2\,\Phi+\Big(\frac{\sqrt2}\delta\,\Phi\cdot(-A')\Big)^{1/2}. \tag{6.6}$$

*(iii)* By the coarea formula $\hat y$ is absolutely continuous ($S=0$ a.e. on level sets of positive measure) and
$$-\hat y'(t)=\int_{\{f=t\}}\min(1,S^2)\frac NS\,dA\le3\mathcal M\int_{\{f=t\}}\min(S^{-1},S)\,dA\le3\sqrt2\,\mathcal M\,\Phi(t). \tag{6.7}$$

*(iv) Differential inequalities.* Let $A_0\ge1$ be a constant to be chosen, assume that $A(t)>A_0$ for some $t$, and let $t_1=\sup\{t:A(t)>A_0\}$. $\hat y(t_1)\le A_0$, since $\hat y\le A\le A_0$ for $t>t_1$ and $\hat y$ is continuous. *Claim:* $\hat y\le2A_0^{5/6}A^{1/6}$ on $(0,t_1)$. Consider an interval $(t_2,t_1)$ on which this holds. By (6.5), as $A\ge A_0$,
$$\sqrt2\,\Phi\le\sqrt2C_1+2C_2A^{1/2}+2\theta_1A^{2/3}\le\tfrac12c_IA^{2/3},$$
if $\theta_1\le c_I/8$ and $A_0\ge A_0(C_1,C_2,c_I)$. Then (6.6) gives
$$-A'\ge\frac{\delta c_I^2}{4\sqrt2}\,\frac{A^{4/3}}\Phi . \tag{6.8}$$
So $\Phi\le\frac{4\sqrt2}{\delta c_I^2}\Phi^2A^{-4/3}(-A')$ and by (6.7), with $\Phi^2\le3C_1^2+6C_2^2A_0^{5/6}A^{1/6}+6\theta_1^2A_0^{5/6}A^{1/2}$,
$$\hat y(t)\le A_0+\frac{24\mathcal M}{\delta c_I^2}\int_{A_0}^{A(t)}\Big[3C_1^2a^{-4/3}+6C_2^2A_0^{5/6}a^{-7/6}+6\theta_1^2A_0^{5/6}a^{-5/6}\Big]da$$
$$\le A_0+\frac{24\mathcal M}{\delta c_I^2}\Big[9C_1^2A_0^{-1/3}+36C_2^2A_0^{2/3}+36\,\theta_1^2A_0^{5/6}A(t)^{1/6}\Big].$$
(For monotone $A$, $\int g(A)(-A')dt\le\int g(a)da$ for $g\ge0$.) Choose first $\varepsilon_2^0$, i.e. $\theta_1$, so small that $\frac{24\mathcal M}{\delta c_I^2}36\,\theta_1^2\le\frac14$, then $A_0$ so large that the first two terms in the bracket contribute at most $\frac14A_0$. Then $\hat y(t)\le\frac32A_0^{5/6}A(t)^{1/6}$ on $(t_2,t_1)$. As $\hat y$ is continuous and $A$ is nonincreasing in $t$, the claim continues to hold below $t_2$; so it holds on $(0,t_1)$.

*(v)* Now (6.5) gives $\Phi\le C_4A^{1/4}$ on $(0,t_1)$ with $C_4=C_4(\text{data},\delta,\mathcal M)$, and (6.8) becomes $-A'\ge c_5A^{13/12}$, i.e. $\frac d{dt}A^{-1/12}\ge\frac{c_5}{12}$ a.e. on $(0,t_1)$. $A^{-1/12}$ is nondecreasing and between $0$ and $A_0^{-1/12}$ there. Hence $t_1\le12A_0^{-1/12}/c_5=:t_*$. So $A(t)\le A_0$ for $t>t_*$, and then $\hat y\le A_0$ and $\Phi\le C_1+C_2A_0^{1/2}+\theta_1A_0^{2/3}=:\Phi_0$ by (6.5). $\square$

### 6.5 The slit closes
**Lemma 6.4.** If $\mathcal A_{ax}\le1$, $\varepsilon_2\le\varepsilon_2^0$, $T>t_*$, then $\displaystyle 8\varrho\le\frac{\mathcal M\Phi_0}{\delta(T-t_*)}+\frac{4\mathcal E}{(\log\mathcal M)^2}$.

*Proof.* The Newtonian capacity of a disc of radius $\varrho$ gives $\int|\nabla u|^2dx\ge8\varrho$ for all functions $u$ on $\mathbb R^3\setminus D$ with square integrable gradient that are continuous up to $D$, equal to $1$ on both sides of $D$, and equal to $0$ near infinity. Take
$$u=\max\Big\{\frac{(f-t_*)^+}{T-t_*},\ \min\Big(1,\big(\tfrac{2U}{\log\mathcal M}-1\big)^+\Big)\Big\}.$$
$f=T$ on $\Sigma$, $f=0$ outside $B_R$, and $U\to0$ at infinity, so $u$ is admissible. Where $U\ge\log\mathcal M$, $u=1$. So
$$\int|\nabla u|^2dx\le\frac1{(T-t_*)^2}\int_{\{f>t_*,Y\le\mathcal M\}}|\nabla f|^2dx+\frac4{(\log\mathcal M)^2}\mathcal E .$$
By (2.7) and the coarea formula, with $f_1=S/N\le S/\delta$ and $S/C_S\le S/W$,
$$\int_{\{f>t_*,Y\le\mathcal M\}}|\nabla f|^2dx=\int_{\{f>t_*,Y\le\mathcal M\}}\frac{Yf_1^2}{C_S}dV\le\mathcal M\int_{t_*}^T\int_{\{f=t\}}\frac{f_1}{C_S}dA\,dt\le\frac{\mathcal M}\delta\Phi_0(T-t_*).\qquad\square$$

### 6.6 Choice of the parameters
**Proposition 6.5.** For all sufficiently large $n\in\mathbb N$ there are parameters with $\delta_n\to0$, $\mathcal M_n\to\infty$, $j_{a,n}\to\infty$, $\gamma_n\to\infty$, such that for the solutions of Theorem 4.1, as $n\to\infty$ and with $o(1)\to0$:

(a) $\mathcal E\le16\pi m^++3$, $\lambda_E=0$, $\varrho_n\to0$;

(b) $\displaystyle 16\pi m+o(1)\ge\int\Big[2\mathsf a_n|\nabla U_n|^2+\frac{2|\omega|^2}{b^4}+\frac{2(|d\chi|^2+|d\psi|^2)}{b^2}\Big]dx,\qquad \mathsf a_n=1-\ell(S)\big(1+\tfrac1n\big)(1-\mathsf w\mathsf g)^2\in[\tfrac12,1];$

(c) for the function $u_n$ on $M$ with $u_n=1$ for $r\le R_1$, $u_n=0$ for $r\ge R_3$ and $u_n=\log(R_3/r)/\log(R_3/R_1)$ in between,
$$\int_{\{|\bar Z|\le n\}}|\nabla u_n|^2dx\to0,\qquad \int_{\{|\bar Z|\le n,\ u_n<1\}}\Big[\frac{|\omega|^2}{b^4}+\frac{|d\chi|^2+|d\psi|^2}{b^2}\Big]dx\to0 .$$

*Proof.* The parameters are chosen in the following order; each line may use everything above it.

| Parameter | Condition | Used for |
|---|---|---|
| $\delta_n=1/n$, $\mathcal M_n=e^n$ ($n\ge n_0$) | | range in which $N\approx Y$ |
| $\varepsilon_2$ | $\le\varepsilon_2^0(\delta_n,\mathcal M_n)$ and $\le1/n$ | Lemma 6.3 |
| $T$ | $\mathcal M\Phi_0/(\delta(T-t_*))\le\mathsf h$ | Lemma 6.4 |
| $R_1$, then $R_3$; $R=4R_3e^{1/\varepsilon_2}$ | given below | (6.4), $\mathrm{err}_R$, part (c) |
| $j_a$ | large | $\mathcal A_{ax}\le\mathsf h$ |
| $\gamma$, $c=1+1/\gamma$ | $\ge\max(n,10,\gamma_0)$ | Theorem 4.1, (N5) |
| $\varepsilon_1$, $\kappa=\varepsilon_1/2T$ | small | $\mathrm{err}_{\varepsilon_1}$ |

Here $\mathsf h=\mathsf h_n\le n^{-3}$ is a small number. $\varepsilon_2^0,A_0,\Phi_0,t_*$ from Lemma 6.3 depend only on the data and on $\delta,\mathcal M$. There is no circularity in the choice of $T$: Lemma 6.3 holds only if $\mathcal A_{ax}\le1$, but its constants are fixed before $j_a$ is chosen, and the bound $\mathcal A_{ax}\le\mathsf h$ below is derived without Lemmas 6.3 and 6.4 (it uses only $\varrho\le4R$). Dependences: $T=T(\text{data},\delta,\mathcal M,\mathsf h)$; $R_*=R_*(T,\mathcal M,\delta,\varepsilon_2)$; $R_1,R_3,R$ depend on $R_*,T,\mathcal M,\varepsilon_2,n,\mathsf h$; $j_a$ on $R,\lambda_1,\mathsf h$; $\gamma_0$ on $\mathcal M,\delta,R,j_a$; $\varepsilon_1$ on $R,T,\mathcal M,\mathsf h$; $\kappa$ on $\varepsilon_1,T$.

*$R_1,R_3$:* For $L\ge1$ and $R'\ge2R_*(T,\mathcal M,\delta,\varepsilon_2)$, $R_3\geq R_*$,
$$\int_{\{R'\le r\le2R',|\bar Z|\le L\}}YC_S\,dV\le C_{10}R'^2,\qquad C_{10}=C\big(L+T^2\mathcal M^2(\mathcal E+\mathcal A_{ax}+L)\big). \tag{6.9}$$
Indeed $\bar\rho\le L$ on this set, so $\int Y\,dV=2\pi\int\bar\rho\,dA_q\le CLR'^2$. And Lemma 6.2(i) with $\zeta=\zeta'(|\bar Z|)\zeta''(r)$, $\zeta'=1$ on $[0,L]$, $\zeta'=0$ on $[2L,\infty)$, $\zeta''=1$ on $[R',2R']$, $\zeta''=0$ outside $[R'/2,4R']$, gives $\int\zeta^2YS^2/W\,dV\le CT^2\mathcal M^2(\mathcal E+\mathcal A_{ax}+CL)$, since $\int\zeta_1^2\frac Y{C_S}dV\le2\int|\nabla\zeta'|^2dx+\frac C{R'^2}\int_{\{r\le4R',\bar\rho\le2L\}}Y\,dV\le CL$. Now $C_S\le2+2S^2/W$ gives (6.9).
Let $C_{10}^{(n)}$ be the value of $C_{10}$ for $L=n$ and $\mathcal E+\mathcal A_{ax}=16\pi m^++4$. Choose $R_1\ge2R_*$ with $C_{10}^{(n)}R_1^{2-2\vartheta}\le\mathsf h$, then $R_3\ge R_1$ with $\log(R_3/R_1)\ge C_{10}^{(n)}/\mathsf h$, $CR_3^{3-2\vartheta}\le\mathsf h$ (note $R\ge R_3$), and so large that the factor in (6.4) satisfies $C(\lambda_1\varepsilon_2T\mathcal M/R_3)^2(1+e^{1/\varepsilon_2}R_3)\le\mathsf h$.

*$j_a$:* By (6.2), (6.4), Lemma 6.1, Lemma 6.2(ii) and the crude bound $\varrho\le4R$, for small $\mathsf h$, $j_a\geq j_a(R,\lambda_1)$ and $\varepsilon_1\leq\varepsilon_1(R,T,\mathcal M)$ we get $\mathcal E\le16\pi m+\frac12\mathcal E+C(1+R)$, so $\mathcal E\le C(1+R)$. Hence $\mathcal A_{ax}\le C(\lambda_1/j_a)^2(j_aR+R+1)\le\mathsf h$ if $j_a$ is large.

*$\gamma$ and $\varepsilon_1$:* $\gamma\ge\max(n,10,\gamma_0)$, and $\varepsilon_1$ so small that $\mathrm{err}_{\varepsilon_1}\le\mathsf h(1+\mathcal E+\mathcal A_{ax})$, by Lemma 6.2(ii).

Now Lemma 6.4 applies, and (6.2) becomes
$$\mathcal E+\int[\dots]dx\le16\pi m+C\mathsf h(1+\mathcal E)+\frac{C\mathcal E}{n^2},$$
which gives $\mathcal E\le16\pi m^++3$ for $n\ge n_0$. Since $\mathcal E'\le\mathcal E\le\frac12\mathcal E_1$, $\lambda_E=0$. Lemma 6.4 gives $\varrho_n\to0$. This is (a). For (b) use $|\nabla\Xi|^2\le(1+\frac1n)(1-\mathsf w\mathsf g)^2|\nabla U|^2+(1+n)\mathsf w^2|\nabla\lambda|^2$ in (3.7); the last part costs at most $C(1+n)(\mathcal A_{ax}+\mathcal A_r)\le Cn\mathsf h\to0$. For (c), sum (6.9) with $L=n$ over $R'=2^jR_1$:
$$\int_{\{|\bar Z|\le n\}}|\nabla u_n|^2dx\le\frac{C}{\log^2(R_3/R_1)}\sum_{2^jR_1\le R_3}(2^jR_1)^{-2}C_{10}^{(n)}(2^jR_1)^2\le\frac{CC_{10}^{(n)}}{\log(R_3/R_1)}\le C\mathsf h,$$
and since $|\omega|_{\bar q}^2/b^4\le|K|^2$, $|d\chi|_{\bar q}^2/b^2\le|E|^2$, $|d\psi|^2_{\bar q}/b^2\le|B|^2$, the second integral is $\le\sum_jC(2^jR_1)^{-2\vartheta}C_{10}^{(n)}(2^jR_1)^2\le CC_{10}^{(n)}R_1^{2-2\vartheta}\le C\mathsf h$. $\square$

## 7. Passage to the limit

Let $U_n,v_n,\chi_n,\psi_n$ be the functions $U,v,\chi,\psi$ for the solutions of Proposition 6.5, regarded as axisymmetric functions on $\mathbb R^3\setminus D_n$ (coordinates $(\bar\rho,\bar z,\phi)$, now written $(\rho,z,\phi)$; $D_n$ is the disc of radius $\varrho_n\to0$ around $0$). Note that $v,\chi,\psi$ are fixed functions on $M$; only the map $\bar Z$ depends on $n$. In particular $\chi_n=\chi_\pm$ on $\{\rho=0,\pm z>0\}$ for all $n$, and likewise for $v_n,\psi_n$. $\omega_n=dv_n+\chi_nd\psi_n-\psi_nd\chi_n$. $\Pi=\{(\rho,z):\rho>0\}$.

### 7.1 Estimates on arcs
Write $\mathsf r=|x|$ and use on the half circle $\{|x|=\mathsf r\}$ the parameter $s=\log\cot(\theta/2)\in\mathbb R$, so that $\rho=\mathsf r/\cosh s$, $z=\mathsf r\tanh s$, $d\theta=-ds/\cosh s$, and
$$dx=2\pi\,\mathsf r^2\cosh^{-2}\!s\;ds\,d\mathsf r,\qquad |\nabla s|=\cosh s/\mathsf r . \tag{7.1}$$
For a map $\Psi=(U,v,\chi,\psi)$ put $u=U-\log\rho$, $\omega=dv+\chi d\psi-\psi d\chi$ and
$$E_{\mathsf r}(\Psi)=\int_{\mathbb R}\big[U_s^2+e^{4u}\omega(\partial_s)^2+e^{2u}(\chi_s^2+\psi_s^2)\big]ds,\qquad\text{so that}\quad 2\pi\int_{\mathsf r_1}^{\mathsf r_2}E_{\mathsf r}(\Psi)\,d\mathsf r\ \le\ 8\pi I(\Psi;\{\mathsf r_1<|x|<\mathsf r_2\}), \tag{7.2}$$
where $I(\Psi;\cdot)$ is (1.6) restricted to a set. (Keep the angular derivatives only.)

**Lemma 7.1.** Let $\Psi$ be locally absolutely continuous on the arc, $E:=E_{\mathsf r}(\Psi)<\infty$, and $v\to v_+$, $\chi\to\chi_+$, $\psi\to\psi_+$ for $s\to\infty$. Put $\chi^+=\chi-\chi_+$, $\psi^+=\psi-\psi_+$, $v^+=v-v_++\chi_+\psi-\psi_+\chi$, and let $E(s)$ be the part of the integral (7.2) over $(s,\infty)$. Then for $s\ge0$
$$e^{u}|\chi^+|\le2e^{E/2}E(s)^{1/2},\quad e^u|\psi^+|\le2e^{E/2}E(s)^{1/2},\quad e^{2u}|v^+|\le12\,e^{2E}\big(E(s)^{1/2}+E(s)\big),\quad e^{-u(s)}\le2e^{-u(0)-s+E^{1/2}s^{1/2}} .$$
The same holds for $s\le0$ with $v_-,\chi_-,\psi_-$.

*Proof.* Let $s'=s+t$, $t\ge0$. $|U(s')-U(s)|\le E^{1/2}t^{1/2}$ and $-\log\rho(s')+\log\rho(s)=\log\frac{\cosh s'}{\cosh s}\ge t-\log2$. So $e^{u(s)-u(s')}\le q(t):=2e^{-t+E^{1/2}t^{1/2}}$; this is the last assertion (with $s$ replaced by $0$). $\int_0^\infty q^2dt\le4e^E$ and $\int_0^\infty q^4dt\le8e^{2E}$, since $2E^{1/2}t^{1/2}\le t+E$. Now $e^{u(s)}|\chi^+(s)|\le\int q\,e^{u(s')}|\chi_s|ds'\le2e^{E/2}E(s)^{1/2}$. Since $dv^+=\omega-\chi^+d\psi+\psi^+d\chi$,
$$e^{2u(s)}|v^+(s)|\le\int q^2\big[e^{2u}|\omega_s|+e^u|\chi^+|\,e^u|\psi_s|+e^u|\psi^+|\,e^u|\chi_s|\big]ds'\le3e^{E}E(s)^{1/2}+2\cdot2e^{E/2}\cdot3e^{E}E(s).\qquad\square$$

### 7.2 Compactness
By Proposition 6.5(a),(b) the energies are bounded: $\int_{\mathbb R^3\setminus D_n}|\nabla U_n|^2dx\le C$ and $\int(e^{4U_n}|\omega_n|^2\rho^{-4}+e^{2U_n}(|d\chi_n|^2+|d\psi_n|^2)\rho^{-2})dx\le C$.

* *$U_n$.* $U_n\to0$ at infinity; the Sobolev inequality on $\mathbb R^3\setminus B_{\varrho_n}$ (constant independent of $\varrho_n$ by scaling) gives $\|U_n\|_{L^6(\mathbb R^3\setminus B_{\varrho_n})}\le C$. Let $\mathcal K\subset\Pi$ be a compact set; here and below it is enough to consider finite unions of closed rectangles that are connected, and $n$ is always so large that $\mathcal K\cap D_n=\emptyset$ and $\mathcal K\subset\{|x|\le n\}$. $U_n$ is bounded in $H^1(\mathcal K)$, and $\mathcal K$ is two-dimensional, so $\int_Ke^{q|U_n|}\le C(q,\mathcal K)$ for all $q<\infty$ (Moser–Trudinger).
* *Potentials.* For $p<2$, by Hölder's inequality, $\|d\chi_n\|_{L^p(\mathcal K)}\le\|\rho^{-1}e^{U_n}d\chi_n\|_{L^2(\mathcal K)}\|\rho e^{-U_n}\|_{L^{2p/(2-p)}(\mathcal K)}\le C(p,\mathcal K)$, and the same for $d\psi_n$ and $\omega_n$. On the arcs with $E_{\mathsf r}(\Psi_n)\le\Lambda$, whose complement in a bounded range of $\mathsf r$ has measure $\le C/\Lambda$ by (7.2), Lemma 7.1 bounds $\chi_n,\psi_n$ and $v_n$ in terms of $\Lambda$ and $e^{-u_n}=\rho e^{-U_n}$. So $\chi_n,\psi_n$ are bounded in $W^{1,p}(\mathcal K)$ by the Poincaré inequality, hence in $L^q(\mathcal K)$ for all $q<\infty$; then $dv_n=\omega_n-\chi_nd\psi_n+\psi_nd\chi_n$ is bounded in $L^p(\mathcal K)$, $p<2$, and $v_n$ in $W^{1,p}(\mathcal K)$.

After passing to a subsequence there is $\Psi_\infty=(U_\infty,v_\infty,\chi_\infty,\psi_\infty)$ on $\Pi$ with $U_n\rightharpoonup U_\infty$ in $H^1_{loc}(\Pi)$, $v_n,\chi_n,\psi_n\rightharpoonup v_\infty,\chi_\infty,\psi_\infty$ in $W^{1,p}_{loc}(\Pi)$ for all $p<2$, strongly in $L^q_{loc}(\Pi)$ for all $q<\infty$, and almost everywhere. Moreover $e^{\pm qU_n}\to e^{\pm qU_\infty}$ in $L^1_{loc}(\Pi)$ for all $q$, and $\omega_n\rightharpoonup\omega_\infty=dv_\infty+\chi_\infty d\psi_\infty-\psi_\infty d\chi_\infty$ in $L^p_{loc}$ (products of strongly and weakly convergent sequences). Also $\nabla U_\infty\in L^2(\mathbb R^3)$, $U_\infty\in L^6(\mathbb R^3)$, and $U_\infty\in H^1_{loc}(\mathbb R^3)$, since the axis has zero capacity.

### 7.3 Axis values of the limit
**Lemma 7.2.** For almost all $\mathsf r>0$: $E_{\mathsf r}(\Psi_\infty)<\infty$, and on the arc $|x|=\mathsf r$ (for the continuous representatives) $v_\infty\to v_\pm$, $\chi_\infty\to\chi_\pm$, $\psi_\infty\to\psi_\pm$ as $s\to\pm\infty$.

*Proof.* By (7.2) and Fatou's lemma $\liminf_nE_{\mathsf r}(\Psi_n)<\infty$ for a.e. $\mathsf r$, and for a.e. $\mathsf r$ we have $\Psi_n\to\Psi_\infty$ a.e. on the arc. Fix such an $\mathsf r$ and a subsequence (depending on $\mathsf r$) with $E_{\mathsf r}(\Psi_n)\le\Lambda$. $U_n$ is uniformly Hölder continuous in $s$ with exponent $\frac12$ and converges a.e., so it converges locally uniformly; in particular $u_n(0)$ is bounded. Then $\chi_s,\psi_s$ and $v_s$ are bounded in $L^2_{loc}(ds)$, so $\chi_n,\psi_n,v_n$ converge locally uniformly as well. The bounds of Lemma 7.1, with $e^{-u_n(s)}\le Ce^{-|s|+\Lambda^{1/2}|s|^{1/2}}$, are uniform in $n$ and pass to the limit. This gives the axis values. $E_{\mathsf r}(\Psi_\infty)\le\Lambda$ by weak lower semicontinuity. $\square$

### 7.4 The far region is not seen in the limit
**Lemma 7.3.** Let $(J,Q)\ne(0,0)$. For every $L$, the flat volume of $\{|\bar Z|\le L,\ r\ge R_3\}$ tends to $0$ as $n\to\infty$.

*Proof.* Let $u_n$ be the function of Proposition 6.5(c), regarded as a function on $\mathbb R^3\setminus D_n$. $0\le u_n\le1$ and $\int_{\{|x|\le L\}\setminus D_n}|\nabla u_n|^2dx\to0$ for all $L$. So a subsequence converges in $L^2_{loc}(\mathbb R^3)$ to a constant $c_*\in[0,1]$. Suppose $c_*<1$. Then on every compact $\mathcal K\subset\Pi$ the measure of $\{u_n=1\}$ tends to $0$. By Proposition 6.5(c) the energy of $\omega_n,\chi_n,\psi_n$ on $\mathcal K\cap\{u_n<1\}$ tends to $0$, so by Hölder's inequality as in 7.2, for $p<p'<2$,
$$\int_{\mathcal K}|d\chi_n|^p\le o(1)+|\mathcal K\cap\{u_n=1\}|^{1-p/p'}\,\|d\chi_n\|^p_{L^{p'}(\mathcal K)}\to0,$$
and likewise for $\psi_n$, $\omega_n$. Hence $d\chi_\infty=d\psi_\infty=\omega_\infty=0$, so $\chi_\infty,\psi_\infty$ and then $v_\infty$ are constant on $\Pi$. By Lemma 7.2 this gives $\chi_+=\chi_-$, $\psi_+=\psi_-$, $v_+=v_-$, i.e. $Q=J=0$. Contradiction. So $c_*=1$ for every subsequence, and $|\{u_n=0\}\cap\{|x|\le L\}|\to0$. $\square$

### 7.5 Lower semicontinuity
**Proposition 7.4.** If $(J,Q)\neq(0,0)$, then $m\ge I(\Psi_\infty)$. If $(J,Q)=(0,0)$, then $m\ge0$.

*Proof.* The second statement follows from Proposition 6.5(b), since the integrand is $\ge0$. For the first let $\mathcal K\subset\Pi$ be compact.

*The weights $\mathsf a_n\to1$ in measure on $\mathcal K$.* By (N5) and $\ell\le1$, $1-\mathsf a_n\le2\cdot4^{-\gamma_n}$ on the set where $2\delta_n\le Y_n\le\mathcal M_n$ and $\lambda_{ax}=\lambda_r=0$ ($\lambda_E=0$ by Proposition 6.5(a)). The measure of the complement tends to $0$: where $Y_n<2\delta_n$ or $Y_n>\mathcal M_n$ we have $|U_n|\geq\min(\log\frac n2,n)$, and $U_n$ is bounded in $L^2(\mathcal K)$; where $\lambda_{ax}>0$ we have $\rho e^{-U_n}=b<e^{-j_a}$, so $U_n>j_a+\log\rho$, which again happens on small sets only; and $\lambda_r>0$ only where $r>R_3$, see Lemma 7.3.

Since $\mathsf a_n$ is bounded, $\sqrt{\mathsf a_n}X\to X$ in $L^2(\mathcal K)$ for all $X\in L^2(\mathcal K)$, so $\sqrt{\mathsf a_n}\,\nabla U_n\rightharpoonup\nabla U_\infty$ weakly in $L^2(\mathcal K)$. Further $\rho^{-2}e^{2U_n}\omega_n$ is bounded in $L^2(\mathcal K)$ and converges weakly in $L^{p''}(\mathcal K)$ for some $p''>1$ to $\rho^{-2}e^{2U_\infty}\omega_\infty$ (strong times weak convergence), so it converges weakly in $L^2(\mathcal K)$ to this limit; likewise $\rho^{-1}e^{U_n}d\chi_n$, $\rho^{-1}e^{U_n}d\psi_n$. Weak lower semicontinuity of the norms and Proposition 6.5(b) give
$$16\pi m\ \ge\ \int_{\mathcal K}\Big[2|\nabla U_\infty|^2+\frac{2e^{4U_\infty}}{\rho^4}|\omega_\infty|^2+\frac{2e^{2U_\infty}}{\rho^2}(|d\chi_\infty|^2+|d\psi_\infty|^2)\Big]dx .$$
Let $\mathcal K\uparrow\Pi$. $\square$

## 8. The extreme Kerr–Newman map minimizes the energy

That $\Psi_0$ minimizes $I$ is known in classes of maps with prescribed asymptotics (see [SZ] and the references in [BKS]). The limit map $\Psi_\infty$ of Section 7 is only known to have finite energy and the correct axis values, so I give a complete proof for this larger class. The method (convexity along geodesics of the target) is that of [SZ].

### 8.1 The map $\Psi_0$
Let $(J,Q)\ne(0,0)$, $m_0>0$, $a_{\!*}\geq 0$ with $m_0^2=\frac12(Q^2+\sqrt{Q^4+4J^2})$, $a_{\!*}=|J|/m_0$; then $m_0^2=a_{\!*}^2+Q^2$. Let first $Q_b=0$, $Q_e=Q\geq 0$, $J\ge0$. With $\mathsf r=|x|$, $X=\cos\theta$, $\tilde r=\mathsf r+m_0$, $\Sigma_*=\tilde r^2+a_{\!*}^2X^2$:
$$e^{2U_0}=\frac{\mathsf r^2\Sigma_*}{(\tilde r^2+a_{\!*}^2)^2-a_{\!*}^2\mathsf r^2\sin^2\theta},\quad\chi_0=-\frac{QX(\tilde r^2+a_{\!*}^2)}{\Sigma_*},\quad\psi_0=\frac{Qa_{\!*}\tilde r\sin^2\theta}{\Sigma_*}, \tag{8.1}$$
$$v_0=\frac{a_{\!*}X}{\Sigma_*}\Big[-2a_{\!*}^2m_0-2m_0^3-(a_{\!*}^2+5m_0^2)\mathsf r-3m_0\mathsf r^2+X^2\big((a_{\!*}^2+m_0^2)\mathsf r+m_0\mathsf r^2\big)\Big].$$
In general, compose with a rotation of the $(\chi,\psi)$-plane and, for $J<0$, with $(v,\chi,\psi)\mapsto(-v,\chi,-\psi)$; these maps preserve $I$ and $|dv+\chi d\psi-\psi d\chi|$. The following facts are checked symbolically in `code/check_extreme_KN.py`:

* (F1) the axis values are $v_0=\mp2J$, $\chi_0=\mp Q_e$, $\psi_0=\mp Q_b$ on $\{\rho=0,\pm z>0\}$, i.e. those of (1.4);
* (F2) $\Psi_0$ satisfies the Euler–Lagrange equations of (1.6) on $\{\rho>0\}$: $\Delta U=\frac{2e^{4U}}{\rho^4}|\omega|^2+\frac{e^{2U}}{\rho^2}(|d\chi|^2+|d\psi|^2)$, $\mathrm{div}(\frac{e^{4U}}{\rho^4}\omega)=0$, $\mathrm{div}(\frac{e^{2U}}{\rho^2}\nabla\chi)=\frac{2e^{4U}}{\rho^4}\langle\omega,d\psi\rangle$, $\mathrm{div}(\frac{e^{2U}}{\rho^2}\nabla\psi)=-\frac{2e^{4U}}{\rho^4}\langle\omega,d\chi\rangle$.

From (8.1) one obtains, with $C_0=C_0(J,Q)$ (proof below; numerical values of the constants are printed by the same script):

* (F3) $|\nabla U_0|+|\mathfrak h_0|\le\frac{C_0}{\mathsf r(1+\mathsf r)}$, where $|\mathfrak h_0|^2=\frac{e^{4U_0}}{\rho^4}|\omega_0|^2+\frac{e^{2U_0}}{\rho^2}(|d\chi_0|^2+|d\psi_0|^2)$; and $|U_0-\log\frac{\mathsf r}{1+\mathsf r}|\le C_0$, $|U_0|\leq C_0/\mathsf r$ for $\mathsf r\geq 1$;
* (F4) $|\chi_0-\chi_\pm|+|\psi_0-\psi_\pm|\le C_0\sin^2\theta$ and $|v_0^\pm|\le C_0\sin^4\theta$ for $\pm z\ge0$, with $v_0^\pm=v_0-v_\pm+\chi_\pm\psi_0-\psi_\pm\chi_0$. Explicitly, for $X\ge0$: $\chi_0+Q=\frac{Q(1-X)(\tilde r^2-a_{\!*}^2X)}{\Sigma_*}$ and $v_0^+=\frac{a_{\!*}(1-X)^2}{\Sigma_*}\big[m_0^3+a_{\!*}^2m_0+(3m_0^2+a_{\!*}^2)\mathsf r+2m_0\mathsf r^2+X\big((a_{\!*}^2+m_0^2)\mathsf r+m_0\mathsf r^2\big)\big]$, and $1-X\le\sin^2\theta$; the case $X\le0$ follows from the symmetry $\theta\mapsto\pi-\theta$, under which $\chi_0,v_0$ are odd and $\psi_0$ is even;
* (F5) $I(\Psi_0)=m_0$.

*Proof of (F3).* Write $P_*=(\tilde r^2+a_{\!*}^2)^2-a_{\!*}^2\mathsf r^2\sin^2\theta$. In the variables $1/\tilde r\in[0,1/m_0]$ and $X\in[-1,1]$ the function $\tilde r^2\Sigma_*/P_*$ is smooth, positive, and equal to $1$ for $1/\tilde r=0$. Since $U_0=\log(\mathsf r/\tilde r)+\frac12\log(\tilde r^2\Sigma_*/P_*)$, $\partial_{\mathsf r}\log(\mathsf r/\tilde r)=\frac{m_0}{\mathsf r\tilde r}$ and $|\nabla X|=\sin\theta/\mathsf r$, the assertions about $U_0$ follow. Let $b_0=\rho e^{-U_0}=\sin\theta\,(P_*/\Sigma_*)^{1/2}$. Because $P_*\ge\tilde r^2(\tilde r^2+a_{\!*}^2)\ge\tilde r^2\Sigma_*$, $b_0\ge\tilde r\sin\theta$. For $X\ge0$ (F4) and the explicit formulas give $|d\chi_0|+|d\psi_0|\le C_0\sin\theta/\mathsf r$ and $|\omega_0|=|dv_0^++\chi_0^+d\psi_0-\psi_0^+d\chi_0|\le C_0\sin^3\theta/\mathsf r$, so $|\mathfrak h_0|\le C_0/(\mathsf r\tilde r)$. $\square$

*Proof of (F5).* $\Psi_0$ belongs to the slice $t=const$ of the extreme Kerr–Newman space-time, which is maximal and electrovacuum, with $K_{ij}=0$ unless exactly one index is $\phi$, and $E_\phi=B_\phi=0$. So $R=|K|^2+2(|E|^2+|B|^2)$ has equality in all steps of 3.3(a), and $A=0$. The flux argument of Lemma 2.3 applies, with an additional flux through $\{|x|=\epsilon\}$ instead of the boundary terms; it is $O(\epsilon^2\cdot\epsilon^{-1})$ because $|\nabla U_0|\le C_0/\mathsf r$, and $\alpha_0$ is bounded with $|\nabla\alpha_0|\leq C/\mathsf r$. Hence $16\pi m_0=16\pi I(\Psi_0)$. (Direct numerical integration for five parameter sets: relative error $<4\cdot10^{-7}$.) $\square$

### 8.2 The target
Let $\mathbb H=\mathbb R^4\ni(u,v,\chi,\psi)$ with
$$ds^2=du^2+e^{4u}(dv+\chi d\psi-\psi d\chi)^2+e^{2u}(d\chi^2+d\psi^2). \tag{8.2}$$
This is the complex hyperbolic plane, with sectional curvatures in $[-4,-1]$, complete and simply connected. For $\Psi=(U,v,\chi,\psi)$ let $\tilde\Psi=(U-\log\rho,v,\chi,\psi)$. The integrand of $8\pi I$ is
$$e_{red}(\Psi)=|d\tilde\Psi|^2+2\nabla\log\rho\cdot\nabla U-|\nabla\log\rho|^2 , \tag{8.3}$$
and (F2) says that $\tilde\Psi_0:\{\rho>0\}\to\mathbb H$ is a harmonic map ($\log\rho$ is harmonic).

For $q_0,q\in\mathbb H$ let $\xi=\exp_{q_0}^{-1}q$, $\xi^u=\langle\partial_u,\xi\rangle$, and
$$\mathfrak e(q_0,q)=u-u_0-\xi^u,\quad \mathfrak h(q_0,q)=\big[e^{4u}\Delta_v^2+e^{2u}(\Delta_\chi^2+\Delta_\psi^2)\big]^{1/2},\quad \Delta_\chi=\chi-\chi_0,\ \Delta_\psi=\psi-\psi_0,\ \Delta_v=v-v_0+\chi_0\psi-\psi_0\chi .$$

**Lemma 8.1.** There is an absolute constant $C_1$ with
$$0\le\mathfrak e\le\min(\mathfrak h,\,2\log^+\!\mathfrak h+1),\qquad \mathfrak e\le C_1\mathfrak h^2,\qquad|\xi|\le|u-u_0|+\min(\mathfrak h,2\log^+\!\mathfrak h+1).$$

*Proof.* The Hessian of the function $u$ is $\frac12\mathcal L_{\partial_u}ds^2=2e^{4u}(\cdot)^2+e^{2u}(\cdot)\ge0$, so $u$ is convex along geodesics and $\mathfrak e\ge0$. Let $q'=(u,v_0,\chi_0,\psi_0)$. The $u$-lines are unit speed geodesics, so $\exp_{q_0}^{-1}q'=(u-u_0)\partial_u$ and
$$\mathfrak e(q_0,q)=\langle\partial_u,\exp_{q_0}^{-1}q'-\exp_{q_0}^{-1}q\rangle\le d(q',q),$$
because $\exp_{q_0}^{-1}$ does not increase distances (nonpositive curvature). To estimate $d(q',q)$ use the isometries $(u,v,\chi,\psi)\mapsto(u,v-v_0+\chi_0\psi-\psi_0\chi,\chi-\chi_0,\psi-\psi_0)$ and $(u-\ell,e^{2\ell}v,e^\ell\chi,e^\ell\psi)$: we may assume $q'=0$ and $q=(0,e^{2u}\Delta_v,e^u\Delta_\chi,e^u\Delta_\psi)$. The straight segment from $0$ to $q$ has length $\mathfrak h$. If $\mathfrak h>1$, go first to $u=-\log\mathfrak h$, then along the segment (length $\le e^{-\log\mathfrak h}\mathfrak h=1$), then back. So $d(q',q)\le\min(\mathfrak h,2\log^+\mathfrak h+1)$. With the triangle inequality this also gives the bound for $|\xi|=d(q_0,q)$.

For $\mathfrak e\le C_1\mathfrak h^2$ we may assume $\mathfrak h\le1$. Put $x=u-u_0$, $\mathsf a=e^{2u}(\Delta_\chi^2+\Delta_\psi^2)$, $\mathsf b=e^{4u}\Delta_v^2$, so $\mathsf a+\mathsf b=\mathfrak h^2$. The distance is given by
$$\cosh^2d(q_0,q)=P:=\big(\cosh x+\tfrac12e^{-x}\mathsf a\big)^2+e^{-2x}\mathsf b=\cosh^2x\,(1+\varpi_*),\qquad\varpi_*=\varsigma\mathsf a+\varsigma^2(\tfrac14\mathsf a^2+\mathsf b),\quad\varsigma=\tfrac{2}{1+e^{2x}} \tag{8.4}$$
($P\ge1$ with equality only at $q=q_0$, $P-1$ agrees with the squared distance to leading order at $q_0$, and $P$ satisfies the eikonal equation $|\nabla P|^2=4P(P-1)$ equivalent to $|\nabla d|=1$; checked symbolically in `code/check_target_geometry.py`). From $\xi^u=-\partial_{u_0}(\frac12d^2)$ one gets
$$\xi^u=d\cdot\mathcal Q,\qquad\mathcal Q=\frac{\tanh x-\varsigma^2(\frac12\mathsf a+\frac14\mathsf a^2+\mathsf b)}{\sqrt{1+\varpi_*}\sqrt{\tanh^2x+\varpi_*}} .$$
So $\mathfrak e=x-d\mathcal Q$ is a function of $(x,\mathsf a,\mathsf b)$ that vanishes for $\mathsf a=\mathsf b=0$, and it suffices to bound its derivatives with respect to $\mathsf a,\mathsf b$ for $\mathsf a+\mathsf b\le1$, uniformly in $x$. For $|x|\le1$ this follows from smoothness: $\mathfrak e$ is a smooth function on $\mathbb H\times\mathbb H$ and even in the respective variables. For $|x|\ge1$ the derivatives of $d$ are bounded and $|\mathcal Q|\le1$, $d\le|x|+C$. If $x\ge1$, then $\varsigma\le2e^{-2x}$ and the derivatives of $\mathcal Q$ are $O(e^{-2x})$. If $x\le-1$, write $\varsigma=2-\varsigma'$, $\tanh x=-1+\varsigma'$ with $0<\varsigma'\le2e^{2x}$; for $\varsigma'=0$ one has $1+\varpi_*=1+2\mathsf a+\mathsf a^2+4\mathsf b$ and $\mathcal Q=-1$ identically, so the derivatives of $\mathcal Q$ are $O(e^{2x})$. In both cases $d\,|\partial\mathcal Q|\le C$. $\square$

(Numerically $\mathfrak e\le2\mathfrak h^2$, and the constant $2$ is approached; same script.)

### 8.3 The minimization property
**Proposition 8.2.** Let $\Psi=(U,v,\chi,\psi)$ be axisymmetric with $\nabla U\in L^2(\mathbb R^3)$, $U\in L^6(\mathbb R^3)$, $v,\chi,\psi\in W^{1,1}_{loc}(\Pi)$, $I(\Psi)<\infty$, and suppose that for a.e. $\mathsf r>0$ the axis values along the arc $|x|=\mathsf r$ (as in Lemma 7.2) are $v_\pm,\chi_\pm,\psi_\pm$. Then $I(\Psi)\ge I(\Psi_0)$.

*Proof.* **Step 1 (convexity).** Let $q_0(t),q(t)$ be $C^1$ curves in $\mathbb H$, $\xi(t)=\exp^{-1}_{q_0(t)}q(t)$. Then
$$|\dot q|^2\ge|\dot q_0|^2+2\langle\dot q_0,\nabla_t\xi\rangle,\qquad|\nabla_t\xi|\le|\dot q|+(1+2|\xi|)|\dot q_0| . \tag{8.5}$$
For the first inequality consider the geodesic variation $\sigma\mapsto\exp_{q_0(t)}(\sigma\xi(t))$, $\sigma\in[0,1]$: the squared length of its $t$-derivative is a convex function of $\sigma$ (Jacobi fields, curvature $\le0$), with value $|\dot q_0|^2$ and $\sigma$-derivative $2\langle\dot q_0,\nabla_t\xi\rangle$ at $\sigma=0$. (Checked numerically on $3\cdot10^5$ random jets.) The second follows from Hessian comparison, curvature $\ge-4$. Apply (8.5) to the restrictions of $\tilde\Psi_0,\tilde\Psi$ to almost all coordinate lines, on which $\Psi$ is absolutely continuous. With $\xi(x)=\exp^{-1}_{\tilde\Psi_0(x)}\tilde\Psi(x)$ and the harmonic map equation, $\langle\partial_i\tilde\Psi_0,\xi\rangle\in W^{1,1}_{loc}(\Pi)$ and
$$|d\tilde\Psi|^2\ge|d\tilde\Psi_0|^2+2\,\partial_i\langle\partial_i\tilde\Psi_0,\xi\rangle\qquad\text{a.e.}$$
(Local integrability: $|\xi|\le|U-U_0|+2\log^+\mathfrak h+1\in L^q_{loc}$.) Let $\zeta\ge0$ be a Lipschitz function with compact support in $\{\rho>0\}$. By (8.3) and $\Delta\log\rho=0$,
$$\int\zeta\,(e_{red}(\Psi)-e_{red}(\Psi_0))dx\ge-2\int\nabla\zeta\cdot\mathcal Z\,dx,\qquad\mathcal Z=(U-U_0)\nabla\log\rho+\langle\nabla\tilde\Psi_0,\xi\rangle=\mathfrak e\,\nabla\log\rho+\xi^u\nabla U_0+\langle\mathfrak h_0,\xi\rangle, \tag{8.6}$$
where $\mathfrak h_0$ is the part of $\nabla\tilde\Psi_0$ orthogonal to $\partial_u$, whose norm is given in (F3).

**Step 2 (bounds on arcs).** Let $E_{\mathsf r}=E_{\mathsf r}(\Psi)$ and $\mathsf u(\mathsf r)=|U(\mathsf r,s=0)|$. Then
$$\int_0^\infty(E_{\mathsf r}+\mathsf u(\mathsf r)^2)\,d\mathsf r<\infty, \tag{8.7}$$
because of (7.2), $\mathsf u^2\le2\int_0^1U^2ds+2E_{\mathsf r}$, and Hardy's inequality $\int U^2|x|^{-2}dx\le4\int|\nabla U|^2dx$. Consider an arc with $E_{\mathsf r}<\infty$ and with the axis values as assumed, and $s\ge0$ (the case $s\le0$ is the same). $\Delta_v$ is invariant under the translations in the proof of Lemma 8.1, so $\Delta_v=v^+-v_0^++\chi_0^+\psi^+-\psi_0^+\chi^+$, and
$$\mathfrak h\le e^u(|\chi^+|+|\psi^+|)+e^{2u}|v^+|+e^u(|\chi_0^+|+|\psi_0^+|)+e^{2u}|v_0^+|+2e^{u}(|\chi_0^+|+|\psi_0^+|)\cdot e^u(|\chi^+|+|\psi^+|).$$
Lemma 7.1 bounds the first two terms by $Ce^{2E_{\mathsf r}}(E(s)^{1/2}+E(s))$. By (F4) and $e^u=e^U\cosh s/\mathsf r$ the next two are $\le C\big(\frac{e^U}{\mathsf r\cosh s}+\frac{e^{2U}}{\mathsf r^2\cosh^2s}\big)$, and $\frac{e^U}{\cosh s}\le2e^{\mathsf u+E_{\mathsf r}^{1/2}s^{1/2}-s}\le2e^{\mathsf u+E_{\mathsf r}/2-s/2}$. Consequences:

* (i) $\mathfrak h(\mathsf r,s)\to0$ and hence $\mathfrak e\to0$ as $|s|\to\infty$, for a.e. $\mathsf r$;
* (ii) $\log(1+\mathfrak h)\le C(1+E_{\mathsf r}+\mathsf u+\log^+\frac1{\mathsf r})$, so $\mathfrak e\le C(1+E_{\mathsf r}+\mathsf u+\log^+\frac1{\mathsf r})$ and $|\xi|\le C(1+E_{\mathsf r}+\mathsf u+\log^+\frac1{\mathsf r}+|s|)$;
* (iii) for $\mathsf r\ge1$: $\mathfrak e\le C(E_{\mathsf r}+\mathsf u^2+\mathsf r^{-2})$. Indeed, if $E_{\mathsf r}\le1$ and $\mathsf u\le1$, then $\mathfrak e\le C\mathfrak h^2\le C(E_{\mathsf r}+\mathsf r^{-2})$ by Lemma 8.1; otherwise $1+E_{\mathsf r}+\mathsf u\le3(E_{\mathsf r}+\mathsf u^2)$ and (ii) applies. In the same way $|\xi|\le C\big(\mathsf u+(1+|s|)E_{\mathsf r}^{1/2}+E_{\mathsf r}+\mathsf u^2+\mathsf r^{-1}\big)$, using $|U_0|\le C/\mathsf r$.

**Step 3 (cut-off at the axis).** Let $a>1$, $\zeta=\zeta_a(\mathsf r)\,\zeta_{s_0}(s)$; $\zeta_a=1$ on $[\frac1a,a]$, $\zeta_a=0$ outside $[\frac1{2a},2a]$, linear in between; $\zeta_{s_0}=1$ for $|s|\le s_0$, $0$ for $|s|\ge2s_0$, linear in $|s|$ in between. As $\log\rho=\log\mathsf r-\log\cosh s$, (7.1) gives $\nabla\zeta_{s_0}\cdot\nabla\log\rho\,dx=\frac{2\pi}{s_0}|\tanh s|\,ds\,d\mathsf r$ and $|\nabla\zeta_{s_0}|dx=\frac{2\pi}{s_0}\frac{\mathsf r}{\cosh s}ds\,d\mathsf r$ on $s_0<|s|<2s_0$. By (F3),
$$\Big|\int\zeta_a\nabla\zeta_{s_0}\cdot\mathcal Z\,dx\Big|\le\frac{2\pi}{s_0}\int_{1/2a}^{2a}d\mathsf r\int_{s_0<|s|<2s_0}\Big[\mathfrak e+\frac{C|\xi|}{\cosh s}\Big]ds .$$
For fixed $a$ this tends to $0$ as $s_0\to\infty$: the first part is at most $4\pi\int_{1/2a}^{2a}\sup_{|s|\ge s_0}\mathfrak e\,d\mathsf r$, which tends to $0$ by (i), (ii) and dominated convergence; the second part by (ii).

**Step 4 (cut-off at $0$ and $\infty$).** After $s_0\to\infty$ the remaining term is, by (F3),
$$\Big|\int\nabla\zeta_a\cdot\mathcal Z\,dx\Big|\le C\int|\zeta_a'|\,\mathsf r\,d\mathsf r\int_{\mathbb R}\Big[\mathfrak e+\frac{|\xi|}{1+\mathsf r}\Big]\frac{ds}{\cosh^2s} .$$
On $[\frac1{2a},\frac1a]$, $|\zeta_a'|\mathsf r\le2$, and by (ii) the contribution is $\le C\int_{1/2a}^{1/a}(1+E_{\mathsf r}+\mathsf u+\log^+\frac1{\mathsf r})d\mathsf r\to0$ as $a\to\infty$. On $[a,2a]$, $|\zeta_a'|\mathsf r\le2$, and by (iii) the contribution is at most
$$C\int_a^{2a}(E_{\mathsf r}+\mathsf u^2+\mathsf r^{-2})d\mathsf r+\frac Ca\int_a^{2a}\big(\mathsf u+E_{\mathsf r}^{1/2}+E_{\mathsf r}+\mathsf u^2+\mathsf r^{-1}\big)d\mathsf r\ \longrightarrow\ 0$$
by (8.7) and Cauchy–Schwarz.

So $\int(e_{red}(\Psi)-e_{red}(\Psi_0))dx\ge0$. $\square$

## 9. End of the proof, and other topologies

### 9.1 End of the proof of Theorem 1
Let $(J,Q)\neq(0,0)$. By Proposition 7.4, Lemma 7.2 and 7.2, $\Psi_\infty$ satisfies the assumptions of Proposition 8.2, and
$$m\ \ge\ I(\Psi_\infty)\ \ge\ I(\Psi_0)=m_0=\Big(\tfrac12\big(Q^2+\sqrt{Q^4+4J^2}\big)\Big)^{1/2}.$$
If $J=Q=0$, Proposition 7.4 gives $m\ge0$. This proves Theorem 1. $\blacksquare$

### 9.2 Manifolds that are not simply connected

(Theorem 2 is contained in Theorem 3 of Part II. I keep it, because its proof is much shorter.)

**Theorem 2.** In Theorem 1 the assumption that $M$ is simply connected can be replaced by the following weaker one: $M$ is oriented, and

* (T) every closed, embedded, orientable surface in $M\setminus\Sigma$ separates $M$.

(T) holds if $M$ is simply connected, but also, for instance, if $M$ is a connected sum of $\mathbb R^3\setminus B$ with lens spaces (as in the $\mathbb{RP}^3$ geon), or if $M$ is the exterior of a solid torus in $\mathbb R^3$, i.e. $\Sigma$ is a torus.

(T) excludes only manifolds that contain a handle (a "wormhole" that connects two places of $M$), i.e. a sphere that does not separate $M$. To see this, let $\mathcal O=M/S^1$. $\mathcal O\cup\{\infty\}$ is a compact oriented surface. Its boundary consists of the circle through $\infty$, of the circle $\Sigma/S^1$ if $\Sigma$ is a torus, and possibly of further circles that contain fixed points. If there are no further circles and the genus is $0$, then $H_1(M;\mathbb Q)=H_1(\mathcal O;\mathbb Q)$ is $0$ or generated by a curve in $\Sigma$; so every closed curve has intersection number $0$ with every closed oriented surface in $M\setminus\Sigma$, and (T) holds. Otherwise there is an arc in $\mathcal O$ with both end points on the axis that does not separate $\mathcal O$. Rotating this arc gives a sphere that does not separate $M$. (Orbits are contractible in $M$ up to finite multiples, because there are fixed points; this gives the statement about $H_1$.)

*Proof.* **(a) $\Sigma$ is a sphere.**

*Topology.* Let $\bar M=M\cup\{\infty\}$. I claim that $b_1(M)=0$. Otherwise $H_2(\bar M,\Sigma;\mathbb Z)\cong H^1(\bar M;\mathbb Z)\ne0$, and a nonzero class is represented by an embedded oriented surface $F$ with $\infty\notin F$, $\partial F\subset\Sigma$. Since $\Sigma$ is a sphere, the curves $\partial F$ can be capped off by disjoint discs that are pushed into the interior; this does not change the class. A closed surface all of whose components separate $\bar M$ represents $0$ in $H_2(\bar M,\Sigma)$. So some component of $F$ does not separate $M$, which contradicts (T).

*Orbit space.* Where $\eta\ne0$, the isotropy group of a point is a finite cyclic group which acts on the plane $\eta^\perp$ by rotations, because it preserves the orientation. If its order $p$ is at least $2$, the orbit is called exceptional. Exceptional orbits are isolated; there are none on $\Sigma$ (there the isotropy group fixes $\nu$), near the axis or near infinity. So there are finitely many, $e_1,\dots,e_k$, of orders $p_1,\dots,p_k$. $\mathcal O=M/S^1$ is a surface whose boundary consists of the axis and the arc $\Sigma/S^1$. A loop in $\mathcal O$ can be lifted to a path in $M$, which can be closed along an orbit; so $b_1(\mathcal O)\le b_1(M)=0$, and $\mathcal O\cup\{\infty\}$ is a disc. Its boundary is one circle, so the axis consists of two arcs $\Gamma_\pm$, as in 1.2. The only difference to the simply connected case is that the interior points $e_i$ of $\mathcal O$ are cone points: a neighbourhood of $e_i$ is a quotient $D_i/\mathbb Z_{p_i}$, where $D_i$ is a small disc (slice) transversal to the orbit, and $q$ lifts to a smooth $\mathbb Z_{p_i}$-invariant metric on $D_i$. If $w$ is an isothermal coordinate on $D_i$ in which the group acts by rotations about $w=0$, then $w^{p_i}$ is a coordinate on the quotient. With these coordinates $\mathcal O$ is a simply connected Riemann surface with boundary, and as in [CN] it has a conformal map $Z=\rho+iz$ onto $\{\rho\ge0,r\ge r_0\}$ that maps $\Gamma_\pm$ and $\Sigma/S^1$ to the right places and is normalized at infinity. The fall-off in 1.2 is not affected: near infinity $Z=Z_1+ia+O(1/Z_1)$ is a holomorphic function of the coordinate $Z_1$ that belongs to a complete axisymmetric metric on $\mathbb R^3$ which coincides with $g$ near infinity, and for $Z_1$ the fall-off is proved in [Ch]. ($A$ is needed only near infinity. In general $d\phi+A$ stands for the connection form $\eta^\flat/b^2$, and $F=d(\eta^\flat/b^2)$.)

*Potentials.* The closed 1-forms in (1.3) are exact because $b_1(M)=0$.

*Isoperimetric inequality 1.5(c).* It holds for every connected $M$ that is the union of a compact set and one asymptotically flat end. Let $u=1_\Omega$. For large $R_0$ one has $\|u\|_{L^{3/2}(\{r>R_0\})}\le C|Du|(\{r>R_0\})$ (Sobolev inequality outside a ball). On the compact connected manifold $\{r\le2R_0\}$ the difference between $u$ and its mean value over $\{R_0<r<2R_0\}$ is bounded in $L^{3/2}$ by $C|Du|(\{r\leq 2R_0\})$ (Poincaré inequality), and that mean value is at most $C\|u\|_{L^{3/2}(\{r>R_0\})}$.

*Mass formula.* Lemma 2.2 and its proof do not change. Near $e=e_i$, $p=p_i$, let $\bar w$ be an isothermal coordinate of the smooth metric $\bar q$ on the slice $D_i$ in which the group acts by rotations. $\bar Z-\bar Z(e)$ is a holomorphic function of $\bar w$, invariant under these rotations and injective on the quotient; hence it equals $c''\bar w^{p}(1+O(\bar w^p))$ with $c''\ne0$. Since $\bar q=e^{2\bar\sigma}|d\bar w|^2$ with $\bar\sigma$ smooth, (2.6) gives
$$\alpha=-\Big(1-\frac1p\Big)\log|\bar Z-\bar Z(e)|+\alpha',$$
where $\alpha'$ and $U$ are smooth functions of $\bar w$, so their gradients are $O(|\bar Z-\bar Z(e)|^{\frac1p-1})$. The flux of the vector field $X$ of Lemma 2.3 out of the small tube $\{|\bar Z-\bar Z(e)|=\epsilon\}$ is $2\pi\bar\rho(e)\cdot2\pi\epsilon\cdot\frac2\epsilon(1-\frac1p)+o(1)$. So $\int\mathrm{div}X\,dx$ contains the additional term $-8\pi^2(1-\frac1p)\bar\rho(e)$, and (2.8) becomes
$$16\pi m=\big[\text{right-hand side of (2.8)}\big]+8\pi^2\sum_{i=1}^k\Big(1-\frac1{p_i}\Big)\bar\rho(e_i) . \tag{9.1}$$
The new terms are positive, so Proposition 3.1 remains true. (Test of (9.1) with $f=0$ on explicit quotients of Brill–Lindquist metrics with $R=0$, $\pi_1(M)=\mathbb Z_p$, $p=2,3,4,5,7$: relative error $<10^{-12}$, `code/check_cone_point.py`. For $p=2$ this is the $\mathbb{RP}^3$ geon.)

*All other steps* are the same (the function spaces in 5.1 are spaces of invariant functions on $M$). They are estimates of integrals over $M$ or over the $(\bar\rho,\bar z)$ half-plane, or they are local. For the local ones note that $\nabla f=0$ on exceptional orbits for every invariant function $f$, since the isotropy group rotates $\eta^\perp$. So $S=0$ there, and the points in 5.3 and in Case D of Proposition 5.1 (where $S$ is large) do not lie on exceptional orbits. The regularity theory of 5.1 and 5.5 is applied on the slices, on which all functions are smooth and all equations hold.

**(b) $\Sigma$ is not a sphere.** The number of fixed points of the rotation on $\Sigma$ is the Euler characteristic of $\Sigma$, so $\Sigma$ is a torus. In this case the direct argument is not sufficient, because the slit could shrink to a point away from the axis. I use two known theorems to replace $\Sigma$ by a sphere.

Let $\partial B_R$ be a coordinate sphere in the end, $R$ so large that $\theta_+>0$ on $\partial B_R$, and $B_R$ the part of $M$ inside. By [AM, Section 5 and Remark 7.4], $\Sigma$ can be replaced by a nearby axisymmetric surface $\tilde\Sigma$ with $\theta_+<0$, which lies in $M$ or in an extension of $M$ (and of the data) by a thin collar. [One can always use a collar $\Sigma\times[-s_0,0]$: take any smooth axisymmetric extension of $g$ and $K$ and replace $K$ by $K-\mathsf k(s)g$ with a smooth function $\mathsf k\ge0$ that vanishes for $s\ge0$. This lowers $\theta_+$ on $\{s=const\}$ by $2\mathsf k$, so $\theta_+<0$ on $\{s=-s_0\}$ if $\mathsf k(-s_0)$ is large. The constraints are not needed in the collar.] Let $\tilde M$ be the manifold with boundary $\tilde\Sigma$, and let $\tilde T$ be its trapped region: the union of all open sets that are bounded by $\tilde\Sigma$ and a smooth compact surface in $\tilde M\cap B_R$ with $\theta_+\le0$. By [AM, Theorem 7.3 and Remark 7.4], $\partial\tilde T\setminus\tilde\Sigma$ consists of finitely many disjoint smooth closed surfaces in $M$ which satisfy $\theta_+=0$ with respect to the normal pointing out of $\tilde T$. $\tilde T$ is axisymmetric by its definition. Let $T_0$ be the component of $\tilde T$ whose boundary contains $\tilde\Sigma$, and let $M''$ be the component of $\tilde M\setminus\overline{T_0}$ that contains the end. Then $M''\subset M$, and $\partial M''$ consists of components of $\partial\tilde T\setminus\tilde\Sigma$.

$\partial M''$ *is connected.* By [AM, Remark 7.4], a component of $\partial\tilde T\setminus\tilde\Sigma$ that meets $\Sigma$ is equal to $\Sigma$; in this case $T_0$ is the added collar and $\partial M''=\Sigma$. Otherwise suppose that $\partial M''$ has two components $S_1\ne S_2$. A closed curve that goes from $T_0$ through $S_1$ into $M''$, and through $S_2$ back into $T_0$, meets $S_1$ exactly once; it can be chosen in $M$. So $S_1$ does not separate $M$, which contradicts (T).

$S_1:=\partial M''$ *is a sphere.* It is axisymmetric, and $\theta_+=0$ with respect to the normal that points into $M''$. If a surface in $M''$ near $S_1$ bounds a region together with $S_1$, it cannot satisfy $\theta_+\le0$, because then $\tilde T$ could be enlarged by this region. If $S_1$ were not a sphere, [Ga, Theorem 3.1] would give such surfaces, namely a foliation of a neighbourhood of $S_1$ in $M''$ by surfaces with $\theta_+=0$. (That theorem requires the dominant energy condition, which holds here, and $\mathrm{tr}K\le0$. It is a statement about the initial data near $S_1$, on the side of $M''$. If $S_1=\Sigma$, extend the data smoothly across $\Sigma$; the conditions are needed only on the side of $M''$.)

$M''$ is the union of a compact set and the end, it is oriented, and it satisfies (T): a closed orientable surface in $M''$ separates $M$, and hence $M''$. So part (a) applies to $M''$ with the boundary $S_1$. The quantities $m$, $J$, $Q$ are defined at infinity and are the same. $\blacksquare$

**Remark (handles).** If $M$ contains handles, the harmonic function $\bar\rho$ still exists, but it has critical points and $\bar z$ is multivalued. This case is treated in Part II, which does not use (T). Part (a) of the proof above is used there; Theorem 2 itself is not.


*[Omitted from this document: Section 9.3 (Proposition 9.1, equality for small $|J|/Q^2$; not part of this submission, see Part I §5 and §6).]*

# Part II. Manifolds of any topology, several boundary components

## 10. Statement and set-up

### 10.1 Statement
**Theorem 3** (the Main Theorem of Section 0)**.** Let $(M,g,K,E,B)$ be a smooth initial data set for the Einstein–Maxwell equations, axisymmetric in the sense of Section 1.1, such that

* $M$ is connected and oriented; it is the union of a compact set and one asymptotically flat end with the fall-off (1.1); its boundary $\Sigma=\partial M\ne\emptyset$ is compact;
* $\mathrm{tr}_gK=0$, and the data are electrovacuum (or satisfy the weaker conditions of Theorem 1);
* every component of $\Sigma$ is weakly outer trapped: $\theta_+=H_\Sigma+\mathrm{tr}_\Sigma K\le0$, with respect to the normal that points into $M$.

Then (0.1) holds. Here $J$ and $Q$ are the angular momentum and the charge of the end, see (1.4).

Nothing is assumed about the topology of $M$ or about the number and the type of the components of $\Sigma$. So $M$ may contain handles (wormholes), and there may be several black holes, whose interaction energy is not controlled separately. (For non-orientable $M$ and for several ends see 10.4.) Theorem 3 contains Theorems 1 and 2. Its proof uses Sections 1–5 and parts of Section 6, but not Sections 6.5, 7.3, 7.4, 8.3 and 9.2(b) in their old form.

**What has to be replaced.** In Part I the topology of $M$ enters in three places: (1) $(\bar\rho,\bar z)$ are global coordinates on the orbit surface (Lemma 2.2); (2) $\Sigma$ becomes a single slit, whose radius is estimated by the capacity of a disc (Lemma 6.4); (3) the limit is a map of $\mathbb R^3$ with one puncture (Sections 7, 8). In general the harmonic function $\bar\rho$ exists, but it has critical points $x_i$, and its conjugate $\bar z$ is multivalued. The new steps are:

* Section 11: the critical points contribute *positive* terms $8\pi^2k_i\bar\rho(x_i)$, $4\pi^2k_j'\bar\rho(y_j)$ to the mass formula, and the boundary term at $\Sigma$ is estimated by a new argument (Proposition 11.4), which uses only the energy inequalities and Stokes' theorem on the orbit surface.
* Section 12: on the universal cover of the doubled orbit surface, which is a half-plane with coordinates $(\rho,z)$, the function $U'=U-\log(\bar\rho/\rho)$ has at most the energy of $U$ *plus the terms at the critical points*. So one obtains a map of $\mathbb R^3$ with energy $\lesssim m$. Its values on the axis are known only outside a bounded number of intervals of bounded length.
* Section 13: the energy of such a map is at least $m_0$ of the total $J$ and $Q$, whatever its axis values are on a bounded part of the axis.
* Section 14: the limit.

### 10.2 Reduction to spherical boundary components
$\eta$ is tangent to every component $\Sigma_i$ of $\Sigma$ and generates a non-trivial action of $S^1$ on it. The number of fixed points is $\chi(\Sigma_i)$; so $\Sigma_i$ is a sphere (two fixed points, the poles) or a torus.

*If there is a torus among the $\Sigma_i$, replace $M$ by the exterior $M''$ of the trapped region as in Section 9.2(b).* [AM, Theorem 7.3 and Remark 7.4] is formulated for inner boundaries with any number of components: every component of $\Sigma$ can be replaced by a nearby axisymmetric surface with $\theta_+<0$ that lies in $M$ or in an extension of $M$ (and of the data) by a thin collar, as in 9.2(b); let $\tilde\Sigma$ be the union of these surfaces and $\tilde M$ the manifold that it bounds. The boundary of the trapped region $\tilde T$, except for $\tilde\Sigma$, is a finite union of disjoint smooth closed surfaces in $M$ with $\theta_+=0$ with respect to the normal pointing out of $\tilde T$. Let $M''$ be the component of $\tilde M\setminus\overline{\tilde T}$ that contains the end. $M''\subset M$, $M''$ is connected and oriented, it is the union of a compact set and the end, and $\partial M''$ is a non-empty finite union of components of $\partial\tilde T\setminus\tilde\Sigma$ [non-empty, because $\tilde T\ne\emptyset$ and $M$ is connected]. $\tilde T$, hence $M''$, is axisymmetric. If a component $S_1$ of $\partial M''$ were a torus, then by [Ga, Theorem 3.1], applied to a neighbourhood of $S_1$, there would be surfaces in $M''$ arbitrarily close to $S_1$ with $\theta_+=0$ that bound a region together with $S_1$, and $\tilde T$ could be enlarged by this region. [The hypotheses of that theorem are satisfied: for the same reason $S_1$ is weakly outermost on the side of $M''$; the total energy and momentum densities satisfy $\mu\ge|J|$; and $\mathrm{tr}K=0$. Only the side of $M''$ matters, see 9.2(b).] So all components of $\partial M''$ are spheres, with $\theta_+=0$. (A numerical test of the Main Theorem with a toroidal boundary, independent of this argument, is `code/torus_boundary_search.py` [not included], Section 15 [not included]. In four of these data sets the sphere with $\theta_+=0$ around the torus was also computed, `code/check_torus_horizon.py` [not included].) $m$, $J$, $Q$ are defined at infinity and do not change.

*So from now on all components $\Sigma_i$, $i=1,\dots,N_\Sigma$, are spheres with $\theta_+\le0$.* (If this is true from the beginning, [AM] and [Ga] are not needed.)

### 10.3 The orbit surface
$\mathcal O=M/S^1$. As in 9.2(a) there are finitely many exceptional orbits $e_1,\dots,e_k$ (orders $p_l\ge2$), none of them on $\Sigma$, near the axis or near infinity; $q$ is smooth on $\mathcal O$ except for cone points at the $e_l$, and at $e_l$ one uses as conformal coordinate the coordinate $w^{p_l}$ of the quotient $D_l/\mathbb Z_{p_l}$. With these conventions $\hat{\mathcal O}=\mathcal O\cup\{\infty\}$ is a compact connected oriented surface with boundary and a conformal structure. The genus and the number of boundary circles are arbitrary. $\partial\mathcal O=\Gamma\cup\sigma$:

* $\sigma=\bigcup\sigma_i$, $\sigma_i=\Sigma_i/S^1$ is a closed arc whose end points are the poles of $\Sigma_i$;
* $\Gamma$, the *axis*, is the set of fixed points. It consists of finitely many arcs and circles; the arcs end at poles or at $\infty$; two ends of $\Gamma$, called $\Gamma_+$ and $\Gamma_-$, go to $\infty$. At the poles $\sigma$ and $\Gamma$ meet at right angles.

The coordinates $(\rho,z)$ of 1.2 exist for $r>R_0$, with the same fall-off (see 9.2(a), "Orbit space"); $r$ is extended to a positive smooth invariant function on $M$ with $r\le R_0$ on the rest, and $B_R=\{r\le R\}$. $b=|\eta|$ vanishes exactly on $\Gamma$, and $|\nabla b|=1$ there. The facts (a), (b), (d) of 1.5 are clear; (c) was proved in 9.2(a) for all $M$ of this kind.

The 1-forms $d\chi,d\psi,\omega$ of (1.3) are defined on $M$ and on $\mathcal O$: $\iota_\eta\star E$ and $\iota_\eta\star B$ are closed, $\omega=\star(K(\eta)\wedge\eta)$ satisfies $d\omega=2\,d\chi\wedge d\psi$ because of $J_{em}(\eta)=0$, and (1.5) holds. They vanish on $\Gamma$ (as forms on $\Gamma$). *They need not be exact:* the functions $\chi,\psi,v$ exist only on simply connected parts of $\mathcal O$, and on coverings. In the end $\{r>R_0\}$ they exist; $(v_\pm,\chi_\pm,\psi_\pm)$ are their values on $\Gamma_\pm\cap\{r>R_0\}$, and $J,Q$ are given by (1.4), or by (13.1) if the additive constants are not normalized.

$C$ denotes constants that depend only on the data $(M,g,K,E,B)$, as before.

### 10.4 Several ends, non-orientable $M$
(For further ends that are asymptotically cylindrical see Theorem 3″ in Section 14.8 [not included].)

**Corollary 10.1.** (a) *Theorem 3 remains true if $M$ has, besides the designated end to which $m,J,Q$ refer, finitely many other asymptotically flat ends (with the fall-off (1.1), and such that $\eta$ is a rotation about an axis in each of them). In this case $\Sigma$ may be empty.*

(b) *Theorem 3 and part (a) remain true if $M$ is not orientable.* (Then $B$ and $E\times B$ are defined with respect to a local orientation, i.e. $B$ is a pseudovector field.)

*Proof.* (a) Let $S_{R'}$ be the coordinate sphere of radius $R'$ in one of the other ends. With respect to the normal that points away from this end its mean curvature is $-\frac2{R'}+o(R'^{-3/2})$, and $|\mathrm{tr}_{S_{R'}}K|\le CR'^{-\vartheta}$ with $\vartheta>\frac32$. So $\theta_+<0$ for large $R'$. Remove the regions outside such spheres from $M$. The remaining manifold satisfies all assumptions of Theorem 3, with the boundary $\Sigma\cup\bigcup S_{R'}\ne\emptyset$, and $m,J,Q$ do not change.

(b) Let $\tilde M\to M$ be the orientation covering. $\tilde M$ is connected and oriented, and the data can be lifted. The end of $M$ is simply connected, so it has two lifts, both asymptotically flat. The flow of the lifted Killing field at time $2\pi$ is a deck transformation; it fixes the points above the axis, so it is the identity. Hence the circle action lifts, and it is a rotation in both ends. $\partial\tilde M$, the preimage of $\Sigma$, is compact and weakly outer trapped. Apply (a) to $\tilde M$, where one of the lifts of the given end is the designated one. $\square$
## 11. The coupled system on a general orbit surface

### 11.1 The function $\bar\rho$
Let $R>4R_0$ and let $f,N$ be as in 2.3: $f=T$ on $\Sigma$ (on all components), $0\le f\le T$, $f=0$ on $\partial B_R$ and outside $B_R$, $N$ constant near the axis and for $r\ge R/4$; $\bar q=q+N^2df^2$. For 1-forms $\zeta$ on $\mathcal O$, $|\zeta|^2dA:=|\zeta|^2_{\bar q}dA_{\bar q}$ is the two-dimensional Dirichlet density; it depends only on the conformal structure of $\bar q$, and with the frame of 2.1
$$|\zeta|^2\,dA=\Big(\frac{\zeta(e_1)^2}{C_S}+C_S\,\zeta(e_2)^2\Big)dA_q,\qquad dA_{\bar q}=C_S\,dA_q,\qquad dV=2\pi b\,dA_q\ \text{(integrated over the orbits)}. \tag{11.1}$$

**Lemma 11.1.** (i) *There is exactly one $\bar q$-harmonic function $\bar\rho$ on $\mathcal O$ with $\bar\rho=0$ on $\Gamma$, zero conormal derivative on $\sigma$, and $\bar\rho-\rho\to0$ at infinity. $\bar\rho>0$ on $\mathcal O\setminus\Gamma$, and $\bar\rho-\rho=O(1/r)$, $\nabla(\bar\rho-\rho)=O(1/r^2)$.*

(ii) *$\bar\rho\le4R$ on $B_R$ and $\bar\rho\le\rho+4R$ for $r\ge R$.*

(iii) *$d\bar\rho\ne0$ on $\Gamma$ (including the poles) and near infinity. $d\bar\rho$ has only finitely many zeros: $x_i$ in the interior of $\mathcal O$, of order $k_i\ge1$, and $y_j\in\sigma$ (not poles), of order $k'_j\ge1$.* Here the order is that of the zero of $d\bar Z/dw$, where $w$ is a local conformal coordinate for $\bar q$ (at $y_j$: a coordinate on the double across $\sigma$) and $\bar Z=\bar\rho+i\bar z$ a local holomorphic function with real part $\bar\rho$ (extended evenly across $\sigma$).

(iv) *Let*
$$\Lambda:=\max\big(1,\ \max_i\bar\rho(x_i),\ \max_j\bar\rho(y_j)\big). \tag{11.2}$$
*Then $\bar\rho\le\Lambda$ on $\sigma$, and $\{\bar\rho>\Lambda\}$ is mapped conformally and bijectively onto the half-plane $\{\rho>\Lambda\}$ by a function $\bar Z=\bar\rho+i\bar z$. So $\{\bar\rho>\Lambda\}$ with the flat measure $dx$ is $\mathbb R^3\setminus\{\rho\le\Lambda\}$.*

*Proof.* (i) Let $\mathsf H$ be the Hilbert space of functions $u'$ on $\mathcal O$ with $\int|\nabla u'|^2dA<\infty$, $u'=0$ on $\Gamma$ (Hardy's inequality near infinity). As in 5.1, $\bar\rho=\chi_c\rho+u'$ with a unique $u'\in\mathsf H$. For $r>R$, $\bar\rho-\rho$ is harmonic in $Z$, zero on the axis and of finite energy, which gives the decay. $\min(\bar\rho,0)$ is an admissible test function: on $\{\bar\rho<0\}$ we have $\rho<|u'|$ for large $r$, and $|\{\rho<|u'|\}|\le\int u'^2\rho^{-2}<\infty$. So $\min(\bar\rho,0)=0$, and $\bar\rho>0$ by the strong maximum principle. Uniqueness is clear from the maximum principle.

(ii) is the proof of the first part of Lemma 2.2(ii), which uses only the region $r>R$ and the maximum principle; outside, $\bar\rho-\rho$ is harmonic, $\le4R$ on $r=R$, $0$ on the axis and at infinity.

(iii) On $\Gamma$ this is the Hopf lemma. [At the points of $\Gamma\cap\partial B_R$, where $\bar q$ jumps, use a conformal coordinate $w$ of $\bar q$, extended by reflection across $\Gamma$. As in the proof of Lemma 2.3 ("$\partial B_R$") $w$ is smooth up to $\partial B_R$ from both sides and $dw\ne0$. In this coordinate $\bar\rho$ is a positive harmonic function that vanishes on a straight part of the boundary.] At a pole, $\sigma$ and $\Gamma$ are also orthogonal with respect to $\bar q$ (since $df=0$ on $\sigma$), so reflection across $\sigma$ in Fermi coordinates of $\bar q$ gives a half disc with a Lipschitz metric, and the Hopf lemma applies again. Zeros of $d\bar Z/dw$ are isolated, so their number is finite.

(iv) On the arc $\sigma_i$, $\bar\rho$ vanishes at the end points, so it has its maximum at an interior point, which is a critical point because the conormal derivative is $0$. Let $s>\Lambda$. The level set $\mathcal L_s=\{\bar\rho=s\}$ contains no critical point and no point of $\sigma\cup\Gamma$, and by (i) it consists, outside a compact set, of two ends that are asymptotic to the line $\rho=s$. Moving along the curves $\bar z=const$ one gets a homeomorphism $\mathcal L_s\to\mathcal L_{s'}$ for all $s,s'>\Lambda$ [these curves are the gradient lines of $\bar\rho$; $\bar Z$ is a local coordinate on $\{\bar\rho>\Lambda\}$, also at $\partial B_R$, where $\bar q$ jumps; the piece of such a curve in $\{s\le\bar\rho\le s'\}$ has the length $|s'-s|$ in the metric $|d\bar Z|^2$, which near infinity is comparable to $d\rho^2+dz^2$, so it cannot escape]. For large $s'$, $\mathcal L_{s'}$ is contained in $\{r>R\}$, where $\bar\rho=\rho+O(1/r)$; so it is a single curve on which the conjugate function $\bar z=z+O(1/r)$ is a coordinate with values in $\mathbb R$. $\square$

### 11.2 Mass formula
Put $Y=\bar\rho/b$, $U=\log Y$, as before, and
$$dx:=2\pi\bar\rho\,|\nabla\bar\rho|^2_{\bar q}\,dA_{\bar q},\qquad\text{so that for 1-forms}\quad \int|\zeta|^2dx=2\pi\int\bar\rho\,|\zeta|^2dA, \tag{11.3}$$
where on the left $|\zeta|$ is taken in the flat metric $|d\bar Z|^2=|\nabla\bar\rho|^2_{\bar q}\,\bar q$. (2.7) holds unchanged. Where $d\bar\rho\ne0$ let $\alpha=U-\log|\nabla\bar\rho|_{\bar q}$, i.e. $\bar q=e^{2\alpha-2U}|d\bar Z|^2$. $\bar\rho,U,\alpha$ are globally defined. On every component of $\Gamma$ we have $|\nabla b|=1$, because the action of $S^1$ is effective (also with respect to $\bar q$, since the normal derivative of $f$ vanishes on $\Gamma$); so $\alpha=0$ on $\Gamma$, as in Section 2.

**Lemma 11.2.** *The mass formula (2.8) holds with $4\pi^2\varrho$ replaced by*
$$2\mathsf P+8\pi^2\sum_{l}\Big(1-\frac1{p_l}\Big)\bar\rho(e_l),\qquad \mathsf P:=4\pi^2\sum_ik_i\,\bar\rho(x_i)+2\pi^2\sum_jk'_j\,\bar\rho(y_j) . \tag{11.4}$$

*Proof.* The vector field $X=4\nabla U-2\nabla\alpha+2\alpha\nabla\log\bar\rho$ is defined on $\mathcal O$ without the critical points, and the local computation in the proof of Lemma 2.3 is valid there, including the fluxes at infinity, at the axis, at $\Sigma$ and at $\partial B_R$. It remains to compute the flux at the critical points. Let $x_i$ be an interior critical point with $x_i\notin\partial B_R$, which is not an exceptional point. With a smooth conformal coordinate $w$ of $\bar q$, $\bar Z-\bar Z(x_i)=c''w^{k_i+1}(1+O(w))$ and $\bar q=e^{2\bar\sigma}|dw|^2$, so $\alpha=U+\bar\sigma-\log|d\bar Z/dw|=-k_i\log|w|+\alpha'$ with a Lipschitz function $\alpha'$ of $w$. The flux of a 1-form $\zeta$ through a curve is $2\pi\int\bar\rho\,\zeta(n)dl$ in any conformal metric. So the flux of $X$ out of $\{|w|<\epsilon\}$ is $2\pi\bar\rho(x_i)\cdot2\pi\epsilon\cdot\frac{2k_i}\epsilon+o(1)=8\pi^2k_i\bar\rho(x_i)+o(1)$, and $\int\mathrm{div}X\,dx$ contains the term $-8\pi^2k_i\bar\rho(x_i)$. At $y_j$ one has the same expansion on a half disc, which gives $-4\pi^2k'_j\bar\rho(y_j)$. (For a single slit, the tip has $k'=1$, $\bar\rho=\varrho$.) At the poles there is no contribution: in Fermi coordinates of $\bar q$ based on $\sigma$, even reflection across $\sigma$ shows that $\bar\rho$ is $C^{1,\alpha'}$ with $d\bar\rho\neq0$, and $|\nabla U|+|\nabla\alpha|+|\alpha|/\bar\rho$ is $O(\epsilon^{\alpha'-1})$ at distance $\epsilon$ from the pole, so the flux through a small arc around the pole is $O(\epsilon^{1+\alpha'})$. At an exceptional point $e_l$ see (9.1); if $e_l$ is also a critical point $x_i$ (in the conformal coordinate $w=\bar w^{p_l}$ of the quotient), then $|d\bar Z/d\bar w|\sim|\bar w|^{p_l(k_i+1)-1}$ and the flux is $8\pi^2\big(k_i+1-\frac1{p_l}\big)\bar\rho(e_l)$. This is the sum of the two terms in (11.4).

If $x_i\in\partial B_R$, let $w$ be a conformal coordinate of $\bar q$ near $x_i$. As in the proof of Lemma 2.3 ("$\partial B_R$"), $w$ is smooth up to $\partial B_R$ from both sides, $dw\ne0$ there, and $\bar q=e^{2\bar\sigma}|dw|^2$ with $\bar\sigma$ continuous and smooth up to $\partial B_R$ on both sides (the tangential parts of $\bar q$ from both sides agree). So $\alpha=-k_i\log|w|+\alpha'$ with a Lipschitz function $\alpha'$, and the flux is the same; the integrand of the term at $\partial B_R$ in (2.8) is bounded. $\square$

*Remark.* The sign of the new terms is the favourable one. (Tests with $f=0$: quotients of Brill–Lindquist data, `code/check_cone_point.py`; Misner's wormhole, `code/check_handle.py`.)

### 11.3 Statements of Part I that carry over
* **Proposition 3.1.** The computation is pointwise, and the boundary terms are the same. With Lemma 11.2 (the terms with $\bar\rho(e_l)$ are nonnegative and are dropped) and $e^UdA=2\pi\bar\rho\,dl$ on $\Sigma$ ($l$ = $q$-arc length on $\sigma$),
$$16\pi m\ \ge\int\Big[2|\nabla U|^2-2\ell(S)|\nabla\Xi|^2+\frac{2|\omega|^2}{b^4}+\frac{2(|d\chi|^2+|d\psi|^2)}{b^2}\Big]dx+2\mathsf P-4\pi\oint_\sigma\bar\rho\,H^+dl-\mathrm{err}_R-\mathrm{err}_{\varepsilon_1} . \tag{11.5}$$
* **Section 4 and Theorem 4.1** (existence). The definition of the coupling uses only $\bar\rho\le4R$ on $B_R$. In Section 5 the function $\bar\rho$ is constructed as in Lemma 11.1(i), with the continuity in the energy norm given in 5.1. All other arguments of Section 5 are local: maximum principle at a point (Cases A–D; for the exceptional orbits see 9.2(a)), interior regularity, and regularity at $\Sigma$ (where local conformal coordinates of $q$ that make $\sigma$ straight replace $(\log r,\theta)$). At the zeros of $d\bar\rho$ nothing special happens, because $Y=\bar\rho/b$ is smooth and positive there, and because (5.5), (5.9) and (5.11) contain $\bar\rho_1,\bar\rho_2$ only polynomially: nowhere is anything divided by $|\nabla\bar\rho|$. So for all parameters as in Theorem 4.1 the system (S1)–(S3) has a solution.
* **Lemma 6.2, (6.4) and Lemma 6.3** and their proofs do not change. (They use (3.6), (2.7), 1.5, and $\bar\rho\le4R$; in Lemma 6.2(ii) the boundary term is $\le CT\mathcal M\oint_\sigma\bar\rho\,dl\le CT\mathcal MR$. $\{f>t\}$ contains a neighbourhood of all components of $\Sigma$.)

From now on $(f,\bar\rho)$ is a solution of (S1)–(S3). As in 6.1,
$$\mathcal E+\int\Big[\frac{2|\omega|^2}{b^4}+\frac{2(|d\chi|^2+|d\psi|^2)}{b^2}\Big]dx+2\mathsf P\ \le\ 16\pi m+5\mathcal A_{ax}+5\mathcal A_r+4\pi\oint_\sigma\bar\rho H^+dl+\mathrm{err}_R+\mathrm{err}_{\varepsilon_1} . \tag{11.6}$$

### 11.4 Cut-off near the axis
**Lemma 11.3.** $\mathcal A_{ax}\le C\big(\frac{\lambda_1}{j_a}\big)^2(j_aR+\mathcal E)$.

*Proof.* As in the proof of Lemma 6.1 one has to bound $\int_{\Omega_a}\bar\rho^{-2}dx$, $\Omega_a=\{\mathsf w>0,e^{-2j_a}\le b\le e^{-j_a}\}\subset B_{R/4}$. Instead of the lines $\bar z=const$ I use the gradient lines of $\bar\rho$. Follow the gradient line (the curve $\bar z=const$) through a point $x\in\mathcal O\setminus\Gamma$ downwards. It does not go to infinity, because its length in the metric $|d\bar Z|^2$ is at most $\bar\rho(x)$, and this metric is comparable to $d\rho^2+dz^2$ near infinity; it does not end on $\sigma$, because $\nabla\bar\rho$ is tangential there. So, except for finitely many lines that end at critical points, it ends at a point $p\in\Gamma$. Hence almost every point of $\mathcal O$ is on exactly one of the lines $\ell_p$, $p\in\Gamma$, and the flat area element is $d\bar\rho\,d\mathsf m(p)$ with $d\mathsf m=|\nabla\bar\rho|_{\bar q}dl_{\bar q}$ on $\Gamma$. On $\ell_p$ with the parameter $t=\log\bar\rho$ the argument of Lemma 6.1 applies: two points of $\Omega_a\cap\ell_p$ satisfy $t_2-t_1\le2j_a+\mathcal E_p$, $\mathcal E_p=\int_{\ell_p}\bar\rho|\partial_{\bar\rho}U|^2d\bar\rho$. So
$$\int_{\Omega_a}\bar\rho^{-2}dx\le4\pi j_a\,\mathsf m(\Gamma')+\mathcal E,\qquad\Gamma'=\{p\in\Gamma:\ell_p\cap B_{R/4}\ne\emptyset\}.$$
Let $R'\in(2R,3R)$. The lines $\ell_p$ with $p\in B_{R'}$ have total measure $\int_{\Gamma\cap B_{R'}}d\mathsf m=\int_{\partial B_{R'}}\partial_n\bar\rho\,dl$ (divergence theorem), and the measure of the lines that enter $B_{R'}$ from outside is at most $\int_{\partial B_{R'}}|\nabla\bar\rho|dl$. So $\mathsf m(\Gamma')\le2\int_{\partial B_{R'}}|\nabla\bar\rho|dl$. Here $\bar q=q$ is conformal to $d\rho^2+dz^2$, $\bar\rho\le8R$ for $r\le4R$, and $\bar\rho=0$ on the axis. Caccioppoli's inequality gives $\int_{2R<r<3R}|\nabla\bar\rho|^2dA\le CR^{-2}\int_{R<r<4R}\bar\rho^2d\rho dz\le CR^2$. So for some $R'$ we have $\int_{\partial B_{R'}}|\nabla\bar\rho|dl\le CR$, and $\mathsf m(\Gamma')\le CR$. $\square$


### 11.5 The boundary term
In Part I the term $\oint_\sigma\bar\rho H^+dl$ was made small by showing that the slit closes. For general $M$ I use the following estimate instead. ($l$ and $dA_q$ refer to $q$; indices $1,2$ to the frame of 2.1.)

**Proposition 11.4.** *Let $\delta<1<\mathcal M$ and $\varepsilon_2\le\varepsilon_2^0(\delta,\mathcal M)$ (Lemma 6.3). For every $C'\ge1$ and $\mathsf h\in(0,1)$ there is $T_0$, depending only on the data and on $\delta,\mathcal M,C',\mathsf h$, such that the following holds for $T\ge T_0$ and all values of the later parameters with $R_3\ge C$: if $\mathcal A_{ax}\le1$ and $\mathcal E\le C'\Lambda$, then*
$$\oint_\sigma\bar\rho\,H^+dl\le\mathsf h\,\Lambda .$$

*Proof. Step 1: the region $\{f>T-1\}$ has small area in the metric $|d\bar Z|^2$.* Let $\mathcal M'>1$ be a number to be chosen, $T\ge t_*+2$, and
$$u=\max\Big\{\frac{(f-t_*)^+}{T-t_*},\ \min\Big(1,\big(\tfrac{4U}{\log\mathcal M'}-1\big)^+\Big)\Big\},\qquad\varepsilon_c:=\int|\nabla u|^2dx .$$
$u=1$ where $U\ge\frac12\log\mathcal M'$, and $u=0$ near infinity. As in the proof of Lemma 6.4, now with $Y\le\mathcal M'^{1/2}$ where the first function counts,
$$\varepsilon_c\le\frac{\mathcal M'^{1/2}\Phi_0}{\delta(T-t_*)}+\frac{16\,\mathcal E}{(\log\mathcal M')^2} . \tag{11.7}$$
*Claim:* with an absolute constant $C$,
$$\mathsf A:=\int_{\{f>T-1\}}|\nabla\bar\rho|^2dA\ \le\ \int_{\{u\ge1/2\}}|\nabla\bar\rho|^2dA\ \le\ C\Big(\Lambda\varepsilon_c+\frac{\varepsilon_c^3}\Lambda\Big). \tag{11.8}$$
The first inequality holds because $T\ge t_*+2$. On $\{\bar\rho>\Lambda\}$, which is $\{\rho>\Lambda\}\subset\mathbb R^3$ by Lemma 11.1(iv), we have the Sobolev inequality $\|u\|_{L^6}^2\le C\int|\nabla u|^2dx$ [extend $u$ to $\{\rho<\Lambda\}$ by $u(\Lambda^2/\rho,z)$; this at most doubles the Dirichlet integral]. So the flat volume of $\{u\ge\frac14,\bar\rho>\Lambda\}$ is $\le C\varepsilon_c^3$, and
$$\int_{\{u\ge1/4,\ \bar\rho>2\Lambda\}}|\nabla\bar\rho|^2dA=\int_{\{u\ge1/4,\ \rho>2\Lambda\}}d\rho\,dz\le\frac{C\varepsilon_c^3}\Lambda .$$
For $\bar\rho\le2\Lambda$ use Caccioppoli's inequality. Let $\tilde\zeta=(2\min(1,2u)-1)^+$; it is $1$ where $u\ge\frac12$, $0$ where $u\le\frac14$, and $|\nabla\tilde\zeta|\le4|\nabla u|$. Let $\theta_0(\bar\rho)$ be a Lipschitz function, $=1$ for $\bar\rho\le2\Lambda$, $=0$ for $\bar\rho\ge4\Lambda$, $|\theta_0'|\le\frac1{2\Lambda}$. The function $\tilde\zeta^2\theta_0(\bar\rho)\bar\rho$ has bounded support and vanishes on $\Gamma$, and the conormal derivative of $\bar\rho$ is $0$ on $\sigma$. So
$$0=\int\tilde\zeta^2(\theta_0\bar\rho)'|\nabla\bar\rho|^2dA+2\int\tilde\zeta\,\theta_0\,\bar\rho\,\langle\nabla\tilde\zeta,\nabla\bar\rho\rangle dA ,$$
$(\theta_0\bar\rho)'=1$ for $\bar\rho\leq2\Lambda$ and $|(\theta_0\bar\rho)'|\le3$ else. Hence
$$\int_{\{\bar\rho\le2\Lambda\}}\tilde\zeta^2|\nabla\bar\rho|^2dA\le C\int_{\{2\Lambda<\bar\rho<4\Lambda\}}\tilde\zeta^2|\nabla\bar\rho|^2dA+C\int_{\{\bar\rho\le4\Lambda\}}\bar\rho^2|\nabla\tilde\zeta|^2dA\le\frac{C\varepsilon_c^3}\Lambda+C\Lambda\varepsilon_c ,$$
because $\bar\rho^2|\nabla\tilde\zeta|^2dA\le4\Lambda\cdot16\,\bar\rho|\nabla u|^2dA$ and (11.3). This proves (11.8).

*Step 2: the length of the level curves of $f$ near $\Sigma$.* Let $\delta''\in(0,\Lambda]$, $s_j=\delta''(\frac12+2^{-j-1})$, and let $\theta_j(\bar\rho)$, $j\ge0$, be the piecewise linear function with $\theta_j=1$ for $\bar\rho\ge s_j$, $\theta_j=0$ for $\bar\rho\le s_{j+1}$. So $|\theta_j'|\le2^{j+2}/\delta''$, $\bar\rho\ge\frac12\delta''$ on the support of $\theta_j$, and $\theta_{j+1}=1$ there. Let $F_1=\min(1,(f-T+1)^+)$ and
$$X_j=\int_{\{T-1<f<T\}}\frac{S^2}{NW}\,\theta_j(\bar\rho)\,dA_q=\int_{T-1}^Tdt\int_{\{f=t\}}\frac SW\,\theta_j(\bar\rho)\,dl .$$
*Claim:* there is $C_{13}=C_{13}(\text{data},\delta,\mathcal M)$ with
$$X_0\le C_{13}\Big[1+\frac{\mathsf A}{\delta''^2}+\frac{\mathcal E+1}{\delta''}\Big]. \tag{11.9}$$
On $\mathcal O$ (3.6) reads $\mathrm{div}_q\big(b\frac SWe_1\big)=b\,\mathsf f$, $\mathsf f=\frac{C_S}W(\kappa f-(1-k)K^\varepsilon_{11})-k\frac SWn_1$. Multiply by $F_1\theta_j/b$ and integrate. On $\sigma$ $e_1$ is the outer normal of $\mathcal O$ (where $S>0$), $\theta_j=0$ near $\Gamma$, and $F_1=0$ near $\partial B_R$. With $f_1=S/N$ one gets
$$X_j=\oint_\sigma\theta_j\frac SWdl-\int F_1\frac SW\,\theta_j'\,\bar\rho_1\,dA_q+\int F_1\frac SW\,\theta_j\,\frac{b_1}b\,dA_q-\int F_1\theta_j\,\mathsf f\,dA_q,\qquad b_1:=e_1(b) . \tag{11.10}$$
The point is that $\log b=\log\bar\rho-U$, so
$$\frac{b_1}b=\frac{\bar\rho_1}{\bar\rho}-U_1 ,$$
and both terms are controlled by energies. Since $C_S\le\sqrt c\,W$, $S^2C_S/W^2\le\sqrt c\,S^2/W$, and $\frac{S^2}W=N\cdot\frac{S^2}{NW}\le3\mathcal M\frac{S^2}{NW}$; so by the Cauchy–Schwarz inequality, for every function $\zeta$,
$$\int_{\{f>T-1\}}\frac SW\theta_j|\zeta|\,dA_q\le\Big(\int_{\{f>T-1\}}\frac{\zeta^2}{C_S}dA_q\Big)^{1/2}\big(4\mathcal MX_{j+1}\big)^{1/2} . \tag{11.11}$$
($S=0$ almost everywhere on $\{f=T\}\setminus\Sigma$.) The terms in (11.10) are estimated as follows.

* The first term is $\le\sqrt c\,|\sigma|\le C$.
* $\bar\rho_1$-terms: $|\theta_j'|+\theta_j/\bar\rho\le2^{j+3}/\delta''$ on $\mathrm{supp}\,\theta_j$, and $\int_{\{f>T-1\}}\bar\rho_1^2/C_S\,dA_q\le\mathsf A$ by (11.1). With (11.11) (and $\theta_{j}$ replaced by $\mathbf 1_{\mathrm{supp}\theta_j}\leq\theta_{j+1}$) they are $\le C\frac{2^j}{\delta''}(\mathsf A\,\mathcal MX_{j+1})^{1/2}$.
* $U_1$-terms, including the part $2k\frac SW|U_1|$ from $|n_1|\le2\cdot\mathbf 1_{\{\mathsf w>0\}}|U_1|+\mathsf w|e_1\lambda_{ax}|+\mathsf w|e_1\lambda_r|$: since $2\pi\int\bar\rho\,U_1^2/C_S\,dA_q\le\mathcal E$ and $\bar\rho\ge\frac12\delta''$, they are $\le C\big(\frac{\mathcal E}{\delta''}\mathcal MX_{j+1}\big)^{1/2}$.
* $\lambda_{ax}$-term: in the same way $\le C\big(\frac{\mathcal A_{ax}}{\delta''}\mathcal MX_{j+1}\big)^{1/2}$.
* $\lambda_r$-term: $\le C\lambda_1\varepsilon_2\int_{\{f>T-1,\,r\ge R_3\}}\frac{dA_q}r$. On $\{b\ge1\}$ $dA_q\le dV/2\pi$, which gives at most $C\lambda_1A_0$ by Lemma 6.3. The set $\{b<1,\,R_3\le r\le R\}$ is contained in $\{\rho\le2\}$ (if $R_3\ge C$) and gives at most $C\lambda_1\varepsilon_2(1+\log\frac R{R_3})\le C\lambda_1$, as $\log\frac R{R_3}=\log4+\frac1{\varepsilon_2}$.
* $K$-term: $(1-k)\frac{C_S}W\le1.1$, so it is $\le C\int_{\{f>T-1\}}|K^\varepsilon|dA_q\le C(A_0+1)$; for $\{b<1\}$ use $|K|\le Cr^{-\vartheta}$, $\vartheta>1$.
* The term with $\kappa f\ge0$ has a negative sign in (11.10) and is dropped.

So $X_j\le\mathsf k_1+\mathsf k_22^jX_{j+1}^{1/2}$ with $\mathsf k_1=C(1+\lambda_1)(1+A_0)$, $\mathsf k_2^2=C\mathcal M\big[\frac{\mathsf A}{\delta''^2}+\frac{\mathcal E+1}{\delta''}\big]$. Hence $X_j\le\mathsf k_1+\frac18X_{j+1}+2\cdot4^j\mathsf k_2^2$, and by iteration
$$X_0\le\sum_{j\ge0}8^{-j}\big(\mathsf k_1+2\cdot4^j\mathsf k_2^2\big)+\limsup_{j\to\infty}8^{-j}X_j\le2\mathsf k_1+4\mathsf k_2^2 ,$$
because $X_j\le\int_{B_R}\frac{S^2}{NW}dA_q<\infty$ for the given solution. This is (11.9).

*Step 3: conclusion.* On $\sigma_i$ let $l\in[0,|\sigma_i|]$ be the arc length and $W_\sigma(l)=\int_0^lH^+dl'$. Extend $W_\sigma$ to a function on $\mathcal O$ that is bounded, has a bounded gradient with respect to $q$, and has its support in a collar of $\sigma$ (constant along the $q$-geodesics normal to $\sigma$, times a cut-off function of the distance). $W_\sigma$ depends only on the data. Let $\Theta=(\bar\rho-\delta'')^+$. Since $\bar\rho\le\Theta+\delta''$ and $\Theta=0$ at the poles, and $F_1=1$ on $\sigma$,
$$\oint_\sigma\bar\rho H^+dl\le C\delta''+\sum_i\int_{\sigma_i}\Theta\,dW_\sigma=C\delta''-\sum_i\int_{\sigma_i}F_1W_\sigma\,d\Theta=C\delta''\pm\int_{\mathcal O}d(F_1W_\sigma)\wedge d\Theta ,$$
by Stokes' theorem ($F_1$ has compact support in $\mathcal O$ and $\Theta=0$ near $\Gamma$). So
$$\oint_\sigma\bar\rho H^+dl\le C\delta''+(\mathsf D\,\mathsf A)^{1/2},\qquad\mathsf D=\int_{\{\bar\rho>\delta''\}}|\nabla(F_1W_\sigma)|^2dA . \tag{11.12}$$
By (11.1), $f_1^2/C_S\le\frac1\delta\frac{S^2}{NW}$, $C_S\le2+2\frac{S^2}W$, and since $|\nabla W_\sigma|_q\le C$ has its support in a fixed compact set,
$$\mathsf D\le C\int_{\{T-1<f<T,\bar\rho>\delta''\}}\frac{f_1^2}{C_S}dA_q+C\int_{\{f>T-1,\bar\rho>\delta''\}\cap\mathrm{supp}W_\sigma}C_S\,dA_q\le C\Big[1+\Big(\frac1\delta+\mathcal M\Big)X_0\Big].$$

Now choose the constants. Let $\delta''=\eta\Lambda$ with $\eta\in(0,1)$ such that $C\delta''\le\frac{\mathsf h}2\Lambda$ in (11.12). Let $\mathsf h'\in(0,\eta]$. By (11.7), $\mathcal E\le C'\Lambda$ and $\Lambda\ge1$, there are $\mathcal M'=\mathcal M'(C',\mathsf h')$ and then $T_0=T_0(\mathcal M',\delta,\Phi_0,t_*,\mathsf h')$ such that $\varepsilon_c\le\mathsf h'\Lambda$ for $T\ge T_0$. Then $\mathsf A\le C\mathsf h'\Lambda^2$ by (11.8), and (11.9) gives
$$X_0\le C_{13}\Big[1+\frac{C\mathsf h'}{\eta^2}+\frac{2C'}\eta\Big]\le C(\text{data},\delta,\mathcal M,C',\eta) .$$
So $\mathsf D\le C_{14}(\text{data},\delta,\mathcal M,C',\eta)$, independent of $\mathsf h'$ and $\Lambda$, and $(\mathsf D\mathsf A)^{1/2}\le(C_{14}C\mathsf h')^{1/2}\Lambda$. Choose $\mathsf h'$ so small that this is $\le\frac{\mathsf h}2\Lambda$. $\square$

*Remarks.* (1) All estimates are homogeneous in $\Lambda$; this is what makes it possible to use the proposition before a bound for $\mathcal E$ and $\Lambda$ is known. (2) It is not claimed that $\max_\sigma\bar\rho\to0$. (3) The proof does not work for a toroidal component of $\Sigma$, because then $W_\sigma$ is not single-valued on $\sigma_i$. This is why 10.2 is needed.


### 11.6 Choice of the parameters
**Proposition 11.5.** *For all sufficiently large $n\in\mathbb N$ there are parameters with $\delta_n=\frac1n$, $\mathcal M_n=e^n$, $j_{a,n}\to\infty$, $\gamma_n\to\infty$, such that for the solutions of (S1)–(S3), as $n\to\infty$:*

(a) $\mathcal E\le16\pi m^++3$, $\mathsf P\le C$, $\lambda_E=0$;

(b) $\displaystyle16\pi m+o(1)\ge\int\Big[2\mathsf a_n|\nabla U_n|^2+\frac{2|\omega|^2}{b^4}+\frac{2(|d\chi|^2+|d\psi|^2)}{b^2}\Big]dx+2\mathsf P_n,\qquad\mathsf a_n=1-\ell(S)(1+\tfrac1n)(1-\mathsf w\mathsf g)^2\in[\tfrac12,1];$

(c) *for the function $u_n$ of $r$ with $u_n=1$ for $r\le R_1$, $u_n=0$ for $r\ge R_3$, $u_n=\log(R_3/r)/\log(R_3/R_1)$ in between, and $L_n:=n\,e^n$,*
$$\int_{\{\bar\rho\le L_n\}}|\nabla u_n|^2dx\to0,\qquad\int_{\{\bar\rho\le L_n,\ u_n<1\}}\Big[\frac{|\omega|^2}{b^4}+\frac{|d\chi|^2+|d\psi|^2}{b^2}\Big]dx\to0 .$$

*Proof.* The proof of Proposition 6.5 is modified as follows. The order of the choices is again $\delta,\mathcal M$; $\varepsilon_2\le\min(\varepsilon_2^0,\frac1n)$; $T$; $R_1,R_3,R$; $j_a$; $\gamma$; $\varepsilon_1$; and $\mathsf h=\mathsf h_n\le n^{-3}$ is a small number.

*$T$:* let $T\ge T_0(\delta,\mathcal M,C_{12},\mathsf h)$ from Proposition 11.4, with a constant $C_{12}$ depending on the data only, which is defined below.

*$R_1,R_3$:* The inequality that replaces (6.9) is: for $L'\ge1$, $R'\ge R_1\ge2R_*$ and $R\le R_1^2$,
$$\int_{\{R'\le r\le2R',\ \bar\rho\le L'\}}YC_S\,dV\le C_{10}R'^2,\qquad C_{10}=C\big(L'+T^2\mathcal M^2(\mathcal E+\mathcal A_{ax}+L'+1)\big) . \tag{11.13}$$
For $R'\ge R$ it is clear, since $S=0$ and $\int Y\,dV=2\pi\int\bar\rho\,dA_q\le CL'R'^2$. Let $R'<R$. Apply Lemma 6.2(i) with $\zeta=\zeta'(\bar\rho)\zeta''(r)$, $\zeta'=1$ on $[0,L']$, $\zeta'=0$ on $[2L',\infty)$, $\zeta''=1$ on $[R',2R']$, $\zeta''=0$ outside $[\frac{R'}2,4R']$. By (2.7) and (11.3)
$$\int\zeta_1^2\frac Y{C_S}dV\le2\int\zeta''^2|\nabla\zeta'(\bar\rho)|^2dx+\frac C{R'^2}\int_{\{r\le4R',\bar\rho\le2L'\}}Y\,dV\le\frac C{L'}\int_{\{r\le4R,\ \bar\rho\le2L'\}}|\nabla\bar\rho|^2dA+CL' ,$$
and with the test function $\min(\bar\rho,2L')$ on $B_{R''}$, $R''\in(4R,5R)$, the last integral is $\le2L'\int_{\partial B_{R''}}|\nabla\bar\rho|dl\le CL'R$ for a suitable $R''$ (as in the proof of Lemma 11.3). So $\int\zeta_1^2\frac Y{C_S}dV\le C(R+L')\le C(1+L')R'^2$, and (11.13) follows from Lemma 6.2(i) and $C_S\le2+2S^2/W$.

Let $C_{10}^{(n)}$ be the value of $C_{10}$ for $L'=L_n$ and $\mathcal E+\mathcal A_{ax}=16\pi m^++4$. Put $R_3=R_1e^{C_{10}^{(n)}/\mathsf h}$, so that $R=4R_1e^{C_{10}^{(n)}/\mathsf h+1/\varepsilon_2}$, and choose $R_1\ge2R_*$ so large that $R\le R_1^2$, $C_{10}^{(n)}R_1^{2-2\vartheta}\le\mathsf h$, $CR_1^{3-2\vartheta}\le\mathsf h$ (for $\mathrm{err}_R$), and that the factor in (6.4) satisfies $C(\lambda_1\varepsilon_2T\mathcal M/R_3)^2(1+e^{1/\varepsilon_2}R_3)\le\mathsf h$.

*$j_a$, $\gamma$, $\varepsilon_1$:* as in Proposition 6.5; the crude bound is now $\oint_\sigma\bar\rho H^+dl\le C\max_\sigma\bar\rho\le CR$, and Lemma 11.3 replaces Lemma 6.1. This gives $\mathcal A_{ax}\le\mathsf h$ and $\mathrm{err}_{\varepsilon_1}\le\mathsf h(1+\mathcal E+\mathcal A_{ax})$.

*Conclusion.* By (11.6), (6.4) and $\oint_\sigma\bar\rho H^+dl\le C\max_\sigma\bar\rho\le C\Lambda$,
$$\mathcal E+\int[\dots]dx+2\mathsf P\le16\pi m+C\mathsf h(1+\mathcal E)+4\pi\oint_\sigma\bar\rho H^+dl\le C\Lambda+C\mathsf h\,\mathcal E ,$$
so $\mathcal E\le C_{12}\Lambda$ with $C_{12}=C_{12}(\text{data})$. Hence Proposition 11.4 applies, and $\oint_\sigma\bar\rho H^+dl\le\mathsf h\Lambda$. By (11.2), (11.4) $\Lambda\le1+\frac{\mathsf P}{2\pi^2}$. Therefore
$$\mathcal E+\int[\dots]dx+2\mathsf P\le16\pi m+C\mathsf h(1+\mathcal E+\mathsf P),$$
which gives (a) for large $n$ [$\lambda_E=0$, since $\mathcal E'\le\mathcal E\le\frac12\mathcal E_1$], and then $\Lambda\le C$ and $\oint_\sigma\bar\rho H^+dl\to0$. (b) follows from (11.5) as in Proposition 6.5. (c) also is proved as there, with (11.13) for $L'=L_n$ summed over $R'=2^jR_1$. $\square$

## 12. The universal cover of the doubled orbit surface

The harmonic function $\bar\rho$ of Section 11 has critical points, and the flat metric $|d\bar Z|^2$ is branched there. This section shows that the terms $\mathsf P$ in (11.5) are exactly what is needed to pass to a map on the *unbranched* half-plane that is the universal cover of $\mathcal O$, doubled across $\Sigma$.

### 12.1 Double and universal cover
Let $\mathcal O$, $\hat{\mathcal O}$, $\Gamma$, $\sigma$, $\bar q$, $\bar\rho$ be as in Section 11 for a fixed solution. Only the conformal structure of $\bar q$ matters; $|\zeta|^2dA$ is the two-dimensional Dirichlet density of a 1-form $\zeta$, and $\int|\zeta|^2dx=2\pi\int\bar\rho|\zeta|^2dA$ by (11.3).

Let $\mathcal O_d$ be the double of $\mathcal O$ across $\sigma$: two copies $\mathcal O,\mathcal O^*$ glued along $\sigma$, with the reflected conformal structure on $\mathcal O^*$; $\varphi:\mathcal O_d\to\mathcal O$ is the folding map and $\mathfrak r$ the reflection. (At the poles $\sigma$ and $\Gamma$ meet at right angles, so the two copies fit together to a half disc.) $\hat{\mathcal O}_d=\mathcal O_d\cup\{\infty,\infty^*\}$ is a compact connected oriented Riemann surface with boundary; the boundary is not empty and consists of axis points and of $\infty,\infty^*$. The function $\bar\rho\circ\varphi$, again denoted by $\bar\rho$, is harmonic on $\mathcal O_d$, since its conormal derivative on $\sigma$ vanishes. It is positive in the interior and zero on the axis.

Let $\pi:\mathcal S\to\hat{\mathcal O}_d$ be the universal cover, $G$ the group of deck transformations, $\pi'=\varphi\circ\pi$. The interior of $\mathcal S$ is simply connected and has a non-empty (analytic) boundary, so it is conformally equivalent to $\mathsf H=\{w=x+iy:y>0\}$, and $\partial\mathcal S$ becomes an open subset $\mathcal D$ of $\partial\mathsf H=\mathbb R\cup\{\infty\}$. $G$ acts on $\mathsf H\cup\mathcal D$ freely and properly discontinuously by Möbius transformations. Let $\mathsf E=\pi^{-1}\{\infty,\infty^*\}\subset\mathcal D$ (the lifts of the ends); it is a closed discrete subset of $\mathcal D$. Choose $w$ such that a lift $\infty_0$ of $\infty$ is $w=\infty$. So the *limit set* $\partial\mathsf H\setminus\mathcal D$ and $\mathsf E\setminus\{\infty_0\}$ are bounded subsets of $\mathbb R$. For $e\in\mathsf E$ let $K_e$ be the positive harmonic function on $\mathsf H$ that vanishes on $\partial\mathsf H\setminus\{e\}$, normalized by $K_e/(\bar\rho\circ\pi)\to1$ at $e$. After a scaling of $w$
$$K_{\infty_0}=y,\qquad K_e=\frac{\varkappa_e\,y}{|w-e|^2}\quad(e\ne\infty_0),\quad\varkappa_e>0,\qquad K_{ge}\circ g=K_e\quad(g\in G) . \tag{12.1}$$

**Lemma 12.1.** $\bar\rho\circ\pi=\sum_{e\in\mathsf E}K_e$, *with locally uniform convergence of all derivatives on $\mathsf H\cup(\mathcal D\setminus\mathsf E)$, and $\sum_{e\neq\infty_0}\varkappa_e<\infty$.*

*Proof.* The positive harmonic function $\bar\rho\circ\pi$ has a representation $a\,y+\int_{\mathbb R}\frac{y}{|w-t|^2}d\mu(t)$ with a positive measure $\mu$. On $\mathcal D\setminus\mathsf E$ it vanishes continuously, so $\mu=0$ there; at $e\in\mathsf E$ the normalization gives the atom $\varkappa_e$, and $a=1$. So $\bar\rho\circ\pi=\sum_eK_e+h$, where $h\geq 0$ is the Poisson integral of the restriction of $\mu$ to the limit set, which is compact in $\mathbb R$. $h$ is $G$-invariant, because $\bar\rho\circ\pi$ and $\sum K_e$ are, and it vanishes continuously on all of $\mathcal D$, including $\mathsf E$. So $h$ defines a continuous function on the compact surface $\hat{\mathcal O}_d$, harmonic inside and zero on the boundary; hence $h=0$. The series converges at $w=i$, so $\sum\varkappa_e<\infty$ since $\mathsf E\setminus\{\infty_0\}$ is bounded; the rest follows from the explicit form of $K_e$. $\square$

**Unfolding.** Let $\Theta\,dA\ge0$ be a measurable density on $\mathcal O$. Then
$$\int_{\mathsf H}y\;\pi'^*(\Theta\,dA)=\int_{\mathcal O}\bar\rho\,\Theta\,dA . \tag{12.2}$$
More generally, let $\Theta_e$, $e\in\mathsf E$, be nonnegative densities on $\mathsf H$ with $g^*\Theta_{ge}=\Theta_e$ for $g\in G$ and $\tilde{\mathfrak r}^*\Theta_{\tilde{\mathfrak r}e}=\Theta_e$ for a lift $\tilde{\mathfrak r}$ of $\mathfrak r$. Then $\sum_e\Theta_e$ is the lift of a density on $\mathcal O_d$, and
$$2\int_{\mathsf H}\Theta_{\infty_0}=\int_{\mathcal O_d}\sum_{e}\Theta_e . \tag{12.3}$$
Indeed, let $\mathcal P\subset\mathsf H$ be a fundamental domain of $G$. $\mathsf E$ consists of the two orbits $G\infty_0$ and $G\tilde{\mathfrak r}\infty_0$ (the lifts of $\infty$ and of $\infty^*$), and $G$ acts freely. So $\int_{\mathcal P}\sum_{g}\Theta_{g\infty_0}=\sum_g\int_{g^{-1}\mathcal P}\Theta_{\infty_0}=\int_{\mathsf H}\Theta_{\infty_0}$, and the second orbit contributes $\int_{\mathsf H}\Theta_{\tilde{\mathfrak r}\infty_0}=\int_{\mathsf H}\Theta_{\infty_0}$. (12.2) is the case $\Theta_e=K_e\,\pi'^*(\Theta dA)$, by Lemma 12.1. ($\tilde{\mathfrak r}$ is an anticonformal automorphism of $\mathsf H$ and $K_{\tilde{\mathfrak r}e}\circ\tilde{\mathfrak r}=K_e$.)

### 12.2 The identity
Let $\ell_e=\log\frac{\bar\rho\circ\pi}{K_e}\ge0$ (not to be confused with the function $\ell(S)$ of Section 3) and
$$\ell=\ell_{\infty_0}=\log\frac{\bar\rho\circ\pi}y=\log\Big(1+\sum_{e\ne\infty_0}\frac{\varkappa_e}{|w-e|^2}\Big) . \tag{12.4}$$

**Proposition 12.2.** (a) $\displaystyle2\pi\int_{\mathsf H}y\,|\nabla\ell|^2dA=\mathsf P$, *with $\mathsf P$ from (11.4).*

(b) *Let $U$ be a function on $\mathcal O$ with $\int|\nabla U|^2dx<\infty$, $\mathsf a:\mathcal O\to[0,1]$ measurable, and $U'=U\circ\pi'-\ell$. Then*
$$2\pi\int_{\mathsf H}y\,(\mathsf a\circ\pi')\,|\nabla U'|^2dA\ \le\ \int\mathsf a\,|\nabla U|^2dx+\mathsf P . $$

*Proof of (b) from (a).* $\sum_eK_e\nabla\ell_e=\sum_e\big(\frac{K_e}{\bar\rho}\nabla\bar\rho-\nabla K_e\big)=\nabla\bar\rho-\nabla\bar\rho=0$ by Lemma 12.1. Hence, pointwise,
$$\sum_eK_e\,|\nabla(U\circ\pi')-\nabla\ell_e|^2=\bar\rho\,|\nabla(U\circ\pi')|^2+\sum_eK_e|\nabla\ell_e|^2 . \tag{12.5}$$
Multiply by $2\pi\,\mathsf a\circ\pi'$ and apply (12.3) to $\Theta_e=2\pi(\mathsf a\circ\pi')K_e|\nabla(U\circ\pi')-\nabla\ell_e|^2dA$ and to $\Theta_e=2\pi(\mathsf a\circ\pi')K_e|\nabla\ell_e|^2dA$, and (12.2) to $\mathsf a|\nabla U|^2dA$. The left-hand side of (b) is equal to $\int\mathsf a|\nabla U|^2dx+2\pi\int_{\mathsf H}y(\mathsf a\circ\pi')|\nabla\ell|^2dA$. Use $\mathsf a\le1$ and (a).

*Proof of (a).* On $\mathsf H$ let
$$\Phi=-\log\big(y\,|\nabla\log(\bar\rho\circ\pi)|\big)=\log(\bar\rho\circ\pi)-\log y-\log|\nabla(\bar\rho\circ\pi)| .$$
$y\,|\nabla(\cdot)|$ is the norm of the gradient in the hyperbolic metric $y^{-2}|dw|^2$, which is invariant under $G$ (and under $\tilde{\mathfrak r}$). So $\Phi$ is a function on $\hat{\mathcal O}_d$. At a critical point $x$ of $\bar\rho$ of order $k_x$ it has the singularity $-k_x\log|w-x|$, because $|\nabla\bar\rho|=|\bar Z'|$ for a holomorphic function $\bar Z$ with real part $\bar\rho$. On $\mathcal D\setminus\mathsf E$ we have $\bar\rho\circ\pi=ye^\ell$ with $\ell$ smooth up to the boundary, and $y|\nabla\log(\bar\rho\circ\pi)|=|\nabla y+y\nabla\ell|$; hence $\Phi$ is smooth there and vanishes on the axis. Near $\infty_0$ (12.4) gives $\ell=O(|w|^{-2})$, $\nabla\ell=O(|w|^{-3})$, so $\Phi=O(|w|^{-2})$, $\nabla\Phi=O(|w|^{-3})$, and by invariance the same is true at the other ends in suitable coordinates. Since $\log|\bar Z'|$ is harmonic away from the critical points,
$$\Delta\Phi=y^{-2}-|\nabla\log\bar\rho|^2-2\pi\sum_xk_x\,\delta_x . \tag{12.6}$$
Multiply by $\bar\rho$ and integrate over $\hat{\mathcal O}_d$ without the half discs $\{|w|>R'\}$ around $\infty,\infty^*$. In Green's identity $\int(\bar\rho\,\Delta\Phi-\Phi\,\Delta\bar\rho)=\oint(\bar\rho\,\partial_n\Phi-\Phi\,\partial_n\bar\rho)$ the boundary terms on the axis are $0$, as $\bar\rho=\Phi=0$ there, and those on the half circles are $O(1/R')$. So with $R'\to\infty$
$$\int_{\mathcal O_d}\bar\rho\,\big(y^{-2}-|\nabla\log\bar\rho|^2\big)dA=2\pi\sum_{x\in\mathcal O_d}k_x\,\bar\rho(x) . \tag{12.7}$$
On the other hand, every $K_e$ is $y\circ g'$ with a conformal or anticonformal automorphism $g'$ of $\mathsf H$ (see (12.1)), so $|\nabla\log K_e|=1/y$. With $\sum_eK_e=\bar\rho$ and $\sum_e\nabla K_e=\nabla\bar\rho$ this gives
$$\sum_eK_e|\nabla\ell_e|^2=\sum_eK_e\,|\nabla\log\bar\rho-\nabla\log K_e|^2=\bar\rho\,\big(y^{-2}-|\nabla\log\bar\rho|^2\big) .$$
(So the integrand in (12.7) is nonnegative.) By (12.3), applied to $\Theta_e=K_e|\nabla\ell_e|^2dA$, the left-hand side of (12.7) is $2\int_{\mathsf H}y|\nabla\ell|^2dA$. The critical points of $\bar\rho$ on $\mathcal O_d$ are the $x_i$, $\mathfrak rx_i$ (order $k_i$) and the $y_j$ (order $k'_j$). So the right-hand side is $2\pi\big[2\sum_ik_i\bar\rho(x_i)+\sum_jk'_j\bar\rho(y_j)\big]=\frac{\mathsf P}\pi$. $\square$

(This proof was found by one of the AI reviewers. My original proof used an exhaustion of $\mathsf H$ by fundamental domains; it is longer, but shows that $\int_{\mathsf H}y|\nabla\ell|^2dA=2\pi\sum_{\tilde x}k_{\tilde x}\,y(\tilde x)$, summed over all lifts of the critical points, also for surfaces without the reflection $\mathfrak r$. The scripts test this form.)

(Numerical tests: annuli with one and with two ends, relative error about $10^{-8}$, `code/check_cover_identity.py`; free groups of rank 2, `code/check_cover_rank2.py`; surfaces with reflections and handles, `code/check_cover_reflections.py`.)


### 12.3 The part of the axis that is not controlled
The map that will be considered on $\mathsf H$ has constant axis values on each component of $\mathcal D\setminus\mathsf E$. There are infinitely many components in general. The following lemma shows that all but a bounded part of $\mathbb R$ is covered by boundedly many of them. Let
$$\mathsf H_e=\{w\in\mathsf H:|w-e|^2<\varkappa_e\}=\{K_e>K_{\infty_0}\}\quad(e\in\mathsf E\setminus\{\infty_0\}),\qquad\mathsf J=\text{closure of }\bigcup_{e}\,(e-\varkappa_e^{1/2},\,e+\varkappa_e^{1/2})\subset\mathbb R .$$

**Lemma 12.3.** *$\mathbb R\setminus\mathsf J\subset\mathcal D\setminus\mathsf E$. $\mathsf J$ is the union of at most $N_*$ disjoint compact intervals, of total length at most $C_*'\,\mathsf P$. Here $N_*=2-\chi(\hat{\mathcal O}_d)$ depends only on the topology of $M$, and $C'_*=3N_*/(2\pi(\log2)^2)$.*

*Proof. (a) Length of the intervals.* On $\mathsf H_e$ (12.4) gives $\ell\ge\log2$. In $\mathbb R^3$ with cylindrical coordinates $\rho=y$ along the axis $\mathbb R\ni x$, $\mathsf H_e$ is a ball of radius $\varkappa_e^{1/2}$ with centre on the axis, and $\int|\nabla\ell|^2dx'=2\pi\int y|\nabla\ell|^2dA=\mathsf P$ by Proposition 12.2 ($dx'$ the flat measure of $\mathbb R^3$); $\ell\to0$ at infinity. The capacity of a ball of radius $r$ is $4\pi r$. Hence $4\pi\varkappa_e^{1/2}(\log2)^2\le\mathsf P$.

*(b) A cell decomposition.* For $w\in\mathsf H\cup\mathcal D$ consider the numbers $\mathsf k_e(w)=K_e/(\bar\rho\circ\pi)\in[0,1]$, which are continuous on $\mathsf H\cup\mathcal D$ ($\mathsf k_e(e)=1$; on $\mathcal D\setminus\mathsf E$ take the quotients of the normal derivatives). By Lemma 12.1 $\sum_e\mathsf k_e=1$, and by Dini's theorem the convergence is locally uniform. So near each point only finitely many $\mathsf k_e$ are not smaller than half of the maximum, and the closed sets
$$\mathcal F_e=\{w\in\mathsf H\cup\mathcal D:\mathsf k_e(w)=\max_{e'}\mathsf k_{e'}(w)\}$$
form a locally finite covering with $g\mathcal F_e=\mathcal F_{ge}$, $\tilde{\mathfrak r}\mathcal F_e=\mathcal F_{\tilde{\mathfrak r}e}$. If $\overline{\mathcal P}$ is a compact fundamental domain, then $\mathcal F_{\infty_0}\cap g\overline{\mathcal P}\ne\emptyset$ only if $\overline{\mathcal P}\cap\mathcal F_{g^{-1}\infty_0}\neq\emptyset$, i.e. for finitely many $g$; so $\mathcal F_{\infty_0}$ is compact in $\mathsf H\cup\mathcal D$. By (12.1)
$$\mathcal F_{\infty_0}=\{\infty_0\}\cup\{x+iy\in\mathsf H\cup\mathcal D:\ y\ge\mathsf u(x)\},\qquad\mathsf u(x)=\max_{e}\big(\varkappa_e-(x-e)^2\big)_+^{1/2}. \tag{12.8}$$
If $x\in\mathbb R$ and $\mathsf u(x)=0$, then the vertical line above $x$ is contained in $\mathcal F_{\infty_0}$, and since $\mathcal F_{\infty_0}$ is compact in $\mathsf H\cup\mathcal D$, $x\in\mathcal D$; also $x\notin\mathsf E$, as $\varkappa_e>0$. Clearly $\{\mathsf u>0\}=\bigcup_e(e-\varkappa_e^{1/2},e+\varkappa_e^{1/2})$. This proves the first assertion. By the local finiteness and compactness, the graph of $\mathsf u$ over $\{\mathsf u>0\}$ consists of finitely many arcs of the circles $|w-e|^2=\varkappa_e$, and each circle contributes at most one arc, because two circles with centres on $\mathbb R$ meet at most once in $\mathsf H$. So $\mathsf J$, the closure of $\{\mathsf u>0\}$, is the union of finitely many, say $N_J$, disjoint compact intervals.

*(c) Euler characteristic.* Let $\mathcal G\subset\hat{\mathcal O}_d$ be the image of $\{w:\mathsf k_e(w)=\max\text{ for at least two }e\}$. It is a finite graph: outside its vertices it is locally a circular arc $\{K_e=K_{e'}\}$. Its edges are embedded open arcs that end in vertices. [An edge lifts to one of the finitely many arcs in the graph of $\mathsf u$. If $g\in G$ mapped a piece of the arc between $\mathcal F_{\infty_0}$ and $\mathcal F_e$ to a piece of the same arc and $g\ne1$, then $g\infty_0=e$ and $ge=\infty_0$, so $g^2=1$, which is impossible for the free action of the torsion-free group $G$.] The vertices are: $V_i$ interior points, at which at least three of the $\mathsf k_e$ are maximal; and $V_b$ points on the axis. All interior vertices have degree $\ge3$: every $\mathcal F_e$ is, up to a Möbius transformation, a region of the form (12.8), so near a point of $\mathsf H$ it is a sector with an opening angle in $(0,\pi]$; so the number of sectors at an interior vertex equals the number of the maximal $\mathsf k_e$. The vertices on the axis have degree $\ge1$. [They are the images of the end points of the intervals of $\mathsf J$ and, if two of the circles are tangent to each other at an interior point of $\mathsf J$, also of this point. The counting below includes such points.] The complement $\hat{\mathcal O}_d\setminus\mathcal G$ is the disjoint union of the images of the sets $\mathcal F^\circ_e=\mathcal F_e\setminus\bigcup_{e'\ne e}\mathcal F_{e'}$; since $\pi$ is injective on $\mathcal F_e^\circ$ and $\mathsf E/G$ has two elements, there are two such images ("faces"), which are exchanged by $\mathfrak r$. By (12.8) $\mathcal F_{\infty_0}$ is a closed disc, and $\mathcal F_{\infty_0}^\circ$ is this disc without the graph of $\mathsf u$ over $\mathsf J$, which consists of $N_J$ disjoint compact arcs with end points on the boundary $\mathbb R$. (End points on $\mathbb R$ belong to the arcs because there $\mathsf k_e=\mathsf k_{\infty_0}$ for a suitable $e$.)

I use the additive Euler characteristic $\chi_c$ (number of cells of even dimension minus number of cells of odd dimension, for finite unions of open cells; for compact spaces it is $\chi$). It gives
$$\chi(\hat{\mathcal O}_d)=2(1-N_J)+V_i+V_b-E_{\mathcal G},$$
$E_{\mathcal G}$ the number of edges. Every boundary circle of $\hat{\mathcal O}_d$ contains a vertex [otherwise it would lie in one face, and it would be a disjoint union of embedded open intervals of the kind described below]. Near a vertex on the axis the boundary of $\hat{\mathcal O}_d$ belongs, on each of the two sides, to one of the faces, and the boundary intervals of the two faces are: for each face $N_J$ intervals (the $N_J-1$ gaps between the intervals of $\mathsf J$, and the interval that contains $\infty$, resp. $\infty^*$). So $V_b=2N_J$, and $V_i-E_{\mathcal G}=\chi(\hat{\mathcal O}_d)-2$. Counting degrees, $2E_{\mathcal G}\ge3V_i+V_b$, hence
$$2N_J\le2E_{\mathcal G}-3V_i=2(2-\chi(\hat{\mathcal O}_d))-V_i ,\qquad N_J\le2-\chi(\hat{\mathcal O}_d)=N_*,$$
and $V_i\le2N_*$, $E_{\mathcal G}=V_i+N_*\le3N_*$. Each edge has two sides, and $\mathfrak r$ exchanges the two faces; so the number of arcs in the graph of $\mathsf u$ is $E_{\mathcal G}\le3N_*$. With (a), the total length of $\mathsf J$ is at most $3N_*\cdot2\max_e\varkappa_e^{1/2}\le3N_*\frac{\mathsf P}{2\pi(\log2)^2}$. $\square$

(Example: if $M$ is simply connected and $\Sigma$ connected, then $\hat{\mathcal O}_d$ is a disc, $\bar\rho\circ\pi=y(1+\varkappa/|w|^2)$, $N_*=1$ and the half circle over $\mathsf J=[-\varkappa^{1/2},\varkappa^{1/2}]$ is the lift of $\sigma$. In this case $w$ is the coordinate $i\,c'\Upsilon$ of the proof of Lemma 2.2.)

### 12.4 The map on the half-plane
Let $v,\chi,\psi$ be the potentials in the end, and let $\chi',\psi',v'$ be the functions on $\mathsf H$ with
$$d\chi'=\pi'^*d\chi,\qquad d\psi'=\pi'^*d\psi,\qquad dv'+\chi'd\psi'-\psi'd\chi'=\pi'^*\omega ,$$
which coincide with $\chi,\psi,v$ near $\infty_0$. They exist, because $\mathsf H$ is simply connected and $d\omega=2d\chi\wedge d\psi$. On $\mathbb R^3$ with cylindrical coordinates let $\rho=y$, $z=-x$ (so that $\rho+iz$ corresponds to $Z$ near $\infty_0$, and $\Gamma_\pm$ to large $\pm z$), and
$$\Psi'=(U',v',\chi',\psi'),\qquad U'=U\circ\pi'-\ell .$$

**Proposition 12.4.** (a) *$\Psi'\in\mathcal W$ (see 13.1). It has a constant axis value on each component of $\mathcal D\setminus\mathsf E$; the values on the two unbounded components of $\mathbb R\setminus\mathsf J$ are $c_\pm=(v_\pm,\chi_\pm,\psi_\pm)$ for $\pm z>0$. The function $b'=\rho\,e^{-U'}$ is $b\circ\pi'$.*

(b) *For measurable $\mathsf a:\mathcal O\to[0,1]$,*
$$\int_{\mathbb R^3}\Big[\mathsf a\circ\pi'\,|\nabla U'|^2+\frac{e^{4U'}}{\rho^4}|\omega'|^2+\frac{e^{2U'}}{\rho^2}\big(|d\chi'|^2+|d\psi'|^2\big)\Big]dx'\ \le\ \int\Big[\mathsf a|\nabla U|^2+\frac{|\omega|^2}{b^4}+\frac{|d\chi|^2+|d\psi|^2}{b^2}\Big]dx+\mathsf P .$$

(c) *$\|\ell\|_{L^6(\mathbb R^3)}\le C\,\mathsf P^{1/2}$ and $\|U'\|_{L^6(\mathbb R^3)}\le C\|\nabla U'\|_{L^2(\mathbb R^3)}$ with absolute constants.*

*Proof.* $\bar\rho\circ\pi'=\rho e^\ell$ and $U\circ\pi'=U'+\ell$, so $b\circ\pi'=\bar\rho\circ\pi'\,e^{-U\circ\pi'}=\rho e^{-U'}$. Now (b) is Proposition 12.2(b) for the first term, and (12.2) for the others: for instance $\int\frac{|\omega|^2}{b^4}dx=2\pi\int_{\mathcal O}\bar\rho\frac{|\omega|^2}{b^4}dA=2\pi\int_{\mathsf H}y\frac{|\pi'^*\omega|^2}{b'^4}dA$. The forms $d\chi',d\psi',\omega'$ vanish on $\mathcal D\setminus\mathsf E$, so $\chi',\psi'$, and then $v'$, are constant on its components. Near $\infty_0$ the map $\Psi'$ is $\Psi=(U,v,\chi,\psi)$ in the end, with $\ell\to0$.

(c) $\nabla\ell,\nabla U'\in L^2(\mathbb R^3)$, both functions are locally in $H^1$ outside the axis and tend to $0$ at infinity. The axis has zero capacity, so they are in $H^1_{loc}(\mathbb R^3)$ [first for the truncated functions $\max(-k,\min(\cdot,k))$, then $k\to\infty$], and the Sobolev inequality holds. This also completes the proof of $\Psi'\in\mathcal W$. $\square$

## 13. An energy bound that does not depend on the inner part of the axis

This section is about maps on $\mathbb R^3$ only; the data $(M,g,K,E,B)$ do not occur. It uses the elementary arguments of 7.1–7.3, which do not depend on Sections 1–6, and the methods of Section 8. Notation: $\Pi=\{\rho>0\}$, $u=U-\log\rho$, $\omega=dv+\chi d\psi-\psi d\chi$, target $\mathbb H$ as in 8.2, $s=\log\cot(\theta/2)$ and arcs as in 7.1, $e_{red}(\Psi)=|\nabla U|^2+e^{4u}|\omega|^2+e^{2u}(|\nabla\chi|^2+|\nabla\psi|^2)$, $8\pi I(\Psi)=\int e_{red}(\Psi)dx$. A map is written as $(U,v,\chi,\psi)$ or, as a map to $\mathbb H$, as $(u,v,\chi,\psi)$; the same letter is used for both.

### 13.1 Statement
For $c_-,c_+\in\mathbb R^3$, $c_\pm=(v_\pm,\chi_\pm,\psi_\pm)$, let
$$Q_e=\tfrac12(\chi_--\chi_+),\quad Q_b=\tfrac12(\psi_--\psi_+),\quad J=\tfrac14\big(v_--v_++\psi_-\chi_+-\chi_-\psi_+\big),\quad m_0(c_-,c_+)=\Big(\tfrac12\big(Q^2+\sqrt{Q^4+4J^2}\big)\Big)^{1/2} . \tag{13.1}$$
These numbers do not change if both $c_\pm$ are subject to one of the translations $\mathsf t_{c_*}:(v,\chi,\psi)\mapsto(v-v_*+\chi_*\psi-\psi_*\chi,\chi-\chi_*,\psi-\psi_*)$, which act by isometries of $\mathbb H$ (with $u$ fixed); for $c_+=-c_-$ they agree with (1.4).

**Admissible maps.** Let $\mathcal W$ be the set of axisymmetric $\Psi=(U,v,\chi,\psi)$ with $\nabla U\in L^2(\mathbb R^3)$, $U\in L^6(\mathbb R^3)$, $v,\chi,\psi\in W^{1,1}_{loc}(\Pi)$, $I(\Psi)<\infty$. Let $a<b$. I say that $\Psi$ *has the axis value $c$ on the interval $(a,b)$* if for a.e. $z\in(a,b)$ $(v,\chi,\psi)(\rho,z)\to c$ as $\rho\to0$. (Here and below, on lines and arcs the representatives of $U,v,\chi,\psi$ are used that are absolutely continuous on almost every line of the family.)

**Theorem 13.1.** Let $\Psi\in\mathcal W$, and suppose that for some $L$ it has the axis value $c_+$ on $(L,\infty)$ and $c_-$ on $(-\infty,-L)$. Then $I(\Psi)\ge m_0(c_-,c_+)$.

Nothing is assumed about $\Psi$ near $\{\rho=0,|z|\le L\}$. (For $L=0$ this is Proposition 8.2.)

**Lemma 13.2 (axis values).** (a) *Let $t\mapsto(\rho(t),z(t))$, $t\ge t_0$, be a curve in $\Pi$ along which $\Psi$ is absolutely continuous, with $|\log\rho(t)+t|\le\frac12\log2$ and $E=\int_{t_0}^\infty[U_t^2+e^{4u}\omega(\partial_t)^2+e^{2u}(\chi_t^2+\psi_t^2)]dt<\infty$. Then $(v,\chi,\psi)$ has a limit $c$ for $t\to\infty$, the estimates of Lemma 7.1 hold with $c$ instead of $c_+$ and with $t-t_0$, $u(t_0)$ instead of $s$, $u(0)$, and the quantity $\mathfrak h_c:=[e^{4u}(v^c)^2+e^{2u}((\chi^c)^2+(\psi^c)^2)]^{1/2}$, $(v^c,\chi^c,\psi^c)=\mathsf t_c(v,\chi,\psi)$, tends to $0$.* (On an arc as in 7.1 one can take $t=s-\log\mathsf r-\frac12\log2$, $s\ge0$.)

(b) *Let $\Psi\in\mathcal W$ have the axis value $c$ on $(a,b)$, and let $\mathcal A_\tau$, $\tau\in(\tau_1,\tau_2)$, be the arcs of the circles $|x-y|=\tau$ around an axis point $y$ that end on $(a,b)$. Then for a.e. $\tau$ the potentials tend to $c$ along $\mathcal A_\tau$. The converse is also true.*

*Proof.* (a) For $t'\ge t$, $e^{u(t)-u(t')}\le2e^{-(t'-t)+E^{1/2}(t'-t)^{1/2}}$, so $\int^\infty e^{-u}(|\chi_t|e^u+|\psi_t|e^u)dt<\infty$ and $\chi,\psi$ have limits, similarly $v$. The rest is the proof of Lemma 7.1. (b) By (7.2) and its analogue for lines $z=const$ (parameter $t=-\log\rho$; $\int dz\int[\dots]dt\le\frac1{2\pi}\int e_{red}dx$), a.e. arc and a.e. line has finite $E$. So (a) applies: on a.e. arc with limit $c'$, $\mathfrak h_c\to0$ if $c'=c$; if $c'\ne c$, then $\mathfrak h_c\to\infty$, because $e^u\to\infty$. The same holds on a.e. line. Suppose that on a set of arcs of positive measure the limit is not $c$; we may assume that $(a,b)$ is bounded. By Egorov's theorem there are $\rho_1>0$, a set $P$ of values $\tau$ of positive measure, such that $\mathfrak h_c\ge1$ on $\mathcal A_\tau\cap\{\rho<\rho_1\}$ for $\tau\in P$, and sets $P'$ of values $z$ whose complement in $(a,b)$ has arbitrarily small measure, such that $\mathfrak h_c\le\frac12$ on $\{(\rho,z):\rho<\rho_1(P')\}$ for $z\in P'$. On the line $\rho=const$ the change of variables $z\leftrightarrow\tau$ is bi-Lipschitz with constants tending to $1$ as $\rho\to0$, so for almost every small $\rho$ there is a point with $\tau\in P$, $z\in P'$ at which the two representatives agree. Contradiction. For the converse exchange the roles of lines and arcs: suppose that the limit is $c$ on a.e. arc, but not on a set of lines $z=const$ of positive measure. Then there are $\rho_1>0$ and a set $P'$ of values $z$ of positive measure such that $\mathfrak h_c\ge1$ on these lines for $\rho<\rho_1$, and sets $P$ of values $\tau$, whose complement has arbitrarily small measure, such that $\mathfrak h_c\le\frac12$ on $\mathcal A_\tau\cap\{\rho<\rho_1(P)\}$ for $\tau\in P$. For almost every small $\rho$ there is again a point with $\tau\in P$, $z\in P'$, a contradiction. $\square$

**Strategy.** First let $\Psi$ have piecewise constant axis values with finitely many jumps ("punctures"). The minimizer is a harmonic map; the force on the upper-most puncture is directed downwards (13.5), so the energy does not increase if this puncture is moved down until it merges with the next one; induction gives Theorem 13.1 for such maps (13.6). A general $\Psi$ is approximated by such maps (13.7). For uncharged data the flow of punctures was used in [HKWX]; the inequality (13.10) and its use for the sign of the force appear in [HKWX2] (vacuum) and [HKWX3] (electrovacuum, under assumptions on the regularity of the maps). The proof below is self-contained: the regularity that is needed is proved in 13.3.


### 13.2 Harmonic maps with finitely many punctures
Let $N\ge1$, $\mathfrak c=(z_1<\dots<z_N;\,c_0,\dots,c_N)$ with $c_j\in\mathbb R^3$, $c_{j-1}\ne c_j$; $p_i$ is the axis point with $z=z_i$ ("puncture"), $\Gamma_0=(-\infty,z_1)$, $\Gamma_j=(z_j,z_{j+1})$, $\Gamma_N=(z_N,\infty)$ are the "rods". $\mathcal W(\mathfrak c)$ is the set of $\Psi\in\mathcal W$ that have the axis value $c_j$ on $\Gamma_j$, $j=0,\dots,N$.

*Geodesics.* For $c\in\mathbb R^3$ let $\gamma_c=\{(u,c):u\in\mathbb R\}$, a geodesic. The ideal boundary of $\mathbb H$ consists of the common end of all $\gamma_c$ for $u\to-\infty$ and of the ends of the $\gamma_c$ for $u\to+\infty$, which I identify with $c$. For $c\ne c'$ let $\gamma=\gamma_{c,c'}:\mathbb R\to\mathbb H$ be the unit speed geodesic from $c$ to $c'$ (unique up to the parametrization). Along a geodesic $\kappa_1=e^{4u}\omega(\dot\gamma)$ and $\kappa_2^2=e^{4u}(\dot\chi^2+\dot\psi^2)$ are constant, and $\mathsf g=e^{2u}$ satisfies $\ddot{\mathsf g}=4\mathsf g-2\kappa_2^2$ and $\dot{\mathsf g}^2=4\mathsf g^2-4\kappa_1^2-4\kappa_2^2\mathsf g$. Since $u\to\infty$ at both ends,
$$e^{2u(\gamma(s))}=A^2e^{2s}+B^2e^{-2s}+\tfrac12\kappa_2^2,\qquad A,B>0,\qquad \kappa_1^2=4A^2B^2-\tfrac14\kappa_2^4\ \Rightarrow\ \kappa_2^2\le4AB . \tag{13.2}$$
[The Killing fields $\partial_v$, $\partial_\chi-\psi\partial_v$, $\partial_\psi+\chi\partial_v$ give $\kappa_1=const$, $\frac d{ds}(e^{2u}\dot\chi)=2\kappa_1\dot\psi$, $\frac d{ds}(e^{2u}\dot\psi)=-2\kappa_1\dot\chi$; $\ddot u=2e^{4u}\omega(\dot\gamma)^2+e^{2u}(\dot\chi^2+\dot\psi^2)$; $\dot u^2+\kappa_1^2\mathsf g^{-2}+\kappa_2^2\mathsf g^{-1}=1$.]

*Tangent maps.* $s=\log\cot(\theta/2)$ is harmonic on $\mathbb R^3\setminus\{\rho=0\}$ and $|\nabla s|=1/\rho$. So $T_i(x)=\gamma_{c_{i-1},c_i}(s(x-p_i))$ is a harmonic map on $\{\rho>0\}$, homogeneous of degree $0$ about $p_i$.

*Regular form.* I say that a map has *regular form relative to $c$* near an axis point if there $U$ is smooth and $\mathsf t_c(v,\chi,\psi)=(\rho^4V,\rho^2X,\rho^2X')$ with smooth axisymmetric functions $V,X,X'$ (smooth across the axis). (i) $\Psi_0$ has regular form relative to its axis values near every axis point $\neq0$, by (8.1), (F4). (ii) $T_i$ has regular form relative to $c_i$ near the points above $p_i$, and relative to $c_{i-1}$ near the points below. To see this for $c_i=0$, $p_i=0$, put $\mathsf t=e^{-2s}=\frac{r-z}{r+z}=\frac{\rho^2}{(r+z)^2}$, $r=|x|$. By (13.2) $e^{2U}=\rho^2e^{2u}=A^2(r+z)^2+B^2(r-z)^2+\frac12\kappa_2^2\rho^2$, which is smooth and positive for $z>0$. For $\mathsf G=\chi+i\psi$ one has $e^{2u}\dot{\mathsf G}+2i\kappa_1\mathsf G=k_0=const$, i.e. $\frac{d\mathsf G}{d\mathsf t}=-\frac{k_0-2i\kappa_1\mathsf G}{2(A^2+\frac12\kappa_2^2\mathsf t+B^2\mathsf t^2)}$, so $\mathsf G$ is a smooth function of $\mathsf t$ with $\mathsf G(0)=0$; and $\frac{dv}{d\mathsf t}=-\frac{\kappa_1\mathsf t}{2(\dots)^2}-(\chi\psi_{\mathsf t}-\psi\chi_{\mathsf t})=O(\mathsf t)$, so $v$ is $\mathsf t^2$ times a smooth function.

*Model map.* Let $\Phi_m:\{\rho>0\}\to\mathbb H$ be a smooth axisymmetric map with: $\Phi_m=T_i$ near $p_i$; for large $|x|$, $\Phi_m=$ the map $\Psi_0$ of 8.1 for the numbers $(J,Q_e,Q_b)$ belonging to $(c_0,c_N)$, composed with the translation that makes its axis values $c_0$ (below) and $c_N$ (above), if $c_0\neq c_N$, and $\Phi_m=(U,v,\chi,\psi)\equiv(0,c_0)$ if $c_0=c_N$; near each compact part of $\Gamma_j$, $\Phi_m$ has regular form relative to $c_j$. (Such a map exists: near $\Gamma_j$ interpolate the smooth functions $U,V,X,X'$ with a partition of unity; away from the axis extend arbitrarily.) The tension field of a map is
$$\tau^u=\Delta U-2e^{4u}|\omega|^2-e^{2u}(|\nabla\chi|^2+|\nabla\psi|^2),\quad \tau^v=e^{-2u}\mathrm{div}(e^{4u}\omega),\quad \tau^\chi=e^{-u}\big[\mathrm{div}(e^{2u}\nabla\chi)-2e^{4u}\langle\omega,d\psi\rangle\big],\quad \tau^\psi=e^{-u}\big[\mathrm{div}(e^{2u}\nabla\psi)+2e^{4u}\langle\omega,d\chi\rangle\big] \tag{13.3}$$
in an orthonormal frame. For a map of regular form (relative to $c=0$) $\omega=O(\rho^3)$ and
$$\mathrm{div}(\rho^{-2}\nabla(\rho^2X))=\Delta X+\tfrac2\rho X_\rho,\qquad\mathrm{div}(\rho^{-4}\nabla(\rho^4V))=\Delta V+\tfrac4\rho V_\rho \tag{13.4}$$
are bounded; hence $\tau(\Phi_m)$ is bounded near the rods. $\Phi_m$ is harmonic near $p_i$ and near infinity. So $\tau(\Phi_m)$ is bounded with compact support, and its Newtonian potential
$$\mathsf w(x)=\frac1{4\pi}\int\frac{|\tau(\Phi_m)(y)|}{|x-y|}dy\ \le\ \frac{C}{1+|x|},\qquad-\Delta\mathsf w=|\tau(\Phi_m)| .$$

**Lemma 13.3.** *There is exactly one harmonic map $\Phi=\Phi_{\mathfrak c}:\{\rho>0\}\to\mathbb H$ such that $d(\Phi,\Phi_m)$ is bounded and tends to $0$ at infinity. It is axisymmetric and $d(\Phi,\Phi_m)\le\mathsf w$.*

*Proof.* Let $\Omega_k$ be smooth bounded axisymmetric domains with $\overline{\Omega_k}\subset\Omega_{k+1}$, $\bigcup\Omega_k=\{\rho>0\}$, and $\Phi_k:\Omega_k\to\mathbb H$ the harmonic map with $\Phi_k=\Phi_m$ on $\partial\Omega_k$; it exists because $\mathbb H$ is complete, simply connected and has nonpositive curvature. For such targets $\Delta d(\Phi_k,\Phi_m)\ge-|\tau(\Phi_m)|$ in the weak sense, so $d(\Phi_k,\Phi_m)\le\mathsf w$ by the maximum principle. By the interior gradient estimate for harmonic maps into $\mathbb H$ (bound of $|d\Phi|$ on a ball by $C\cdot$(diameter of the image)/(radius)) a subsequence converges in $C^\infty_{loc}(\{\rho>0\})$ to a harmonic map with $d(\Phi,\Phi_m)\le\mathsf w$. If $\Phi'$ is another one, $d(\Phi,\Phi')$ is a bounded subharmonic function on $\{\rho>0\}$ that tends to $0$ at infinity. The axis is a polar set, so $d(\Phi,\Phi')$ is subharmonic on $\mathbb R^3$ after extension, hence $\le0$. Uniqueness implies axial symmetry. $\square$


### 13.3 Regularity at the rods
For $c\in\mathbb R^3$ let $\mathcal Y_c(q)=\sinh d(q,\gamma_c)$. With $\mathsf t_c(v,\chi,\psi)=(v^c,\chi^c,\psi^c)$, $\mathsf a=e^{2u}((\chi^c)^2+(\psi^c)^2)$, $\mathsf b=e^{4u}(v^c)^2$, minimizing (8.4) over the points of $\gamma_c$ gives $\cosh^2d(q,\gamma_c)=\frac12\big[1+\mathsf a+\sqrt{(1+\mathsf a)^2+4\mathsf b}\big]$, hence
$$\mathsf a\le\mathcal Y_c^2,\qquad \mathsf b\le\mathcal Y_c^2(1+\mathcal Y_c^2),\qquad \mathcal Y_c^2\le\mathsf a+\mathsf b . \tag{13.5}$$
Since the curvature of $\mathbb H$ is $\le-1$, comparison for the distance from a geodesic gives $\mathrm{Hess}\,\mathcal Y_c\ge\mathcal Y_c\,ds^2$ (away from $\gamma_c$ the Hessian of the distance $d$ is $\ge\tanh d$ on $(\nabla d)^\perp$; on $\gamma_c$ the inequality holds in the sense of support functions). So for a harmonic map $\Phi$
$$\Delta(\mathcal Y_c\circ\Phi)\ge(\mathcal Y_c\circ\Phi)\,|d\Phi|^2 \tag{13.6}$$
in the sense of distributions. For the same reason $\mathcal Y_\gamma:=\sinh d(\cdot,\gamma)$ satisfies (13.6) for every geodesic $\gamma$. Let $|\mathfrak h_\Phi|^2=e^{4u}|\omega|^2+e^{2u}(|\nabla\chi|^2+|\nabla\psi|^2)$.

**Lemma 13.4.** *For every $A_0\ge1$ there is $C=C(A_0)$ such that the following holds. Let $y$ be a point of the axis, $r>0$, $B=B(y,r)$, and let $\Phi=(U-\log\rho,v,\chi,\psi):B\cap\{\rho>0\}\to\mathbb H$ be an axisymmetric harmonic map with $|U-\lambda|\le A_0$ and $\mathcal Y_c\circ\Phi\le A_0$ on $B$, for some $\lambda\in\mathbb R$, $c\in\mathbb R^3$. Put $\kappa=\sup_B\mathcal Y_c\circ\Phi$. Then in $B(y,r/2)$:*

(i) $\mathcal Y_c\circ\Phi\le C\kappa\,\rho/r$ *and* $|\mathfrak h_\Phi|\le C\kappa/r$;

(ii) *$U$ extends to a $C^1$ function across the axis, and* $|\nabla U|\le C(\mathrm{osc}_BU+\kappa^2)/r$;

(iii) $e^{2u}|\omega|+e^u(|\partial_z\chi|+|\partial_z\psi|)\to0$ *as $\rho\to0$, locally uniformly in $z$.*

*Proof.* By scaling, a translation $\mathsf t_c$ and the isometry $(u,v,\chi,\psi)\mapsto(u-\ell,e^{2\ell}v,e^\ell\chi,e^\ell\psi)$ I may assume $y=0$, $r=1$, $\lambda=0$, $c=0$. Write $\mathcal Y=\mathcal Y_0\circ\Phi$. $C$ depends on $A_0$ only.

*(a)* For $|x|\le\frac34$, $\rho=\rho(x)\le\frac14$, the image of $B(x,\rho/2)$ lies in a ball of radius $C$ about $(-\log\rho(x),0)$. So all derivatives of $\Phi$ on $B(x,\rho/4)$, in units of $\rho$ and after the isometry that moves this point to the origin of $\mathbb R^4$, are bounded by $C$. In particular $\rho|\nabla U|+\rho|\mathfrak h_\Phi|\le C$.

*(b) For every $\varepsilon>0$ there is $\rho_\varepsilon=\rho_\varepsilon(A_0)\in(0,\frac18)$ with $\rho|\nabla U|\le\varepsilon$, $\mathcal Y\le\varepsilon$ on $\{|x|\le\frac34,\rho\le\rho_\varepsilon\}$.* Let $\mathcal F$ be the set of all axisymmetric harmonic maps $\Phi'=(U'-\log\rho,\dots):\{\rho>0\}\to\mathbb H$ with $|U'|\le A_0$, $\mathcal Y_0\circ\Phi'\le A_0$. By (a) it is compact in $C^\infty_{loc}(\{\rho>0\})$, and it is invariant under $x\mapsto\ell x+te_z$ (combined with the isometry above). So $M'=\sup\{\mathcal Y_0(\Phi'(x)):\Phi'\in\mathcal F,\rho(x)>0\}$ is attained for some $\Phi'$ at a point with $\rho=1,z=0$. By (13.6) and the strong maximum principle $\mathcal Y_0\circ\Phi'$ is constant, and then (13.6) gives $M'|d\Phi'|^2\le0$. As $d\Phi'\not\equiv0$ ($u'$ is unbounded), $M'=0$. Hence all $\Phi'\in\mathcal F$ have values in $\gamma_0$; then $U'$ is harmonic on $\{\rho>0\}$ and bounded, so it is constant (removable singularity, Liouville). If (b) were false, there would be maps $\Phi_k$ as in the lemma and points $x_k$ with $\rho(x_k)\to0$ that violate it. By (a) the maps $\Phi_k$, rescaled by $\rho(x_k)$ about the axis point next to $x_k$, converge to an element of $\mathcal F$ that violates $\rho|\nabla U'|=0$ or $\mathcal Y_0=0$ at a point with $\rho=1$. Contradiction.

*(c) First decay.* Let $\varepsilon=\frac1{10}$. For $\rho\le\rho_\varepsilon$, $|d\Phi|\ge|\nabla u|\ge(1-\varepsilon)/\rho$, so $\Delta\mathcal Y\ge\frac{4}{5}\rho^{-2}\mathcal Y$. Let $y'=(0,z')$, $|z'|\le\frac58$, and on $\mathcal Q=\{|x-y'|<\frac1{8},0<\rho<\rho_\varepsilon\}$ let $\mathcal B=\kappa\big[C_1(\rho/\rho_\varepsilon)^{3/4}+64|x-y'|^2\big]$. Then $\mathcal B\ge\kappa\ge\mathcal Y$ on the parts $|x-y'|=\frac18$, $\rho=\rho_\varepsilon$ of $\partial\mathcal Q$ (if $C_1\geq 1$), $\limsup(\mathcal Y-\mathcal B)\le0$ at the axis by (b), and $\Delta\mathcal B-\frac45\rho^{-2}\mathcal B\le\kappa\big[384-C_1(\frac45-\frac9{16})\rho^{-5/4}\rho_\varepsilon^{-3/4}\big]<0$ if $C_1$ is a large absolute constant. So $\mathcal Y\le\mathcal B$ in $\mathcal Q$, and at the points with $z=z'$ this gives $\mathcal Y\le C\kappa\rho^{3/4}$ (for $\rho\ge\rho_\varepsilon$ it is trivial).

*(d) Derivatives of the potentials.* Since $\gamma_0$ is totally geodesic, the components $\mathsf y=(v,\chi,\psi)$ of a harmonic map satisfy a linear system $\Delta\mathsf y=\mathsf A\cdot\nabla\mathsf y+\mathsf B\,\mathsf y$, whose coefficients, after the normalization in (a), are bounded with all derivatives. Interior estimates give $|\mathfrak h_\Phi|(x)\le\frac C{\rho(x)}\sup_{B(x,\rho/4)}\mathcal Y$. So far $|\mathfrak h_\Phi|\le C\kappa\rho^{-1/4}$ for $|x|\le\frac{9}{16}$.

*(e) $U$ is $C^1$.* $\Delta U=2e^{4u}|\omega|^2+e^{2u}(|\nabla\chi|^2+|\nabla\psi|^2)\le2|\mathfrak h_\Phi|^2\le C\kappa^2\rho^{-1/2}$ for $\rho>0$. $\rho^{-1/2}\in L^{7/2}$ near the axis. The difference between $U$ and the Newtonian potential of $\mathbf 1_{\{|x|<9/16\}}\Delta U$ is bounded and harmonic for $\rho>0$, so it is harmonic across the axis. Hence $U\in W^{2,7/2}\subset C^{1}$ and $|\nabla U|\le C(\mathrm{osc}_BU+\kappa^2)$ for $|x|\le\frac{35}{64}$. This proves (ii).

*(f) Second decay.* Now $|\nabla U|\le C_2$ and $|d\Phi|^2\ge(\frac1\rho-C_2)^2\ge\rho^{-2}-2C_2\rho^{-1}=:\mathsf V\geq 0$ for $\rho\le\rho_1$, $\rho_1=\rho_1(C_2)$ small. Let $\mathsf q(\rho)=\rho-\rho^{3/2}$, which is $\ge\frac12\rho$ for $\rho\le\rho_1\le\frac14$. $\Delta\mathsf q=\rho^{-1}-\frac94\rho^{-1/2}$, so $\mathsf V\mathsf q-\Delta\mathsf q\ge\frac54\rho^{-1/2}-2C_2\ge\rho^{-1/2}$ for $\rho\le\rho_1$. With $\mathcal B=\kappa[C_3\mathsf q(\rho)+K|x-y'|^2]$, $|z'|\le\frac{17}{32}$, on $\{|x-y'|<\frac1{64},0<\rho<\rho_1\}$, $K=64^2$ and $C_3$ large, we get $\Delta\mathcal B-\mathsf V\mathcal B\le\kappa(6K-C_3\rho^{-1/2})<0$, $\mathcal B\ge\mathcal Y$ on the boundary, and as in (c) $\mathcal Y\le C\kappa\rho$ for $|x|\le\frac{17}{32}$. With (d) this proves (i).

*(g) Proof of (iii).* Otherwise there are $x_k$ in a compact part of $B(0,\frac12)$ with $\rho_k=\rho(x_k)\to0$ at which the expression in (iii) is $\ge\epsilon'>0$. Let $y_k$ be the axis point next to $x_k$; we may assume $y_k\to y_\infty$. Put $\chi_k(x)=\rho_k^{-2}\chi(y_k+\rho_kx)$, $\psi_k$ in the same way, $v_k(x)=\rho_k^{-3}v(y_k+\rho_kx)$, $U_k(x)=U(y_k+\rho_kx)$. $U_k\to U(y_\infty)$ and $\nabla U_k\to0$ locally uniformly by (ii). By (i) and (13.5) $|\chi_k|+|\psi_k|\le C\rho^2$, $|v_k|\le C\rho^3$, and all derivatives are locally bounded in $\{\rho>0\}$. The equations $\mathrm{div}(e^{4U}\rho^{-4}\omega)=0$, $\mathrm{div}(e^{2U}\rho^{-2}\nabla\chi)=2e^{4U}\rho^{-4}\langle\omega,d\psi\rangle$ become
$$\mathrm{div}\big(e^{4U_k}\rho^{-4}(dv_k+\rho_k(\chi_kd\psi_k-\psi_kd\chi_k))\big)=0,\quad\mathrm{div}\big(e^{2U_k}\rho^{-2}\nabla\chi_k\big)=2\rho_ke^{4U_k}\rho^{-4}\langle dv_k+\rho_k(\chi_kd\psi_k-\psi_kd\chi_k),d\psi_k\rangle ,$$
similarly for $\psi_k$. A subsequence converges to $(v_\infty,\chi_\infty,\psi_\infty)$ on $\{\rho>0\}$ with $\mathrm{div}(\rho^{-4}\nabla v_\infty)=0$, $\mathrm{div}(\rho^{-2}\nabla\chi_\infty)=0$. By (13.4) $X=\chi_\infty/\rho^2$ is a bounded function with $X_{\rho\rho}+\frac3\rho X_\rho+X_{zz}=0$, i.e. a harmonic function on $\mathbb R^4\times\mathbb R$ minus $\{0\}\times\mathbb R$. The singularity is removable, so $X$ is constant and $\partial_z\chi_\infty=0$; the same holds for $\psi_\infty$. $V=v_\infty/\rho^4$ satisfies $V_{\rho\rho}+\frac5\rho V_\rho+V_{zz}=0$ and $|V|\le C/\rho$; it is a harmonic function on $\mathbb R^6\times\mathbb R$ minus $\{0\}\times\mathbb R$, the singularity is removable (it is $o(\rho^{-4})$), and since the mean value of $1/\rho$ over balls of radius $R'$ is $O(1/R')$, $V\equiv0$. At the points $x_k$ the expression in (iii) is $\le C(|\nabla v_k|+\rho_k+|\partial_z\chi_k|+|\partial_z\psi_k|)$ at a point with $\rho=1$, which tends to $0$. Contradiction. $\square$


**Corollary 13.5.** Let $\Phi=\Phi_{\mathfrak c}$, $D(x)=\min_i|x-p_i|$. There is $C=C(\mathfrak c)$ with

(a) $|\nabla U|+|\mathfrak h_\Phi|\le\frac C{D(1+D)}$; $\ |U-\log\frac D{1+D}|\le C$; $\ |U|\le\frac C{|x|}$ for $|x|\ge C$;

(b) $\mathfrak h_{c_j}(\Phi)\le\frac{C\rho}{D(1+D)}$ at all points with $\rho\le\frac18D$ whose nearest axis point lies on $\Gamma_j$ ($\mathfrak h_c$ as in Lemma 13.2(a));

(c) $U$ is $C^1$ up to the open rods, Lemma 13.4(iii) holds on the open rods, and $U(0,z)\to-\infty$ if $z\to z_i$;

(d) $\Phi\in\mathcal W(\mathfrak c)$.

*Proof.* *Near $p_i$.* By 13.2 $e^{2U}=A^2(r+z')^2+B^2(r-z')^2+\frac12\kappa_2^2\rho^2$ for $\Phi_m=T_i$, with $r=|x-p_i|$, $z'=z-z_i$; so $|U_{\Phi_m}-\log r|\le C$. Let $y$ be an axis point above $p_i$, $|y-p_i|=r$ small. On $B(y,\frac r2)$ $s(x-p_i)$ is bounded from below, and since $\gamma_{c_{i-1},c_i}(s)$ is asymptotic to $\gamma_{c_i}$ for $s\to\infty$, $\mathcal Y_{c_i}(T_i)\le C$ there. As $d(\Phi,\Phi_m)\le C$, Lemma 13.4 applies with $\lambda=\log r$ and constants independent of $r$; with (13.5) this gives (a), (b) for $\rho\le\frac r4$. Where $\rho\ge\frac r8$ the interior gradient estimate gives $\rho|d\Phi|\le C$. Below $p_i$ the proof is the same.

*Compact parts of the rods.* $\Phi_m$ has regular form there, so $U_\Phi$ and $\mathcal Y_{c_j}(\Phi)$ are bounded and Lemma 13.4 applies.

*Near infinity.* Let $R'$ be large, $y=(0,R')$, and consider $B(y,\frac{R'}2)$. By (F3), (F4) $|U_{\Phi_m}|\le\frac C{R'}$, $e^{u}(|\chi^{c_N}|+|\psi^{c_N}|)\le\frac C\rho\sin^2\theta\le\frac C{R'}$, $e^{2u}|v^{c_N}|\le\frac C{\rho^2}\sin^4\theta\le\frac C{R'}$ for $\Phi_m$ (if $c_0=c_N$ all these quantities are $0$). As $d(\Phi,\Phi_m)\le\mathsf w\le\frac C{R'}$, we get $|U|\le\frac C{R'}$ and $\mathcal Y_{c_N}(\Phi)\le\frac C{R'}$ on this ball. Lemma 13.4 with $\kappa\le\frac C{R'}$, $\mathrm{osc}\,U\le\frac C{R'}$ gives $|\nabla U|+|\mathfrak h_\Phi|\le\frac C{R'^2}$, $\mathfrak h_{c_N}(\Phi)\le\frac{C\rho}{R'^2}$ on $B(y,\frac{R'}4)$. At points with $|x|=R'$, $\rho\ge\frac{R'}8$, the same bounds for $U$ and $\mathcal Y_{c_N}(\Phi)$ hold on $B(x,\frac\rho2)$, and the interior estimates (step (d) of the proof of Lemma 13.4, and $|\Delta U|\le2|\mathfrak h_\Phi|^2$) give $|\mathfrak h_\Phi|+|\nabla U|\le\frac C{R'^2}$. Near the lower part of the axis use $c_0$.

This proves (a), (b), (c). By (a) $I(\Phi)<\infty$, $\nabla U\in L^2$, $U\in L^6$, and by (b) the potentials have the axis values $c_j$. $\square$

### 13.4 $\Phi_{\mathfrak c}$ minimizes the energy
**Proposition 13.6.** $I(\Psi)\ge I(\Phi_{\mathfrak c})$ for all $\Psi\in\mathcal W(\mathfrak c)$.

*Proof.* This is the proof of Proposition 8.2 with $\Phi=\Phi_{\mathfrak c}$ instead of $\Psi_0$. (8.6) holds for Lipschitz functions $\zeta\ge0$ with compact support in $\{\rho>0\}$; with $\mathfrak e=\mathfrak e(\Phi(x),\tilde\Psi(x))$, $\xi=\exp^{-1}_{\Phi(x)}\tilde\Psi(x)$,
$$\int\zeta\,(e_{red}(\Psi)-e_{red}(\Phi))dx\ \ge\ -2\int|\nabla\zeta|\Big[\frac{\mathfrak e}\rho+|\xi|\,(|\nabla U_\Phi|+|\mathfrak h_\Phi|)\Big]dx .$$
Take $\zeta=\zeta_a\zeta_{s_0}$. $\zeta_a$, $a>1$ large, is a Lipschitz function of $x$ which is $0$ for $|x-p_i|\le\frac1{2a}$ and for $|x|\ge2a$, and $1$ if $|x-p_i|\ge\frac1a$ for all $i$ and $|x|\le a$; in between it is a linear function of $|x-p_i|$ or $|x|$. $\zeta_{s_0}=\min(1,(2-\frac{\sigma}{s_0})^+)$ with $\sigma=\log\frac1\rho$.

*Cut-off at the axis, $a$ fixed.* $|\nabla\zeta_{s_0}|=\frac1{s_0\rho}$ for $s_0<\sigma<2s_0$. As $\rho^{-2}\rho\,d\rho=-d\sigma$, the term with $\zeta_a\nabla\zeta_{s_0}$ is at most
$$\frac{C_a}{s_0}\int_{\{\zeta_a(0,z)\neq0\}'}dz\int_{s_0}^{2s_0}\big[\mathfrak e+e^{-\sigma}|\xi|\big]d\sigma ,$$
where the prime means a slightly larger set, which for large $s_0$ is a compact subset of the open rods. Fix $\rho_0>0$ small such that $z\mapsto\mathsf u_z:=|U_\Psi(\rho_0,z)|$ is locally integrable. For a.e. $z$ in this set, say on $\Gamma_j$, the energy $E_z$ of $\Psi$ on the line $\{(\rho,z):\rho<\rho_0\}$ (parameter $\sigma$) is finite, $\int E_zdz<\infty$, and Lemma 13.2(a) applies with $c=c_j$. As in Step 2 of the proof of Proposition 8.2,
$$\mathfrak h(\Phi,\Psi)\le3\big(1+\mathfrak h_{c_j}(\Psi)\big)\Big(\mathfrak h_{c_j}(\Psi)+e^{u_\Psi}(|\chi_\Phi^{c_j}|+|\psi_\Phi^{c_j}|)+e^{2u_\Psi}|v_\Phi^{c_j}|\Big).$$
By Corollary 13.5(b) $|\chi_\Phi^{c_j}|+|\psi^{c_j}_\Phi|\le C_a\rho^2$, $|v_\Phi^{c_j}|\le C_a\rho^3$. Since $e^{u_\Psi}=e^{U_\Psi}/\rho$ and $|U_\Psi(\rho,z)|\le\mathsf u_z+E_z^{1/2}(\sigma-\sigma_0)^{1/2}$, the last two terms are $\le C_ae^{2\mathsf u_z+2E_z-\sigma/2}$. So for a.e. $z$: $\mathfrak h\to0$, hence $\mathfrak e\to0$, as $\sigma\to\infty$; $\mathfrak e\le C_a(1+E_z+\mathsf u_z)$ and $|\xi|\le C_a(1+E_z+\mathsf u_z+\sigma)$. By dominated convergence the term tends to $0$ as $s_0\to\infty$.

*Cut-off at $p_i$ and at infinity.* The remaining term, with $\nabla\zeta_a$, is estimated on the arcs $|x-p_i|=r\in[\frac1{2a},\frac1a]$ and $|x|=r\in[a,2a]$ as in Step 4 of the proof of Proposition 8.2. For a.e. $r$ the arc has finite energy $E_r$ and by Lemma 13.2(b) the potentials have the right limits along it. What is used about $\Psi_0$ there is: $|\nabla U_0|+|\mathfrak h_0|\le\frac C{r(1+r)}$; $|U_0|\le C(1+\log^+\frac1r)$, and $|U_0|\le\frac Cr$ for $r\ge1$; and the bounds for $e^{u_\Psi}|\chi_0^\pm|$, $e^{2u_\Psi}|v_0^\pm|$. The first two hold for $\Phi$ by Corollary 13.5(a). For the third, near $p_i$ Corollary 13.5 gives $|\chi_\Phi^{c}|+|\psi_\Phi^c|\le C\frac{\rho^2}{r^2}=\frac C{\cosh^2s}$, $|v^c_\Phi|\le C\frac{\rho^3}{r^3}=\frac C{\cosh^3s}$, so with $e^{u_\Psi}=e^{U_\Psi}\frac{\cosh s}r$
$$e^{u_\Psi}(|\chi^c_\Phi|+|\psi_\Phi^c|)+e^{2u_\Psi}|v^c_\Phi|\le C\Big(\frac{e^{U_\Psi}}{r\cosh s}+\frac{e^{2U_\Psi}}{r^2\cosh s}\Big);$$
near infinity $|\chi^c_\Phi|+|\psi^c_\Phi|\le C\frac{\rho^2}{r^2}$, $|v^c_\Phi|\le C\frac{\rho^3}{r^2}$, and the sum is $\le\frac Cr\big(\frac{e^{U_\Psi}}{\cosh s}+\frac{e^{2U_\Psi}}{\cosh s}\big)$. ($c=c_i$ or $c_{i-1}$, resp. $c_N$ or $c_0$. For $|s|\le C$, i.e. away from the axis, these bounds follow from the boundedness of $\mathcal Y_c(\Phi)$.) Since $\frac{e^{2U_\Psi}}{\cosh s}\le2e^{2\mathsf u+2E_r^{1/2}|s|^{1/2}-|s|}\le2e^{2\mathsf u+2E_r-|s|/2}$, the statements (i)–(iii) of Step 2 there follow with the same proof, and the term tends to $0$ as $a\to\infty$. $\square$

Put $F(\mathfrak c)=I(\Phi_{\mathfrak c})$. For $N=1$, $\Phi_{\mathfrak c}$ is the translated map $\Psi_0$, and $F(\mathfrak c)=m_0(c_0,c_1)$ by (F5). [By the uniqueness in Lemma 13.3 one has to show that $d(\Psi_0,\Phi_m)$ is bounded. For large $|x|$ it is $0$; near compact parts of the rods both maps have regular form relative to the same $c_j$. Near $p_1$ $\Phi_m=T_1$, and with $s=\log\cot(\theta/2)$ both maps satisfy $|u-|s||\le C$, by (F3) and (13.2), and, relative to $c_1$ for $s\ge0$ and to $c_0$ for $s\le0$, $|\chi|+|\psi|\le Ce^{-2|s|}$, $|v|\le Ce^{-4|s|}$, by (F4) and by the formulas in "Regular form" (ii). So the distance is bounded there, too.]


### 13.5 The force on the rods
Let $\Phi=\Phi_{\mathfrak c}$. For $i,k\in\{\rho,z\}$ let
$$\mathsf T_{ik}=U_iU_k+e^{4u}\omega_i\omega_k+e^{2u}(\chi_i\chi_k+\psi_i\psi_k),\qquad d\alpha=\rho(\mathsf T_{\rho\rho}-\mathsf T_{zz})\,d\rho+2\rho\,\mathsf T_{\rho z}\,dz . \tag{13.7}$$
The 1-form on the right is closed because of the harmonic map equations, so $\alpha$ exists on $\Pi$. (In the space-time picture $\alpha$ is the function in (1.2), and its values on the bounded rods measure the conical singularities, i.e. the forces between the black holes.) Moreover, with $\Delta_2=\partial_\rho^2+\partial_z^2$,
$$\Delta_2\alpha=3e^{4u}|\omega|^2+e^{2u}(|\nabla\chi|^2+|\nabla\psi|^2)-|\nabla U|^2 \tag{13.8}$$
(both statements are checked symbolically in `code/check_alpha.py`), and with $X_*:=X_\rho-iX_z$
$$\tfrac1\rho|\nabla\alpha|=\big|U_*^2+e^{4u}\omega_*^2+e^{2u}(\chi_*^2+\psi_*^2)\big|\ \ge\ |\nabla U|^2-e^{4u}|\omega|^2-e^{2u}(|\nabla\chi|^2+|\nabla\psi|^2), \tag{13.9}$$
$$\Delta_2\alpha+\tfrac1\rho|\nabla\alpha|\ \ge\ 2e^{4u}|\omega|^2\ \ge\ 0 . \tag{13.10}$$

*Boundary values.* $|\nabla\alpha|\le2\rho(|\nabla U|^2+|\mathfrak h_\Phi|^2)\le\frac{C\rho}{D^2(1+D)^2}$ by Corollary 13.5(a). So $\alpha$ extends continuously to the open rods and is constant on each of them, and $\alpha$ tends to a constant at infinity, which I normalize to $0$. Let $\mathsf b_j$ be the value on $\Gamma_j$; $\mathsf b_0=\mathsf b_N=0$.

*At a puncture*: $\limsup_{x\to p_i}\alpha\le\max(\mathsf b_{i-1},\mathsf b_i)$. Let $x_k\to p_i$, $r_k=|x_k-p_i|$. By 13.2, 13.3 the maps $\Phi_k(x)=\Phi(p_i+r_kx)$ satisfy $d(\Phi_k,T)\le C$, $T(x)=\gamma(s(x))$, $\gamma=\gamma_{c_{i-1},c_i}$. Let $\mathcal F'$ be the set of all axisymmetric harmonic maps $\Phi':\{\rho>0\}\to\mathbb H$ with $d(\Phi',T)\le C$; it is compact in $C^\infty_{loc}(\{\rho>0\})$ and invariant under dilations. Let $\Phi'\in\mathcal F'$. By part (b) of the proof of Lemma 13.4, applied near the points $(0,\pm1)$, $d(\Phi'(x),\gamma_{c_i})\to0$ as $x$ approaches the axis with $|x|=1$, $z>0$, uniformly for $\Phi'\in\mathcal F'$; as $u(\Phi'(x))\to\infty$ and $\gamma$ is asymptotic to $\gamma_{c_i}$, also $d(\Phi'(x),\gamma)\to0$ uniformly; similarly for $z<0$. So, if $M'=\sup\{\mathcal Y_\gamma(\Phi'(x)):\Phi'\in\mathcal F',\rho(x)>0\}$ were positive, it would be attained (use a dilation to get $|x|=1$), which contradicts (13.6) for $\mathcal Y_\gamma$ and the strong maximum principle, exactly as in the proof of Lemma 13.4(b). Hence $\Phi'=\gamma\circ h$ with a harmonic function $h$, $|h-s|\le C$, and $h-s$ is a bounded harmonic function on $\{\rho>0\}$, i.e. a constant $s_*$. So a subsequence of $\Phi_k$ converges to $\gamma(s+s_*)$. For this map $u_iu_k+e^{4u}\omega_i\omega_k+\dots=s_is_k$, and with $U=u+\log\rho$ (13.7) can be integrated: up to a constant
$$\alpha=2(U-\log|x|)=\log\frac{e^{2u(\gamma(s+s_*))}}{\cosh^2s}=\log\Big[A_1^2(1+\mathsf x)^2+B_1^2(1-\mathsf x)^2+\tfrac12\kappa_2^2(1-\mathsf x^2)\Big],\qquad\mathsf x=\tanh s=\cos\theta, \tag{13.11}$$
$A_1=Ae^{s_*}$, $B_1=Be^{-s_*}$, by (13.2). [$s_\rho=-\frac z{r\rho}$, $s_z=\frac1r$, so $\rho(s_\rho^2-s_z^2)=\partial_\rho\log\frac\rho{r^2}$, $2\rho s_\rho s_z=\partial_z\log\frac\rho{r^2}$; the mixed terms contribute $2du+d\log\rho$.] The bracket is a convex function of $\mathsf x$, because its second derivative is $2A_1^2+2B_1^2-\kappa_2^2\ge2(A_1-B_1)^2$. So the maximum of (13.11) over the half circle is its larger limit at the two ends. The functions $\alpha(p_i+r_kx)$ have gradients $\le C\rho$ on $\{\frac12\le|x|\le2\}$ and the values $\mathsf b_{i-1},\mathsf b_i$ on the axis, so they converge uniformly on $|x|=1$. This proves the claim.

**Lemma 13.7.** $\mathsf b_j\le0$ *for all $j$.*

*Proof.* Let $\mathsf b=\max_j\mathsf b_j\ge\mathsf b_0=0$. (13.10) can be written $\Delta_2\alpha+\mathsf v\cdot\nabla\alpha\ge0$ with a locally bounded vector field $\mathsf v$ on $\Pi$. So the strong maximum principle holds, and since $\limsup\alpha\le\mathsf b$ at all points of $\partial\Pi\cup\{\infty\}$, $\alpha\le\mathsf b$. Suppose $\mathsf b>0$. Then $\alpha<\mathsf b$ in $\Pi$, and $\mathsf b=\mathsf b_j$ for some $1\le j\le N-1$. By Corollary 13.5(c) $U(0,\cdot)$ is a $C^1$ function on the bounded interval $\Gamma_j$ that tends to $-\infty$ at both ends. So there is $z_*\in\Gamma_j$ with $U_z(0,z_*)=0$, and by Lemma 13.4(ii),(iii) $\mathsf T_{zz}(\rho,z_*)\to0$ as $\rho\to0$. Let $\hat\beta=\mathsf b-\alpha>0$. Then
$$\hat\beta(\rho,z_*)=\int_0^\rho\rho'(\mathsf T_{zz}-\mathsf T_{\rho\rho})(\rho',z_*)d\rho'\le\int_0^\rho\rho'\,\mathsf T_{zz}(\rho',z_*)d\rho'=o(\rho^2). \tag{13.12}$$
On the other hand, $\Delta_2\hat\beta-\frac1\rho|\nabla\hat\beta|\le0$. Let $\delta_*>0$ be so small that $|z-z_*|\le2\delta_*$ is contained in $\Gamma_j$, and
$$\mathsf w_*=\rho^2\Big(1-\frac{(z-z_*)^2}{\delta_*^2}+\frac{2\rho}{\delta_*}\Big)\qquad\text{on }\ \mathcal R=\{|z-z_*|<\sqrt2\,\delta_*,\ 0<\rho<\tfrac12\delta_*\}.$$
With $\mathsf h=1-(z-z_*)^2/\delta_*^2$ and $k_*=2/\delta_*$: $\partial_\rho\mathsf w_*=\rho(2\mathsf h+3k_*\rho)$. On the set $\{\mathsf w_*>0\}$ we have $\mathsf h>-k_*\rho$, so $\partial_\rho\mathsf w_*>0$ and
$$\Delta_2\mathsf w_*-\tfrac1\rho|\nabla\mathsf w_*|\ge2\mathsf h+6k_*\rho-\frac{2\rho^2}{\delta_*^2}-(2\mathsf h+3k_*\rho)-\rho|\mathsf h_z|\ge\frac\rho{\delta_*}\big(6-1-2\sqrt2\big)>0 .$$
$\mathsf w_*\le0$ on $|z-z_*|=\sqrt2\delta_*$ and $\mathsf w_*=0$ for $\rho=0$; and $\hat\beta\ge\epsilon_*\mathsf w_*$ on $\rho=\frac12\delta_*$ for some $\epsilon_*>0$. If $\epsilon_*\mathsf w_*-\hat\beta$ had a positive maximum over $\overline{\mathcal R}$, it would be attained at an interior point of $\{\mathsf w_*>0\}$, where $\nabla\hat\beta=\epsilon_*\nabla\mathsf w_*$ and $\Delta_2(\epsilon_*\mathsf w_*)\le\Delta_2\hat\beta\le\frac1\rho|\nabla\hat\beta|=\frac{\epsilon_*}\rho|\nabla\mathsf w_*|$. Contradiction. So $\hat\beta(\rho,z_*)\ge\epsilon_*\mathsf w_*(\rho,z_*)\ge\epsilon_*\rho^2$, which contradicts (13.12). $\square$

### 13.6 Moving the uppermost puncture
**Proposition 13.8.** *Let $\mathfrak c$ have $N\ge1$ punctures. Then $F(\mathfrak c)\ge m_0(c_0,c_N)$. (Put $m_0(c,c)=0$.)*

*Proof.* Induction on $N$; for $N=1$ there is equality. Let $N\ge2$, and for $z'\in(z_{N-1},z_N]$ let $\mathfrak c(z')$ be $\mathfrak c$ with $z_N$ replaced by $z'$.

*(a) $F(\mathfrak c(z'))\le F(\mathfrak c)$.* Let $d_0=z'-z_{N-1}$, and let $z''\in[z',z_N]$. Let $h=-\eta_*(|x-p''|/d_0)$, where $p''=(0,z'')$, and $\eta_*$ is a fixed smooth function, $\eta_*=1$ on $[0,\frac14]$, $\eta_*=0$ on $[\frac12,\infty)$. The flow $\varphi_t$ of the vector field $h\partial_z$ preserves $\rho$ and the axis, moves $p''$ to $(0,z''-t)$ for $0\le t\le\frac{d_0}8$, and is the identity near the other punctures. So $\Phi\circ\varphi_t^{-1}\in\mathcal W(\mathfrak c(z''-t))$ for $\Phi=\Phi_{\mathfrak c(z'')}$. $e_{red}$ is a quadratic form in $dU,\omega,d\chi,d\psi$, with coefficients that depend only on $\rho$ and $U$, and $\varphi_t$ preserves $\rho$. By the change of variables $x=\varphi_t(y)$,
$$I(\Phi\circ\varphi_t^{-1})\le I(\Phi)+t\,\mathsf D+C\frac{t^2}{d_0^2}I(\Phi),\qquad \mathsf D=\frac1{8\pi}\int\big[h_z(\mathsf T_{\rho\rho}+\mathsf T_{zz})-2(h_\rho\mathsf T_{\rho z}+h_z\mathsf T_{zz})\big]dx=\frac14\int_\Pi(h_z\alpha_\rho-h_\rho\alpha_z)\,d\rho dz ,$$
with an absolute constant $C$. $\alpha$ is bounded and continuous up to the rods, and $h$ is constant near all punctures. Integrating by parts over $\{\rho>\epsilon\}$ and letting $\epsilon\to0$,
$$\mathsf D=-\frac14\int_{\mathbb R}\alpha(0,z)\,h_z(0,z)\,dz=-\frac14\Big[\mathsf b_{N-1}\cdot(-1)+\mathsf b_N\cdot1\Big]=\frac14\mathsf b_{N-1}\le0$$
by Lemma 13.7. With Proposition 13.6, $F(\mathfrak c(z''-t))\le(1+Ct^2/d_0^2)F(\mathfrak c(z''))$. Going from $z_N$ to $z'$ in $k$ equal steps and letting $k\to\infty$ gives the claim.

*(b) Merging.* Let $z^{(k)}\downarrow z_{N-1}$ and $\Phi_k=\Phi_{\mathfrak c(z^{(k)})}$. $I(\Phi_k)\le F(\mathfrak c)$ by (a). As in 7.2 (the bounds for the potentials start from arcs $|x|=r$ with large $r$, along which the axis values are $c_0,c_N$ for all $k$) a subsequence converges to a map $\Psi_\infty\in\mathcal W$ with $I(\Psi_\infty)\le\liminf I(\Phi_k)$: weakly in $H^1_{loc}(\Pi)$ for $U$, weakly in $W^{1,p}_{loc}(\Pi)$, $p<2$, for the potentials, and almost everywhere. For a.e. $z\notin\{z_1,\dots,z_{N-1}\}$ the energy of $\Phi_k$ on the line $\{(\rho,z):\rho<1\}$ is bounded along a subsequence (Fatou), and as in the proof of Lemma 7.2 the axis values pass to the limit. So $\Psi_\infty$ has the axis values $c_0,\dots,c_{N-2}$ on $\Gamma_0,\dots,\Gamma_{N-2}$ and $c_N$ on $(z_{N-1},\infty)$. If $c_{N-2}\ne c_N$, then $\Psi_\infty\in\mathcal W(\mathfrak c^*)$ with $N-1$ punctures $z_1,\dots,z_{N-1}$; if $c_{N-2}=c_N$, then $\Psi_\infty\in\mathcal W(\mathfrak c^*)$ with the $N-2$ punctures $z_1,\dots,z_{N-2}$ (for $N=2$ there is nothing to prove, since then $m_0(c_0,c_N)=0$). In both cases the first and last constants are $c_0,c_N$, and by Proposition 13.6 and the induction hypothesis
$$F(\mathfrak c)\ge I(\Psi_\infty)\ge F(\mathfrak c^*)\ge m_0(c_0,c_N).\qquad\square$$


### 13.7 Proof of Theorem 13.1
Let $\Psi$ be as in the theorem and $0<\epsilon<1$. For $t<t'$ let $\mathcal A(t,t')$ be the half circle in $\overline\Pi$ with diameter $[t,t']$ on the axis, $y=\frac{t+t'}2$ its centre, $r=\frac{t'-t}2$ its radius, and $\mathsf B(t,t')$ the ball that it generates. On $\mathcal A(t,t')$ use the parameter $s=\log\cot(\theta/2)$ with respect to the centre $y$, and let $E(t,t')$ be the energy (7.2) of $\Psi$ on this arc. Since $ds=d\mathsf l/\rho$ ($\mathsf l$ the arc length), $E(t,t')\le\int_{\mathcal A(t,t')}\rho\,e_{red}(\Psi)\,d\mathsf l$.

*(a) Choice of a chain of arcs.* Let $I_k=(-L-2+k\epsilon,\,-L-2+(k+\frac12)\epsilon)$, $k=0,\dots,m$, where $m$ is the smallest integer with $I_m\subset(L+1,\infty)$; so $I_0\subset(-\infty,-L)$ and $m\epsilon\le C(L+1)$. For $t\in I_k,t'\in I_{k+1}$ we have $\frac\epsilon4\le r\le\frac{3\epsilon}4$. *Claim:*
$$\sum_{k=0}^{m-1}\frac1{|I_k||I_{k+1}|}\int_{I_k}\int_{I_{k+1}}E(t,t')\,dt'dt\ \le\ \frac C\epsilon\int_{\{\rho<\epsilon,|z|<L+4\}}e_{red}(\Psi)\,dx=:\frac{\eta_\epsilon}\epsilon . \tag{13.13}$$
In polar coordinates about $y$, points of the arc are $(\rho,z)=(r\sin\vartheta,\frac{t+t'}2+r\cos\vartheta)$; the Jacobian of $(t,\vartheta)\mapsto(\rho,z)$ for fixed $t'$ is $\frac r2(1-\cos\vartheta)\ge\frac r2$ if $\vartheta\ge\frac\pi2$, and that of $(t',\vartheta)\mapsto(\rho,z)$ for fixed $t$ is $\frac r2(1+\cos\vartheta)\ge\frac r2$ if $\vartheta\le\frac\pi2$. So integrate the part $\vartheta\ge\frac\pi2$ of the arcs first over $t$ and the other part first over $t'$; with $d\mathsf l=r\,d\vartheta$ each gives at most $\frac{2}{|I_k|}\int\rho\,e_{red}d\rho dz$ over the region swept out, and every point lies in at most three of these regions.

The left-hand side of (13.13) is the expectation of $\sum_kE(t_k,t_{k+1})$, if $t_0,\dots,t_m$ are chosen independently and uniformly in $I_0,\dots,I_m$. So there are $t_k\in I_k$ with $\sum_kE_k\le2\eta_\epsilon/\epsilon$, $E_k:=E(t_k,t_{k+1})$, and such that $\Psi$ is absolutely continuous on all arcs $\mathcal A_k=\mathcal A(t_k,t_{k+1})$. Let $r_k,y_k$ be radius and centre, $\mathsf B_k$ the ball. Then
$$\sum_kr_k\le C(L+1),\qquad\sum_kr_kE_k\le2\eta_\epsilon,\qquad\eta_\epsilon\to0\ \text{ as }\ \epsilon\to0 . \tag{13.14}$$

*(b) Filling.* By Lemma 13.2(a) the potentials have limits $c_k^\pm$ along $\mathcal A_k$ as $s\to\pm\infty$. Let $\Psi_\epsilon=\Psi$ outside $\bigcup\mathsf B_k$, and at the point of $\mathsf B_k$ with distance $r'\in(0,r_k)$ from $y_k$ and angular parameter $s$ let
$$\Psi_\epsilon=\big(U_k(s)+\log\min(1,\tfrac{r'}{r_k^0}),\ v_k(s),\chi_k(s),\psi_k(s)\big),\qquad r_k^0=r_k\min(1,E_k^{1/4}),$$
where $(U_k,v_k,\chi_k,\psi_k)(s)$ are the values of $\Psi$ on $\mathcal A_k$. (If $E_k=0$, all these functions are constant, and I put $\Psi_\epsilon=$ this constant.) $\Psi_\epsilon$ is continuous across $\mathcal A_k$. In $\mathsf B_k$ the radial derivative contributes $4\pi r_k^0$ to $\int e_{red}dx$. For the angular derivatives note that $e^{u}=e^{U}\cosh s/r'$, so $e^{u}$ is $\frac{r_k}{\max(r',r_k^0)}$ times its value at the point of $\mathcal A_k$ with the same $s$; by (7.1) they contribute at most
$$2\pi\int_0^{r_k}E_k\Big(\frac{r_k}{\max(r',r_k^0)}\Big)^4dr'\ \le\ \frac{8\pi}3E_k\frac{r_k^4}{(r_k^0)^3} .$$
If $E_k\le1$, both parts are $\le Cr_kE_k^{1/4}$; if $E_k\ge1$, they are $\le Cr_kE_k$. By (13.14) and Hölder's inequality
$$8\pi\,(I(\Psi_\epsilon)-I(\Psi))\le C\sum_kr_k(E_k^{1/4}+E_k)\le C\Big(\sum_kr_k\Big)^{3/4}\Big(\sum_kr_kE_k\Big)^{1/4}+C\sum_kr_kE_k\ \longrightarrow\ 0\qquad(\epsilon\to0) . \tag{13.15}$$

*(c) Conclusion.* $\Psi_\epsilon\in\mathcal W$. In $\mathsf B_k$ the potentials depend only on $s$, so $\Psi_\epsilon$ has the axis value $c_k^+$ on $(y_k,t_{k+1})$ and $c_k^-$ on $(t_k,y_k)$; above $t_m>L$ and below $t_0<-L$ it equals $\Psi$ and has the axis values $c_+$, $c_-$. So $\Psi_\epsilon\in\mathcal W(\mathfrak c_\epsilon)$ for a set of punctures contained in $\{y_k\}\cup\{t_k\}$ (those points where the two adjacent constants differ), and $c_-,c_+$ are the first and the last constant. If there is no puncture, $c_-=c_+$ and there is nothing to prove. Otherwise Propositions 13.6 and 13.8 give $I(\Psi_\epsilon)\ge F(\mathfrak c_\epsilon)\ge m_0(c_-,c_+)$. With (13.15) this proves Theorem 13.1. $\blacksquare$

### 13.8 Sub-additivity of $m_0$
**Lemma 13.9.** $m_0(c_0,c_2)\le m_0(c_0,c_1)+m_0(c_1,c_2)$, and $m_0$ is continuous on $\mathbb R^3\times\mathbb R^3$.

*Proof.* Continuity is clear. We may assume $c_1=0$. Let $J_i\in\mathbb R$, $\mathsf Q_i\in\mathbb R^2$ be the numbers (13.1) for $(c_0,0)$ and $(0,c_2)$, $m_i=m_0$ of these pairs. For $(c_0,c_2)$ (13.1) gives $\mathsf Q=\mathsf Q_1+\mathsf Q_2$ and $J=J_1+J_2+\mathsf Q_1\times\mathsf Q_2$, where $\times$ is the two-dimensional cross product. For $M\ge0$, $m_0(J,\mathsf Q)\le M$ is equivalent to $|\mathsf Q|\le M$, $|J|\le M\sqrt{M^2-|\mathsf Q|^2}$, and $m_i$ is the number with $|\mathsf Q_i|=m_i\cos\phi_i$, $|J_i|=m_i^2\sin\phi_i$, $\phi_i\in[0,\frac\pi2]$. Let $M=m_1+m_2$, $\mathsf s_i=\sin\phi_i$, $C_*=\cos\phi_1\cos\phi_2$, $\vartheta$ the angle between $\mathsf Q_1$ and $\mathsf Q_2$, $S_*=m_1\mathsf s_1+m_2\mathsf s_2$, $\mathsf p=C_*|\sin\vartheta|$. Then $|\mathsf Q|\le M$,
$$M^2-|\mathsf Q|^2=S_*^2+2m_1m_2\mathsf D,\quad\mathsf D=1-C_*\cos\vartheta-\mathsf s_1\mathsf s_2\geq 0,\qquad |J|\le m_1^2\mathsf s_1+m_2^2\mathsf s_2+m_1m_2\mathsf p=MS_*+m_1m_2\,\mathsf t,\quad\mathsf t=\mathsf p-\mathsf s_1-\mathsf s_2 .$$
So it is enough that $2M^2\mathsf D\ge2MS_*\mathsf t+m_1m_2\mathsf t^2$. If $\mathsf t\le0$, this holds because $m_1m_2|\mathsf t|\le m_1m_2(\mathsf s_1+\mathsf s_2)\le MS_*$. If $\mathsf t>0$, let $\mathsf s=\max(\mathsf s_1,\mathsf s_2)$. As $S_*\le M\mathsf s$, $m_1m_2\le\frac14M^2$, $\mathsf t\le\mathsf p-\mathsf s$ and $\mathsf t\le\mathsf p$, the right-hand side is $\le M^2(2\mathsf s(\mathsf p-\mathsf s)+\frac14\mathsf p^2)\le\frac34M^2\mathsf p^2$. And $C_*+\mathsf s_1\mathsf s_2=\cos(\phi_1-\phi_2)\le1$ gives $\mathsf D\ge C_*(1-\cos\vartheta)\ge\frac12C_*\sin^2\vartheta\ge\frac12\mathsf p^2$. $\square$ (Numerical test with $4\cdot10^6$ random pairs: `code/check_subadditivity.py`.)
## 14. End of the proof of Theorem 3

### 14.1 The maps $\Psi'_n$
Consider the solutions of Proposition 11.5, and for each $n$ the map $\Psi'_n=(U'_n,v'_n,\chi'_n,\psi'_n)$ on $\mathbb R^3$ of Proposition 12.4. ($\pi'$, $\ell$ and the set $\mathsf J$ also depend on $n$: the conformal structure of $\bar q$ does. The surface $\hat{\mathcal O}_d$ and the number $N_*$ do not.) Write $\mathsf a'_n=\mathsf a_n\circ\pi'$. Proposition 11.5(b) and Proposition 12.4(b) give
$$8\pi m+o(1)\ \ge\ \int_{\mathbb R^3}\Big[\mathsf a_n'|\nabla U_n'|^2+\frac{e^{4U'_n}}{\rho^4}|\omega'_n|^2+\frac{e^{2U'_n}}{\rho^2}\big(|d\chi'_n|^2+|d\psi_n'|^2\big)\Big]dx,\qquad\mathsf a'_n\in[\tfrac12,1]. \tag{14.1}$$
In particular $m\ge0$. If $J=Q=0$, this is the assertion of the theorem. *From now on let $(J,Q)\ne(0,0)$.* All energies are bounded by a constant $C$, and by Propositions 11.5(a), 12.4(c)
$$\|U_n'\|_{L^6(\mathbb R^3)}+\|\ell_n\|_{L^6(\mathbb R^3)}+\int_{\mathbb R^3}|\nabla\ell_n|^2dx\le C . \tag{14.2}$$
(If $\mathsf a_n'$ were equal to $1$, Theorem 13.1, applied to $\Psi'_n$, would finish the proof. The limit is needed only to get rid of the weight.)

*Clusters.* By Lemma 12.3 $\mathsf J_n$ consists of at most $N_*$ intervals, of total length $\le C$. After passing to a subsequence their number is constant, and the distance between two neighbouring intervals either is bounded or tends to $\infty$. So, with a fixed number $L_1$, in terms of the coordinate $z$: there are $K_c\ge1$ and points $z_1(n)<\dots<z_{K_c}(n)$ with $z_{j+1}(n)-z_j(n)\to\infty$ and
$$\mathsf J_n\subset\bigcup_{j=1}^{K_c}\big[z_j(n)-L_1,\,z_j(n)+L_1\big].$$
On $(z_j(n)+L_1,\,z_{j+1}(n)-L_1)$ $\Psi'_n$ has a constant axis value $c_j^{(n)}$, $j=1,\dots,K_c-1$; put $c_0^{(n)}=c_-$, $c^{(n)}_{K_c}=c_+$, the axis values on $(-\infty,z_1(n)-L_1)$ and $(z_{K_c}(n)+L_1,\infty)$.

*The constants $c_j^{(n)}$ are bounded.* Suppose $c_{j-1}^{(n)}$ is bounded. For large $n$, on the arcs $|x-(0,z_j(n))|=\mathsf r\in(L_1+1,L_1+2)$ the axis values are $c_{j-1}^{(n)}$ (below) and $c_j^{(n)}$ (above). By (7.2), (14.1) and (14.2) there is $\mathsf r$ in this interval such that $E_{\mathsf r}(\Psi'_n)\le C$ and $\int_{\mathbb R}|U_n'|^6\cosh^{-2}s\,ds\le C$ on the arc. Since $U'_n$ is Hölder continuous in $s$, $|U_n'|\le C$ at $s=0$. Lemma 7.1 at $s=0$, applied from both sides, first bounds $\chi_n',\psi_n',v_n'$ at $s=0$ in terms of $c_{j-1}^{(n)}$, and then $c_j^{(n)}$. So all $c_j^{(n)}$ are bounded, and after passing to a subsequence $c_j^{(n)}\to c_j$; $c_0=c_-$, $c_{K_c}=c_+$.

### 14.2 The limit in a window
Let $j$ be such that $c_{j-1}\ne c_j$, and let $\Psi^j_n(\rho,z)=\Psi'_n(\rho,z+z_j(n))$.

*Compactness.* As in 7.2: on compact subsets $\mathcal K$ of $\Pi$, $U^j_n$ is bounded in $H^1$ by (14.1), (14.2), and the potentials are bounded in $W^{1,p}$, $p<2$, where the additive constants are controlled by Lemma 7.1 on arcs $|x|=\mathsf r\in(L_1,L_1+1)$ [take $\mathcal K$ connected and so large that it contains a part of this shell]. After passing to a subsequence $\Psi^j_n\to\Psi^j_\infty$: $U$ weakly in $H^1_{loc}(\Pi)$, the potentials weakly in $W^{1,p}_{loc}(\Pi)$, $p<2$, all functions strongly in $L^q_{loc}(\Pi)$ for all $q<\infty$ and almost everywhere, $e^{\pm qU^j_n}\to e^{\pm qU^j_\infty}$ in $L^1_{loc}(\Pi)$, and $\omega_n^j\rightharpoonup\omega^j_\infty$ in $L^p_{loc}(\Pi)$. $\nabla U_\infty^j\in L^2(\mathbb R^3)$, $U_\infty^j\in L^6(\mathbb R^3)$. Since $\mathsf a_n'\ge\frac12$, (14.1) and weak lower semicontinuity (as in the proof of Proposition 7.4) give $I(\Psi_\infty^j)\le2m<\infty$, so $\Psi^j_\infty\in\mathcal W$.

*Axis values.* The proof of Lemma 7.2 applies to the arcs $|x|=\mathsf r>L_1$ (for fixed $\mathsf r$ and large $n$ the axis values on them are $c_{j-1}^{(n)}$, $c_j^{(n)}$, which converge). So for almost all $\mathsf r>L_1$ the potentials of $\Psi^j_\infty$ tend to $c_j$ (above) and $c_{j-1}$ (below) along the arc, and by Lemma 13.2(b) $\Psi^j_\infty$ has the axis value $c_j$ on $(L_1,\infty)$ and $c_{j-1}$ on $(-\infty,-L_1)$.

*The region $r\ge R_3$ is not seen.* Let $L>0$, $\mathsf B_L=\{|x-(0,z_j(n))|<L\}$, and let $\hat\theta:\mathbb R\to[0,1]$ be the function with $\hat\theta(t)=0$ for $t\le\frac12$, $\hat\theta=1$ for $t\ge1$, linear in between. With $u_n$ from Proposition 11.5(c) put
$$\hat u_n=\max\big(u_n\circ\pi',\ \hat\theta(\ell_n/n)\big)\in[0,1].$$
$\hat u_n=1$ where $\ell_n\ge n$. In $\mathsf B_L\cap\{\ell_n<n\}$ we have $\bar\rho\circ\pi'=\rho e^{\ell_n}\le L_n=ne^n$ if $n\geq L$. So by (12.2) and Proposition 11.5(c)
$$\int_{\mathsf B_L}|\nabla\hat u_n|^2dx\le\int_{\{\bar\rho\le L_n\}}|\nabla u_n|^2dx+\frac4{n^2}\int_{\mathbb R^3}|\nabla\ell_n|^2dx\to0,$$
$$\int_{\mathsf B_L\cap\{\hat u_n<1\}}\Big[\frac{e^{4U'_n}}{\rho^4}|\omega'_n|^2+\frac{e^{2U'_n}}{\rho^2}\big(|d\chi'_n|^2+|d\psi_n'|^2\big)\Big]dx\le\int_{\{\bar\rho\le L_n,\,u_n<1\}}\Big[\frac{|\omega|^2}{b^4}+\frac{|d\chi|^2+|d\psi|^2}{b^2}\Big]dx\to0 .$$
Now the proof of Lemma 7.3 can be repeated with $\hat u_n$: a subsequence of $\hat u_n(\cdot+(0,z_j(n)))$ converges in $L^2_{loc}(\mathbb R^3)$ to a constant $c_*$; if $c_*<1$, then $d\chi^j_\infty=d\psi^j_\infty=\omega^j_\infty=0$, so the potentials of $\Psi_\infty^j$ are constant and $c_{j-1}=c_j$, a contradiction. So $\hat u_n\to1$. Since $\hat u_n=0$ where $r\circ\pi'\ge R_3$ and $\ell_n\le\frac n2$, and $|\mathsf B_L\cap\{\ell_n>\frac n2\}|\to0$ by (14.2),
$$\big|\mathsf B_L\cap\{r\circ\pi'\ge R_3\}\big|\to0 . \tag{14.3}$$

*The weights.* $\mathsf a'_n(\cdot+(0,z_j(n)))\to1$ in measure on every compact $\mathcal K\subset\Pi$. By (N5), $1-\mathsf a_n\le2\cdot4^{-\gamma_n}$ where $2\delta_n\le Y_n\le\mathcal M_n$ and $\lambda_{ax}=\lambda_r=0$. The measure of the complement in $\mathcal K$ tends to $0$: where $Y_n\circ\pi'\notin[2\delta_n,\mathcal M_n]$, $|U_n'|+\ell_n\ge|U_n\circ\pi'|\ge\min(\log\frac n2,n)$, which happens on small sets by (14.2); where $\lambda_{ax}\circ\pi'>0$, $\rho e^{-U_n'}=b\circ\pi'<e^{-j_a}$ by Proposition 12.4(a), so $U_n'>j_a+\log\rho$; and $\lambda_r\circ\pi'>0$ only where $r\circ\pi'>R_3$, see (14.3).

### 14.3 Conclusion
As in the proof of Proposition 7.4, for compact $\mathcal K\subset\Pi$ weak lower semicontinuity gives
$$\int_{\mathcal K}e_{red}(\Psi^j_\infty)\,dx\ \le\ \liminf_{n\to\infty}\int_{\mathcal K+(0,z_j(n))}\Big[\mathsf a_n'|\nabla U_n'|^2+\frac{e^{4U'_n}}{\rho^4}|\omega'_n|^2+\frac{e^{2U'_n}}{\rho^2}\big(|d\chi'_n|^2+|d\psi_n'|^2\big)\Big]dx .$$
For different $j$ the sets $\mathcal K+(0,z_j(n))$ are disjoint for large $n$. So with (14.1), and $\mathcal K\uparrow\Pi$,
$$m\ \ge\ \sum_{j:\,c_{j-1}\ne c_j}I(\Psi^j_\infty).$$
By Theorem 13.1 $I(\Psi^j_\infty)\ge m_0(c_{j-1},c_j)$, and by Lemma 13.9 (and $m_0(c,c)=0$)
$$m\ \ge\ \sum_{j=1}^{K_c}m_0(c_{j-1},c_j)\ \ge\ m_0(c_-,c_+)=\Big(\frac{Q^2+\sqrt{Q^4+4J^2}}2\Big)^{1/2}. \qquad\blacksquare$$

*Remarks.* (1) The proof does not say that the limit configuration has one black hole; it only uses that splitting into several clusters does not decrease the sum of the masses below $m_0$ of the total charges (Lemma 13.9). (2) If $\Sigma$ is connected and $M$ simply connected, then $\ell_n\to0$, $K_c=1$, and one is back in Sections 7 and 8.

*[Omitted from this document: Remark (3) of 14.3 (Theorem 3′), Sections 14.4–14.11 (complements: strict inequality, equality, further ends, other boundary conditions), Section 15 (computer checks and numerical experiments; see Part I §7) and Section 16 (relation to the literature; see Part I §5).]*

## 17. Facts quoted without proof, and limitations

**Quoted facts.** The proof uses the following known results. I did not re-prove them, and except where indicated I quote them from general knowledge, without having opened a source.

* Existence of the global coordinates (1.2) with their fall-off: [CN, Theorem 2.2] and [Ch] (opened). Potentials (1.3) and the scalar curvature formula for metrics of the form (1.2): [BKS, Section 2] (opened). The curvature formula is also confirmed by `check_mass_identity.py` and `axisym_system.py`.
* Section 9.2(a): Lefschetz duality and representation of two-dimensional homology classes by embedded surfaces; lifting of paths for circle actions; Riemann mapping theorem for the orbit surface and isothermal coordinates invariant under a finite rotation group; Poincaré and Sobolev inequalities for functions of bounded variation.

*[Omitted from this document: the quoted facts used only in Section 9.3.]*

* Sections 9.2(b), 10.2: existence and regularity of the boundary of the trapped region [AM, Theorem 7.3, Remark 7.4], and the topology theorem [Ga, Theorem 3.1] (both opened, not re-proved). They are used only if $\Sigma$ has toroidal components. For this reason the Main Theorem was also tested directly for toroidal boundaries, without this reduction (`torus_boundary_search.py` [not included], Section 15 [not included]): no violation in 375 data sets, and none in the minimizations. In four of these data sets the sphere with $\theta_+=0$ around the torus, whose existence the two theorems assert, was computed (`check_torus_horizon.py` [not included]).
* Section 2: measurable Riemann mapping theorem (in the plane), including uniqueness up to conformal maps.
* Section 5: Schauder estimates; Hölder estimates for the gradient of solutions of quasilinear equations (Ladyzhenskaya–Uraltseva); De Giorgi–Nash–Moser and Meyers estimates; $W^{2,p}$ estimates, $p$ near $2$, for linear elliptic equations in non-divergence form in two variables with bounded measurable coefficients; Leray–Schauder degree.
* Sections 1, 6, 7: relative isoperimetric inequality and Sobolev inequality outside a ball; capacity of a disc ($\int|\nabla u|^2\ge8\varrho$); Moser–Trudinger inequality.
* Section 8: Hardy's inequality; for simply connected spaces of nonpositive curvature: $\exp^{-1}$ does not increase distances, convexity of $|{\rm Jacobi\ field}|^2$, Hessian comparison for the distance function.

* Section 11: Caccioppoli, Sobolev and Hardy inequalities; Hopf lemma.
* Section 12: uniformization of simply connected Riemann surfaces with boundary; deck transformations act by Möbius transformations; representation of positive harmonic functions on the half-plane (Herglotz) and their boundary values; the fundamental group of a compact surface with boundary is torsion-free; additivity of the Euler characteristic with compact supports.
* Section 13: solution of the Dirichlet problem for harmonic maps into simply connected complete manifolds of nonpositive curvature (Hildebrandt–Kaul–Widman, Hamilton) and the interior gradient estimate for such maps (Cheng); $\Delta d(\Phi,\Phi')\ge-|\tau(\Phi')|$ for a harmonic map $\Phi$ and a map $\Phi'$ (Schoen–Yau, Jäger–Kaul); polar sets are removable for bounded (sub)harmonic functions; $W^{2,p}$ and Sobolev embedding theorems.

*[Omitted from this document: the quoted facts used only in Sections 14.4–14.11, and the run's list of limitations (see Part I §§3, 6 and 8).]*


---

## References

Opened by the run in the arXiv version unless noted (bibliographic data as given in the run's Section 16, not included); [33] and #7018 were opened during the preparation of this submission.

- **[ABR]** S. Axler, P. Bourdon, W. Ramey, *Harmonic Function Theory*, 2nd ed., Springer GTM 137, https://axler.net/HFT.pdf (opened during the preparation of this submission).
- **[AM]** L. Andersson, J. Metzger, *The area of horizons and the trapped region*, Commun. Math. Phys. 290 (2009) 941, [arXiv:0708.4252](https://arxiv.org/abs/0708.4252).
- **[AY]** A. Alaee, S.-T. Yau, *Positive mass theorem for initial data sets with corners along a hypersurface*, [arXiv:1906.08796](https://arxiv.org/abs/1906.08796).
- **[BKS]** E. T. Bryden, M. A. Khuri, B. D. Sokolowsky, *The positive mass theorem with angular momentum and charge for manifolds with boundary*, J. Math. Phys. 60 (2019) 052501, [arXiv:1806.10526](https://arxiv.org/abs/1806.10526).
- **[Ch]** P. T. Chruściel, *Mass and angular-momentum inequalities for axi-symmetric initial data sets. I. Positivity of mass*, Ann. Phys. 323 (2008) 2566, [arXiv:0710.3680](https://arxiv.org/abs/0710.3680).
- **[CK1]** Y. S. Cha, M. A. Khuri, *Deformations of axially symmetric initial data and the mass–angular momentum inequality*, Ann. Henri Poincaré 16 (2015) 841, [arXiv:1401.3384](https://arxiv.org/abs/1401.3384).
- **[CK2]** Y. S. Cha, M. A. Khuri, *Deformations of charged axially symmetric initial data and the mass–angular momentum–charge inequality*, Ann. Henri Poincaré 16 (2015) 2881, [arXiv:1407.3621](https://arxiv.org/abs/1407.3621).
- **[CN]** P. T. Chruściel, L. Nguyen, *A lower bound for the mass of axisymmetric connected black hole data sets*, Class. Quantum Grav. 28 (2011) 125001, [arXiv:1102.1175](https://arxiv.org/abs/1102.1175).
- **[DG]** S. Dain, M. E. Gabach-Clement, *Geometrical inequalities bounding angular momentum and charges in General Relativity*, Living Rev. Relativ. 21 (2018) 5, [doi:10.1007/s41114-018-0014-7](https://doi.org/10.1007/s41114-018-0014-7), [arXiv:1710.04457](https://arxiv.org/abs/1710.04457).
- **[Ga]** G. J. Galloway, *Rigidity of marginally trapped surfaces and the topology of black holes*, [arXiv:gr-qc/0608118](https://arxiv.org/abs/gr-qc/0608118).
- **[HKWX]** Q. Han, M. Khuri, G. Weinstein, J. Xiong, *The mass–angular momentum inequality for multiple black holes*, [arXiv:2501.15093](https://arxiv.org/abs/2501.15093).
- **[HKWX0]** Q. Han, M. Khuri, G. Weinstein, J. Xiong, *Asymptotic analysis of harmonic maps with prescribed singularities*, [arXiv:2212.14826](https://arxiv.org/abs/2212.14826) (abstract opened during the preparation of this submission; the full text was opened by the audit).
- **[HKWX2]**, **[HKWX3]**, **[HKWX4]** Q. Han, M. Khuri, G. Weinstein, J. Xiong, *Kerr black hole uniqueness*, [arXiv:2608.23325](https://arxiv.org/abs/2608.23325); *Electrovacuum black hole uniqueness*, [arXiv:2609.11140](https://arxiv.org/abs/2609.11140); *First law of thermodynamics for interacting charged black holes and applications*, [arXiv:2611.02663](https://arxiv.org/abs/2611.02663).
- **[Ja]** J. S. Jaracz, *Nonexistence of solutions to the coupled generalized Jang equation/zero divergence system*, Class. Quantum Grav. 40 (2023) 195013, [arXiv:2304.09332](https://arxiv.org/abs/2304.09332).
- **[KW]** M. Khuri, G. Weinstein, *The positive mass theorem for multiple rotating charged black holes*, Calc. Var. Partial Differential Equations 55 (2016), no. 2, [arXiv:1502.06290](https://arxiv.org/abs/1502.06290).
- **[LS]** J. Leray, J. Schauder, *Topologie et équations fonctionnelles*, Ann. Sci. École Norm. Sup. (3) 51 (1934) 45–78, http://www.numdam.org/item?id=ASENS_1934_3_51__45_0 (opened during the preparation of this submission).
- **[Me]** N. G. Meyers, *An $L^p$-estimate for the gradient of solutions of second order elliptic divergence equations*, Ann. Scuola Norm. Sup. Pisa (3) 17 (1963) 189–206, http://www.numdam.org/item?id=ASNSP_1963_3_17_3_189_0 (opened during the preparation of this submission).
- **[SZ]** R. Schoen, X. Zhou, *Convexity of reduced energy and mass angular momentum inequalities*, Ann. Henri Poincaré 14 (2013) 1747, [arXiv:1209.0019](https://arxiv.org/abs/1209.0019).
- **[33]** OpenAI, *The Kerr–Newman Penrose inequality for axisymmetric electrovacuum exteriors*, preprint dated 5 October 2026 (unrefereed), https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/paper.pdf (the label is that of #7018).
- **#7018** X. Bai, *[PC-12661] Solution: Partial results on the Kerr–Newman mass–angular momentum–charge bound with a weakly trapped inner boundary*, Physics Commons issue #7018, https://github.com/OpenRSI-Foundation/physics-commons/issues/7018, materials at https://github.com/wwwbxy123/physics-commons-solutions/tree/4b6c33d6e87a5754ab914e2903f7d0f44c88a980/pc-12661.
