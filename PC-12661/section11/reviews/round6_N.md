# Round 6, reviewer N: Section B.R of `carryover.md` ("Results used that are not in A.R")

Started 2026-12-29 09:32:09 UTC. First complete text of this report 09:46; after that I compared its quotations and references once more with the files and sources, corrected one quotation, one formula and the times, and added Section 8; end about 09:52 UTC (`date -u`).

**Object:** the versions `carryover.md` (09:30:31, md5 33db07f8...), `short_version.md` (09:30:31, md5 dc9921da...), `README.md` (09:31:44, md5 6aedde9b...), copied to `/tmp/refN_round6` at the start. Sections 0-7 are about these versions, and line numbers `l.` refer to this `carryover.md`. All three files were changed (not by me) at 09:48-09:49, while I was checking this report. Section 8 is a short check of these changes.

**Result: FATAL 0, GAP 0, MINOR 4, COSMETIC 6.** I tried to refute the short proofs (b1)-(b14) and the attributions in (a) and could not. What I found are omissions that can be closed by one sentence each. In the version of 09:49 N1-N9 are repaired (N4 and N9 up to two small remarks, L1 and L2 in Section 8, both COSMETIC).

## 0. Diff

Compared with `/workspace/scratch/forN/`: apart from B.R only these places changed: the end of the paragraph after the table "Outcome" (l. 21), the last paragraph of `short_version.md`, one paragraph, one sentence on the re-run and one table row in `README.md`. As announced. Every item of the old list in B.R has a counterpart in the new one; nothing was dropped silently.

## 1. Findings

**N1 (MINOR), (b3), used for (B0.1).** (b3) treats invariant functions and invariant symmetric 2-tensors on R^2. That is enough for (B0.2). For the chart (Gamma) the metric on R^2 x R also has the components g_{sa} dy^a ds, i.e. an invariant *1-form* on R^2 (depending on s). The proof of (B0.1) uses that its angular part is t^2 gamma_{s phi} with gamma_{s phi} a smooth function of (t^2, s) (it enters G = gamma_ss - t^2 gamma_{s phi}^2/gamma_phiphi). This case is not in (b3). It is true, by the same argument: for Re(beta d ybar) invariance means beta(t e^{i phi}) = e^{i phi} beta(t), so beta(t) is odd, beta(y) = y k(t^2), and the form is k_1 t dt + k_2 t^2 dphi (checked symbolically). *Fix:* add this sentence to (b3). (I count this as MINOR and not as GAP, because the missing case is the same argument once more and (B0.1) is true as stated.)

**N2 (MINOR), (a), "*Riemann mapping theorem*, for smooth domains ... (Proposition B.6, Step 1 ...)".** The source states the smooth version for bounded simply connected *plane* domains. In Step 1 (l. 192) the theorem is applied to the double of Omega with infinity added. This is an abstract Riemann surface (it contains a strip through the unknown part of O up to x_1), not a plane domain. One needs the uniformization theorem first. It is a section of the same Wikipedia article, and [A §17] quotes it for Section 12, so the step is covered, but B.R does not say so. *Fix:* "a slightly larger open disc in the doubled surface is conformal to a plane domain (uniformization theorem, same article); the closed disc then is a smooth bounded plane domain." For (b8) the citation is exact, because there the domain is chosen in an isothermal chart.

**N3 (MINOR), (a), arXiv:1903.11301.** "conformal for the structure of A" is not defined in this item, and the source is inconsistent exactly here. Its formulas (1.6), (1.8) and Theorem 2.2 belong to A = sqrt(det q) q^{-1}, i.e. F is conformal for the metric A^{-1}. Its introduction (pp. 1-3) says that F is conformal for ds^2 = a_11 dx^2 + 2 a_12 dx dy + a_22 dy^2, i.e. for the metric A. This is false with (1.6): for F(z) = z + k zbar, 0<k<1, the pull-back metric is proportional to diag((1+k)^2,(1-k)^2), and A is proportional to diag((1-k)^2,(1+k)^2). A reader who looks up the meaning in the introduction gets a false version of the statement in B.R. The use in the text is right: A = sqrt(det qbar) qbar^{-1} in B5 and (B3.2), and the check script uses this matrix. *Fix:* write "conformal for the metric A^{-1}, i.e. A = sqrt(det qbar) qbar^{-1}; this is (1.6), (1.8) there". Warning: Lemma 2.3 of that paper ("the inverse of an A-quasiconformal map is A^{-1}-quasiconformal") is false in general (F(z) = e^{ia}(z + k zbar): the inverse has dilatation -k e^{2ia}, not -k). B.R does not use it, and should not.

**N4 (MINOR), l. 21 and `short_version.md` ("listed in B.R, each with a source or a short proof").** This is almost true, not literally. Used in proofs and in none of A.R, [A §17], B.R:
 * the change of variables for the quasiconformal chart w in (B0.4), which is stated for all measurable G >= 0 and every qbar as in B0. It follows from Theorem 2.2 of arXiv:1903.11301 applied to all open subsets, but the item names only Proposition B.6, Step 3 as the place where "int Jac F = area" is used. (In the only application, the second proof of Lemma 11.3, (f, rhobar) is a solution, w is piecewise smooth by Lemma B.5, and the classical formula suffices.)
 * elementary facts: existence of harmonic conjugates on simply connected domains (Lemmas B.1, B.3(c)); the normal form w^{k+1} at a critical point (Lemma B.3(b), "2k+2 arcs"); a local homeomorphism that is injective on a compact set is injective near it (Lemma B.3(c), the rectangle); smooth extension of a metric across a smooth boundary (Lemma B.5, (b8)); a C^1-small change of the identity on an annulus is a homeomorphism (Proposition B.6, Step 4).
 None of them is in doubt. *Fix:* add "(B0.4)" to the places of arXiv:1903.11301 and one sentence "elementary facts of this and that kind are used without mention", or write "apart from elementary facts".

**N5 (COSMETIC), places of use.** Not named: (b3) is also used in Lemma B.7 (odd functions, rhobar = t h_1(t^2,s), rhobar = theta h_1(theta^2,r)); [Ki] in Proposition B.6, Step 5 (continuity in t up to |Z|=R, "by the estimates for transmission problems"); (b5) in B3, item 3, and B6 (lift to the slices); the open mapping theorem in B1b ("since Zbar is open"), the identity theorem in Lemma B.3(a). I found no place that is named wrongly.

**N6 (COSMETIC), (b1).** "near the pole there are no other fixed points" is asserted without a reason. Reason: the foot point on Sigma_i of a fixed point near Sigma_i is fixed, and fixed points of the action on Sigma_i are isolated.

**N7 (COSMETIC), (b8).** log|f| is -infinity at the zero of f, so the Hopf lemma of the source (harmonic on all of Omega) applies to the domain minus a small disc about this zero.

**N8 (COSMETIC), "A.R quotes its results from memory"** (`README.md`; similarly B.R, first paragraph). Not all of them: A.R has a paragraph "Opened sources" ([Me, Theorem 2], [Ch], [CN]). "most of its results" would be exact.

**N9 (COSMETIC), l. 21.** The old sentence said "most of them quoted from memory". The new one no longer says that the results of A.R are quoted from memory; one has to read B.R for that. Half a sentence would restore it. It would also help to say in B.R which facts of A.R that the new proofs use have no source in (a): mainly the Hoelder continuity of the inverse quasiconformal map (Lemma B.5, property (3)), the Schauder estimates (B6), and the inputs of A7 (B7).

**N10 (COSMETIC), Rellich-Kondrachov.** The article also states the embedding theorem for compact manifolds with C^1 boundary under k - n/p > l - n/q. For k=1, l=0, p=q=n=2 this is the case used, so the detour over p<2 is correct but not necessary.

## 2. (a) Completeness: standard results used in the proofs, and where they are covered

| Place | Result | Covered by |
|---|---|---|
| B0, charts | fixed point set; Gauss lemma; invariant functions and tensors | (b1), (b2), (b3) - except the 1-form, N1 |
| B0 | O minus Gamma connected | (b4) |
| B0, Lemma 11.1(i) | Hardy, Riesz representation, decay | [A §11.1, §17]; decay also (b13) |
| Lemma B.1 | measurable Riemann mapping theorem with uniqueness | [A §17], (a) |
| | invariant isothermal chart at e_l | (a), (b14), [A §17] |
| | traces, even/odd extension, capacity | (a) *Trace operator*, (b5), (b6) |
| | invariance of the Dirichlet form, F and F^{-1} preserve W^{1,2}_loc | (a) arXiv:1903.11301 (N3), *Quasiconformal mapping* |
| | Weyl's lemma; harmonic conjugate | (a); not listed (N4) |
| | charts are holomorphically compatible | A.R |
| Lemma B.2 | identity theorem, open mapping theorem | (a) |
| Lemma B.3 | isolated zeros; normal form; rectangle; conjugate in {r>R} | (a); not listed (N4); (b13) |
| (B0.4) | change of variables for w | source in (a), place not named (N4) |
| B1a | maximum principle, unbounded plane domains | A.R |
| B1b | argument principle, preimages, plane domains, classification, Jordan | (a), (b9), (b10) |
| Lemma B.4 | Poisson integral outside a disc, conjugate kernel, reflection | A.R, (a), (b13) |
| B2 | Laurent series, reflection, Schwarz-Pick, maximum principle; [Ch] | (a), (b13), A.R |
| (B3.1) | degree of a meromorphic 1-form; chi of a double | (a); [A §17] (additivity) |
| Lemma B.5 | weak solutions, Hoelder inverse, transmission regularity, isothermal coordinate | A.R; [Ki]; (a) |
| B3, items 3, 6 | invariance of the Dirichlet form, W^{1,2}_loc | (a) |
| Prop. B.6(b) | scalar curvature of a conformal metric | (a) |
| Prop. B.6, Step 1 | uniformization, smooth Riemann mapping theorem | (a) in part, [A §17] (N2) |
| Step 3 | area theorem, Koebe, absolute continuity on lines, area = int Jac, Montel, Rellich, traces in L^2, gluing, Weyl, reflection, maximum principle | (a), (b6), (b7), (b11), A.R |
| Steps 4, 5 | interior estimates, Hurwitz; transmission estimates, argument principle | A.R, (a), [Ki] |
| Prop. B.6' | small perturbation theorem; L^6 estimate; W^{2,6} in C^{1,1/2}; De Giorgi; Caccioppoli; C^{1,alpha} transmission estimate | [Wa]; (b12), (a); (a); (a); [A §17]; [Ki] |
| Lemma B.7 | interior, Neumann and transmission regularity, Hopf at the poles, divergence theorem | A.R, (b8), [Ki], (a) and [A §11.1, §17], A.R |
| B5 | Meyers, difference quotients, Sobolev in 2D, even reflection, capacity | A.R, (b6), (b5) |
| B6 | Rellich, traces, Arzela-Ascoli, Schauder | (a), A.R |
| B7 | Krylov, interior gradient Hoelder estimate, Schauder | A.R (A7) |

## 3. (b) The short proofs

I derived all fourteen again. "used for" = what the text needs at the named place.

* (b1), (b2): correct (N6). They give what B0 needs: Gamma is a geodesic, {t=0} in (P), no dt-cross terms.
* (b3): correct. With the trace part T delta and k = k_1 + i k_2 one gets the form used in B0 with a = T - k_1 t^2, b = 2k_1, c = k_2, i.e. h_tt = a + b t^2, h_{t phi} = c t^3, h_{phi phi} = a t^2. Missing 1-form: N1.
* (b4): correct, also at the poles (half ball minus the axis is connected).
* (b5): correct; the term int u phi d(eta_eps) is at most C ||u||_{L^2(B_eps)} ||grad eta_eps||_2.
* (b6): correct. At a pole the reflections are done one after the other, each across a straight segment; that is enough. The converse is what makes phi_s an element of H in Lemma B.1.
* (b7): correct; applied to the two rings in Step 3, where the functions and their Dirichlet integrals are bounded (the image of {R<|Z|<2R} lies in |w| <= 8R by (b11)).
* (b8): correct (N7). It gives smoothness up to the boundary for weak solutions with free test functions. At points of sigma the metric is smooth up to sigma. At a pole, after t -> -t, the metric is smooth on the half disc {d>=0} because f, N are smooth functions of (t^2,d), and the odd extension of rhobar is a weak solution with free test functions on {d=0}. So (b8) proves what Lemma B.7 uses.
* (b9): correct, with the Jordan curve theorem only. I checked the step "k disjoint connected open sets, one for each C_j" (the side of J_j that does not contain the connected image; both sides of J_j are seen in a two-sided collar), the nesting, that the closures stay disjoint, and the last assertion on limit points.
* (b10): correct; properness comes from Zbar -> infinity at infinity. With (b9) the argument "If O-hat is not a disc" in B1b is complete: W is connected, large values are taken once, openness extends injectivity to the segments, D lies in {Re>0}, every C_j contains a point of Gamma or infinity, so all components of the complement meet the connected set iR + infinity, hence k=1.
* (b11): correct, constant 4R included; used with w_0 = 0.
* (b12): correct, including the sign in d_i d_j = -R_i R_j Delta, C^1 across |y|=1, and the factor 2 (in fact 2^{1/6}). It applies to chi u in part (c), since u is C^2 up to |y|=1 and chi can be supported where (b) of that proof holds.
* (b13): correct; o(1/|Z|) is the gradient estimate for harmonic functions. The sign and the factor of the kernel in Lemma B.4 are right (I also recovered Im G from Re G numerically, error 3e-16).
* (b14): correct; the derivative of the averaged chart at 0 is p, not 0.

**`check_br_facts.py`.** Run from a copy: 6.1 s, output identical to the saved one, 13 x PASS. Every check tests what its name says. Limits, all visible from the names: (b3) third check is one example; (b11) are ellipses and the segment; Theorem 2.2 is tested for affine maps only (it belongs to (a), while the README row says "(b)"); the constant 2C of (b12) and (b1), (b2), (b4), (b6)-(b10) are not tested. I added (`/tmp/refN_round6/scripts/indep_checks.py`, `example_convention.py`): Theorem 2.2 for the non-affine map z|z|^0.7 followed by w+0.2w^2 (both Dirichlet integrals 14.00929213, int Jac = area 3.34044641), (1.6) for it, the 1-form of N1, the rotated Koebe functions for (b11) (max|k| = 4.0000), the norm ratio in (b12) (1.081 <= 2^{1/6}).

## 4. (c) The sources

Opened by me: arXiv 1903.11301v2 (same file as the author's), 2206.07884, 1111.5888, 1810.03003, 0710.3680; Wikipedia *Kelvin transform*, *Riesz transform*, *Hopf lemma*, *Quasiconformal mapping*, *Koebe quarter theorem*, *Riemann mapping theorem* (raw text, all six byte-identical with the author's copies). The other articles I read in the author's copies; every article named in (a) is there.

* **1903.11301, Theorem 2.2.** States what is attributed to it: A symmetric, measurable, uniformly elliptic, det A = 1 (class M^{2x2}, p. 1); Omega, Omega' plane domains; F a homeomorphism; "A-quasiconformal" = quasiconformal with the dilatation (1.6); isometry of L^{1,2}(Omega') onto its image in L^{1,2}_A(Omega). (1.6) and (1.8) are consistent and belong to A = sqrt(det q) q^{-1} (N3). I read the proof of the direction used (pp. 6-7: chain rule, change of variables, density); it is in order. The inverse: "it is known that the inverse mapping to phi is again K-quasiconformal" (p. 6, proof of Lemma 2.1); also in the Wikipedia article. The consequence in B.R is correct: apply the theorem to F on subdomains, and for u o F^{-1} use that F^{-1} is quasiconformal (with its own matrix), then the formula for F; the bilinear form follows by polarization. "int Jac F = area" follows with u = Re w.
* **[Ki], Theorem 1.8** (with (1.6)-(1.15)): as described, including the additional assumption (1.15) u in C^{m,gamma}, gamma <= 1/4, and the interface in C^{m+1,gamma}. The induction in B.R is the right way to use it.
* **[Wa], Theorem 1.1**, hypotheses H1-H5 with phi = 0: as used; it calls itself the parabolic analogue of Savin's result.
* **Alessandrini-Nesi, Section 2, (2.1)-(2.7)**: as described, with the attribution to Bers-Nirenberg and Bojarski.
* **[Ch, Theorem 2.7, (2.46)]**: as described in B2 (k >= 5, o_k(r^{-1/2})).
* **Wikipedia**: the statements are there in the generality used, with the exception N2. Remarks: *Area theorem* states the coefficient inequality, but the area formula used in (b11) is written out in *Koebe quarter theorem*; *Schwarz reflection principle* treats the half plane and says in one sentence that it adapts to harmonic functions, the circle in Step 3 needs a Moebius map; *Hilbert's nineteenth problem* states De Giorgi's theorem for div(A grad u) = 0 without right-hand side, which suffices (apply it to v_j and interpolate).

## 5. (d) Honesty

"I read the statements, not the proofs" is in B.R, `short_version.md` and `README.md`; that most sources are Wikipedia articles is said in the last two and is evident from the list in B.R; what was not opened (Li-Vogelius, Li-Nirenberg, Savin) is named. That is clear enough. No sentence claims a check that was not made. The only sentence that claims slightly more than was done is "each with a source or a short proof" (N4); two sentences on A.R could be more exact (N8, N9).

## 6. Verdicts

| Item | Verdict |
|---|---|
| (a) completeness of the list | NOT REFUTED BUT INCOMPLETE (N2, N4; only elementary facts, or facts covered by the package or by a source already in the list) |
| (b) short proofs (b1), (b2), (b4)-(b14) | NOT REFUTED |
| (b3) | NOT REFUTED BUT INCOMPLETE (N1) |
| (c) sources | NOT REFUTED (N2, N3: wording) |
| (d) honesty | NOT REFUTED |
| Verdicts B1-B8 of the write-up | not affected by anything in B.R |

## 7. Not checked

The proofs in B0-B8 themselves (I read all of them, but only to find the standard results they use and to compare these uses with B.R); `map.md`; the other scripts; the proofs in the sources, except the direction of Theorem 2.2 named above; whether the results that A.R quotes from memory are stated correctly there.

## 8. The later version (`carryover.md` of 09:49:11, md5 02c5a1b3...)

I read only the lines that differ from the version of 09:30 (l. 21, B.R; one paragraph and one table row in `README.md`; the last paragraph of `short_version.md`; the script `check_br_facts.py`).

* N1-N9 are repaired (N4 and N9 up to L1 and L2 below), and the new sentences are correct. In particular: the 1-form in (b3) (Re k t dt + Im k t^2 dphi, verified independently, also its invariance in Cartesian form); the metric in the item on arXiv:1903.11301 (A^{-1} is conformal to qbar; I compared (1.6) for A with the classical Beltrami coefficient of qbar for 40 random metrics); "F and F^{-1} map null sets to null sets, and the usual formula for the change of variables holds" (for F by the area formula on open sets and absolute continuity of the integral; for F^{-1} one has to apply the theorem to F^{-1}, which is quasiconformal, too); the uniformization theorem in Step 1; the five facts in (c). N10 was not taken up; that is not necessary.
* `check_br_facts.py`, run from a copy: 6.2 s, all 14 checks PASS, output identical to the saved one. The new check tests what its name says. My checks: `/tmp/refN_round6/scripts/later_version_checks.py`, 7 x PASS.

Two remarks, both COSMETIC:

* **L1**, B.R, second paragraph (l. 366), list of the results of A.R that "do not occur in (a)". "apart from the divergence theorem" can be read as if (a) contained the divergence theorem; meant is that the list is complete except for it. It is not quite complete: "uniqueness for (5.2) by the maximum principle" (A.R, used in B6, Step 4, l. 301) is missing, and the maximum principle in {r>R} is also used in B2 (l. 139 and l. 145). *Fix:* "Besides the divergence theorem, the following results ... do not occur in (a): ... (B1a, B2, Proposition B.6) ... and the uniqueness for (5.2) by the maximum principle (B6)".
* **L2**, l. 21, last sentences. "The others" can be read as "the other results of A.R", and the elementary facts of (c), which have neither a source nor a proof, are not mentioned (`README.md` and `short_version.md` do mention them). *Fix:* "Those that are not in A.R are listed in B.R, with a source, of which I read only the statement, or with a short proof; a few elementary facts are only named."

Verdicts for the later version: (a) NOT REFUTED, (b1)-(b14) NOT REFUTED, (c) NOT REFUTED, (d) NOT REFUTED. Changes made after 09:49:11 are not covered.

END OF REPORT
