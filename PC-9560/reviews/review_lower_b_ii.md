> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 7 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report on Section 4, part II: Theorem 4.1(ii), Corollary 4.2, Lemma 4.3, Section 4.5, Remarks 4.6

Time stamp (`date -u`): Wed Dec 30 16:34:06 UTC 2026

Text reviewed: `solution/solution.md`, lines 380-429 and 569-629 (71774 bytes, modified 2026-12-30 15:43:22 UTC,
sha256 `c2a40078f671e383032677ff5f760414241811808d598cc47fabe92567bc6ddc`). `l.` means a line of this file; subtract 379 for `solution/parts/04_lower_b.md`.
Taken as given, as instructed: Theorem 2.1 and Theorem 3.1. Not my part: Sections 4.3-4.4 and Theorem 4.1(i).
[E1] = Eichmair, arXiv:0805.4454, [E2] = arXiv:0711.4139, [B] = `sources/gh/pc9558/proof.md`. I read the sources stored under `sources/`. "F1", "F2", ... are the findings of Section 2.

## 0. Result in short

I looked for a gap and did not find one. I went through my part line by line; there is no step that I could not follow, and lines that are not mentioned below are correct.

* **Theorem 4.1(ii) is proved, given Theorem 3.1 and [E1].** For orientable exteriors the printed proof is correct; only routine details are missing (F4, F5, F7, F8). For all exteriors in ℬ_r(Λ) it is correct after a one-paragraph fix (F1).
* **Corollary 4.2:** (1) and (3) are proved. (2) follows correctly from Theorem 4.1(i), which I did not review.
* **One statement about the scope is wrong as written.** l.409 describes the set of uncovered exteriors as smaller than it is, and l.620 has the same defect in part (F2). This must be corrected before the result is announced.
* Remark 3 (closed generalized apparent horizons in Minkowski space) is right. I confirmed it in another parametrization, found a short proof by hand, and built a complete asymptotically flat slice that contains such a surface.

## 1. Verdict for each item

### Item 1. Definitions, scaling, exteriors of Theorem 2.1: **correct**

> l.391: "X ∈ ℬ_r(Λ), Λ ≥ 1, if X obeys rule (b), the normal exponential map of ∂X is a diffeomorphism of ∂X×[0,r³/Λ) onto a neighbourhood of ∂X, and there |∇^j Rm_{g_X}| ≤ Λ r^{-6-3j}, j = 0,1."

* Dividing lengths by r³ multiplies |∇^jRm| by r^{6+3j}. This gives exactly l.575: collar width 1/Λ and |∇^jRm| ≤ Λ. In the collar d is the distance to ∂X, because a shortest path to ∂X is a normal geodesic and the normal map is injective.
* **No bound on K is used.** K enters in four places only: Theorem 3.1; tr_{S_n}K → 0, which is boundary data; the C^{1,γ} regularity of K'_n that [E1] needs for each fixed n, without uniformity in n; and rule (b). So l.577 "Nothing is assumed about K in X_n" is right.
* The exteriors of Theorem 2.1 (l.404-407) are in both classes for small r. In original units |∇^jRm| = O(r^{-j}) and |K| = O(1), so they need only Λ ≥ Cr⁶ and c(r) ≥ Cr³. Numbers: script c6 in Section 3.

### Item 2. Lemma 4.3: (c) **correct**; (a), (b) **correct after a stated fix** (F1, needed only if X is not orientable; F4 and F5 are steps that are too short)

> l.424: "The same theorem with Ω = int X∩{|x| < ϱ}, ∂_2Ω = ∂X (X extended a little beyond ∂X). A component of T := Σ that meets ∂X would have to coincide with ∂X, which is impossible since H_{∂X} ≠ |tr K|."
> l.425: "The theorem also says that T minimizes area with respect to variations in Ω̄', which is |∂E| ≤ |∂F| for E ⊂ F ⊂ {|x| ≤ ϱ}."

Comparison with [E1, Theorem 1.1]:

* *Boundaries and normals.* [E1] asks H > |tr p| on ∂_1Ω (normal out of Ω) and H ≤ |tr p| on ∂_2Ω (normal into Ω). With ∂_1Ω = {|x| = ϱ} and ∂_2Ω = Γ or ∂X this is what l.422 and l.424 have. In [E1] the normal of Σ points into Ω', that is out of E, as in l.419.
* *Completeness and orientation.* [E1] works on "a complete oriented Riemannian manifold". The text deals with completeness too briefly (F4) and does not mention orientation (F1).
* *Contact of Σ with ∂X.* Excluded already by the strict inequality: at a contact point comparison of the tangent surfaces gives H_Σ ≤ H_{∂X} < |tr K| = H_Σ.
* *Outer-minimizing.* True for all competitors of finite perimeter, but the class of competitors is not stated in [E1] and needs three lines (F5). Cutting F at {|x| = ϱ} is right, because the outer spheres have H > 0.
* *Disconnected surfaces* are allowed in [E1, Definition 1.1 and Theorem 1.1].
* (a) Σ separates, because the closure of Ω'∪{|x| ≥ ϱ} does not meet ∂X. (c) H_1(X;Z_2) = 0 makes each component two-sided and separating, and U' lies on one side only of each component of ∂U'; the parity count is right.

### Item 3. (4.13) and (4.14): **correct**

> l.581: "½δ ≤ γ_d ≤ 2δ, |γ_d−δ| ≤ o(1)+Cd, |∂_xγ_d| ≤ C, |A_d| ≤ C, H_d ≤ o(1)+Cd."
> l.588: "(1+|dv|²)^{1/2}H[v] ≤ −Δ_δv + o(1) + C(v+|Dv|) + (o(1)+Cv+C|Dv|²)|D²v|."

* The Gauss, Codazzi and Riccati formulas of l.583-584 hold with exactly the printed signs and factors (script c1, exact arithmetic).
* The bound on ∇Rm (j = 1) is used twice: for the right side of the Codazzi equation in C^{0,1}, and in the x-derivative of the Riccati equation. The elliptic estimate for Å_0 is an interior estimate on discs of fixed size with coefficients controlled by γ_n → δ in C², so its constant depends on Λ only.
* The exact formula behind (4.14) is, with W² = 1+|dv|²_{γ_d} and d = v(x),

      W·H[v] = −Δ_{γ_d}v + H_d + W^{-2}[A_d(∇v,∇v) + Hess_{γ_d}v(∇v,∇v)].

  H_d occurs once, with a plus sign. So an upper bound for H_d is enough, as claimed. |A_d| ≤ C is needed from both sides for the quadratic term.

### Item 4. Claim 1: **correct** (small additions F7, F8)

> l.597: "... these graphs have negative mean curvature at all points of V := {ϱ/2 < t < 4R, 0 ≤ d < v(x)}. In other words, the upward unit normal field 𝐧 of the graphs satisfies div 𝐧 < 0 on V."
> l.599: "... 0 > ∫_{V∖E_n}div 𝐧 ≥ |{d = v}∖E_n| − |∂E_n∩V|, so |∂(E_n∪V)| < |∂E_n|, which contradicts the outer-minimizing property."

* *Heights far below v.* For the translated graph through (x,d), d ≤ v(x), the derivatives of v are the same and every term that contains the height is smaller. So the sign of div 𝐧 is right on all of V, not only near {d = v}. Checked numerically in curved collars down to d = 0 (c2).
* *Finite perimeter.* Where ∂E_n and {d = v} coincide on a set of positive area, equal normals give no contribution and opposite normals give one with the good sign. The two inequalities of l.599 hold in this case too.
* *Order of the constants.* (Λ,R,ϱ,ϵ_0) → α(ϱ,Λ) → c_1(ϱ,R,Λ) → ϵ → c_2 → n_1. There is no circle, and n_1 and c_2 do not depend on x_0.
* *Centres.* The coordinates are centred at q_n and t is centred at x_0. As |q_n−x_0| ≤ R, the point q_n lies in {t ≤ R}, and V lies over D_{5R} ⊂ D_{8R}. If |q_n−x_0| < ϱ, the segment over q_n is in the cylinder that is assumed to lie in E_n. If not, v(q_n) is bounded below by the printed constant.

### Item 5. Claim 2 and the conclusion: **correct**

> l.605: "m(t)^{2/3} ≤ C(|∂E_n∩B_t|+|∂B_t∩U_n|) ≤ 2C²m'(t). Integrate (m^{1/3})' ≥ c."
> l.612: "|∂G'_n| ≤ |∂G_n|+|∂E_n|−|∂(G_n∪E_n)| ≤ |∂G_n| ≤ C_ε+1."
> l.615: "C_ε+1 ≥ ½Σ_i|M_i| ≥ ½c_4c_5R², where c_4, c_5 depend only on Λ. This is false if R was chosen large enough."

* *Constants.* ϱ_1 and c_3 depend on d_0 and (4.13) only. One can take c_4 = 1/(64ϱ_1²) and c_5 = c_3/(4ϱ_1). All depend on Λ only. So R may be chosen after them (R² > 2(C_ε+1)/(c_4c_5)), and n last.
* *Projection.* γ_d ≥ ½δ gives the factor 2. *Fubini* is applied in a product of a disc and an interval of length 2ϱ.
* *Submodularity* uses only that G_n∪E_n is a bounded set that contains E_n. No relation between Γ_n and T_n is needed.
* *Transversality.* Γ_n is connected and separates, so it is two-sided. Almost every parallel surface is transversal to T_n by Sard's theorem, which holds for functions of class C² on a surface.

### Item 6. Rule (b): **correct with the convention of l.382**, which must also be in Section 0 (F3)

> l.382: "'Closed surface' means a compact embedded C² surface without boundary in int X; it is not assumed connected"
> l.591: "If T_n did not meet {d < 1/n}, then K'_n = K along T_n and T_n would be a closed generalized apparent horizon of X_n strictly enclosing ∂X_n, against rule (b)."

* The inference in l.591 is right: T_n = ∂E_n is C^{2,α}, lies in int X_n, separates, and H = |tr K| implies H² = (tr K)².
* `task.md` says "no strictly enclosing closed surface S" and does not say "connected". The convention of l.382 is also that of [E1, Definition 1.1] and of [B]. Section 0 (l.12-15) fixes the regularity C² but is silent about connectedness.
* Γ_n and T_n may intersect, E_n need not contain the inside of Γ_n, and p_n may lie on any component of T_n. All these cases are covered, because the proof works with G_n∩E_n and uses only that p_n is a boundary point of E_n.

### Item 7. Remarks 4.6: remark 1 (and l.409) **wrong as a description of the scope, correct after the fix in F2**; remark 2 **correct**; remark 3 **correct after additions** (F6)

> l.620: "... within distance r³ of S_r the metric g_X has curvature ≫ r^{-6} (or no normal collar of width ~ r³), and either H_1(X;Z_2) ≠ 0 or |tr K_X| is not small compared with r^{-3}. **This remaining case is open here.**"
> l.626: "The following example contradicts that consequence, so this route is closed."

*Short proof for remark 3.* Put tan α = sinh u. Then du/ds = 1/ρ, and in the frame (e_ρ,e_z,e_t) the equations of l.627 say

    X_u = (ρ_u, −ρcosh u + ρ_u sinh u, ρsinh u − ρ_u cosh u),   ⟨X_u,X_u⟩ = ρ².

So (u,φ) are conformal coordinates, and the mean curvature vector is

    h = ρ^{-2}(X_uu + X_φφ) = ρ^{-2}(ρ_uu − ρ)·(1, sinh u, −cosh u) = [ρ'' − (1−ρ'²)/ρ]·(1, sinh u, −cosh u).

This is null **for every function ρ**. Further (t−z)' = e^u(1−ρ') and (t+z)' = −e^{-u}(1+ρ'). If |ρ'| ≤ 1, then |Δt| ≤ |Δz| for any two points of the profile, so the surface is embedded and acausal.
On a cap in the plane t = z+c one has h = (z_ρρ+z_ρ/ρ)(e_z+e_t), also null. To close the surface take an odd smooth nonincreasing function w on [−u_0,u_0] with w = 1 at −u_0 to infinite order, put ρ := exp∫_0^u w (then ρ' = w), and use
caps with z_ρ = ∓e^{u_0}(r_1/ρ)χ(ρ/r_1), where r_1 is the radius of the rim and χ(x) is a smooth nondecreasing function of x² with χ(0) = 0 and χ = 1 to infinite order at x = 1. The sign conditions in F6 hold, so H = |tr_SK| for the outward normal in every spacelike slice that contains S.

### Item 8. Attempts to build a counterexample to Theorem 4.1(ii): **all fail**

| Attempt | Why it fails |
|---|---|
| T_n leaves S_n as fast as the class permits (up to a numerical factor in Λ): S flat, Ric(∂_d,∂_d) = −Λ, T_n minimal | The height grows only like exp(√Λ·distance). The area inside the collar is about (4π/Λ)log²(1/r), which tends to ∞ for fixed Λ, while at most C_ε is allowed. For Λ = 1: 111, 371, 772, 1310, 1984, 2795 at r = 10^{-1},…,10^{-6} (c4). |
| Use a large K to lift T_n | For d ≥ 1/n we have H_{T_n} = \|tr K\| ≥ 0 for the normal away from S_n. By the exact form of (4.14) this makes the height more superharmonic, so it bends T_n towards S_n. |
| U_n comes close to S_n only through a thin tube | Filling the tube decreases the area. This is Claim 2. |
| Γ_n runs between S_n and T_n | Then Γ_n itself covers the discs. ∂(G_n∩E_n) covers a fixed fraction of D_R in every case. |
| X non-orientable | Handled by the double cover (F1). |
| Two necks, neither of which separates alone (H_1 ≠ 0) | The union of the two horizons violates rule (b) in the convention of l.382. This attempt is dangerous only if "closed" is read as "connected" (F3). |
| Λ = Λ(r) growing at least like (4π/C_ε)log²(1/r) | Locally the first attempt then succeeds: at r = 10^{-4} the area is 1310, 16.3, 0.198, 0.0024 for Λ = 1, 10², 10⁴, 10⁶. The theorem does not claim this case. This collar has R_g ≤ −2Λ, so by the DEC (tr K)² ≥ 2Λ (units r³): such exteriors are outside 𝒜_r(c_ε) as well. This agrees with the statement that the remaining case is open. |

## 2. Findings, ordered by severity

**F1. Orientability is a missing hypothesis (fixable).** l.394 puts no condition on the topology and Theorem 3.1 admits non-orientable X (l.157), but [E1] assumes an oriented manifold. So for non-orientable X Lemma 4.3 does not follow from the citation.
Only Theorem 4.1(ii) and Corollary 4.2(1) are affected; H_1(X;Z_2) = 0 implies orientable. [B] states its results for rule (b) for orientable exteriors only (`proof.md` l.15, l.59). *Fix:* add to the proof of Lemma 4.3:
"If X is not orientable, let π: X̂ → X be the orientation double cover (with X made complete as in F4). Apply [E1, Theorem 5.1] to π^{-1}(Ω). It does not assume that ∂_1Ω or ∂_2Ω is connected, and it gives an *outermost*, hence unique, region Ω̂'. So Ω̂' is invariant under the deck
transformation, and Ω' := π(Ω̂') is open with ∂Ω' = ∂_1Ω ⊔ T, where T is closed, embedded, two-sided and H_T = |tr_TK|. For bounded F ⊃ E we get 2|∂E| = |∂π^{-1}(E)| ≤ |∂π^{-1}(F)| = 2|∂F|." The cheap alternative is to put "orientable" into the definition of ℬ_r(Λ).

**F2. The uncovered set is misdescribed (l.409; in part l.620).** l.409 says: "What is not covered: exteriors with |tr K| ≫ r^{-3} somewhere whose metric also has curvature ≫ r^{-6} within distance r³ of S_r". It omits exteriors with H_1(X;Z_2) ≠ 0 and small tr K, exteriors without a normal collar,
exteriors with |∇Rm| ≫ r^{-9}, and exteriors with |tr K| comparable with r^{-3}. l.620 omits only the condition on ∇Rm. *Fix:* use one text in both places:
"Not covered are exteriors X_r obeying rule (b) for which, along a sequence r → 0, both of the following hold. (α) X_r leaves every class ℬ_r(Λ), Λ fixed: there is no normal collar of width r³/Λ, or |Rm| > Λr^{-6} or |∇Rm| > Λr^{-9} somewhere in it.
(β) H_1(X_r;Z_2) ≠ 0, or r³ sup|tr K| does not tend to 0."

**F3. "Closed surface" must be defined in Section 0 as not necessarily connected.** If a reader takes "connected", T_n may be a union of two surfaces of which neither separates, no rule is violated, and the proof stops at l.591. I did not decide whether the theorem stays true in that reading.
The regularity C² in Section 0 matters too and is right: T_n is only C^{2,α}, since |tr K| is only Lipschitz where tr K changes sign. [B], Remark 1.4, makes both points.
*Fix:* move the sentence of l.382 to Section 0, and add after Theorem 4.1: "If rule (b) is read for connected surfaces only, add H_1(X;Z_2) = 0 to ℬ_r(Λ); by Lemma 4.3(c) the proof is then the same." The upper bound holds in both readings, because Theorem 2.1 excludes all closed immersed surfaces.

**F4. Completeness (l.424).** "X extended a little beyond ∂X" is not complete, but [E1] needs a complete manifold. *Fix:* attach a half-cylinder ∂X×(−∞,0] whose metric is a product far out, and extend K smoothly. Only Ω̄ matters for the conclusion.

**F5. Class of competitors (l.425).** [E1] says only "minimizes area with respect to variations in Ω̄'". The proof needs all sets of finite perimeter (E_n∪V, E_n∪B_t, E_n∪G_n). This is true. *Fix:* add: "For the regularized problem the field Y = Du/(1+|Du|²)^{1/2} of [E1, Section 3] satisfies |Y| < 1 and div Y = |tr K|_ε(u) ≥ 0,
and tends to the unit normal at Σ_ε; so |∂E_ε| ≤ |∂F| for every F of finite perimeter with E_ε ⊂ F ⊂ {|x| ≤ ϱ}. If F ⊃ E, submodularity gives |∂(E_ε∩F)| ≤ |∂F|, and ε → 0 gives |∂E| ≤ |∂F| by lower semicontinuity."

**F6. Remark 3 is incomplete, and one phrase is too strong.**
 (i) A null mean curvature vector gives only H² = (tr_SK)². For H = |tr_SK| with the outward normal one needs ρ'' ≤ (1−ρ'²)/ρ in the middle part, (ρz_ρ)_ρ ≤ 0 on the top cap and ≥ 0 on the bottom cap. State this, and that ρ is free apart from |ρ'| ≤ 1 and ρ' = ±1 at the rims. The proof in item 7 can replace the numerical construction.
 (ii) To contradict the theorem of arXiv:0910.5042 the surface has to lie in a *complete asymptotically flat* slice. The remark does not say this. It is true (script c5).
 (iii) "so this route is closed": the example has E = |P| = 0, so it contradicts the strict inequality E > |P|, and shows that no positive lower bound for the mass follows from such a boundary. It says nothing against E ≥ |P|. Say this instead.
 (iv) "the regularity of the solution at the jump ... seems to be the gap": in the example already existence fails. By the integral identity (6) of that paper a solution with ψ−ψ_∞ ∈ W^{1,2}_{-1} would be parallel, hence zero where the two boundary conditions meet, hence zero everywhere, against ψ_∞ ≠ 0 (hand argument).
 (v) The remark says that a published theorem is false. Cite the journal version (M. Khuri, Class. Quantum Grav. 26 (2009) 078001, as listed in the bibliography of arXiv:0911.0883) and look for an erratum first. I did not look for one.

**F7. l.594:** "ϵ_0 > 0" should be "0 < ϵ_0 ≤ d_0", because the cylinder has to lie in the collar. The application has ϵ_0 = ϱ_1 ≤ d_0/2.

**F8. l.598:** V∖E_n also has to stay away from {t = 4R}. It does, because v → 0 there and E_n contains a neighbourhood of S_n. Add this wall to the sentence.

**F9. l.586-588:** print the exact formula given in item 3. The reader can then see that H_d enters with a plus sign only and that translated graphs are covered.

**F10. l.405:** "fixed smooth tensors with coefficients that are powers of r" is true for g^♯, K^♯ but not for g̃, K̃. The corrections in Step 3 of Section 2 are only O(r³) in every C^k norm. Write "up to corrections O(r³) in C^k". The conclusion does not change.

**F11. Notation.** R is the scalar curvature in l.583 and the radius of D_R elsewhere; A_0 is a second fundamental form here and an area in 4.3; K_{γ_n} and K; the index n and the normal 𝐧; B_ϱ and B_{ϱ_1} in l.602.

**F12. The threshold r(ε,Λ) is not effective.** This should be said, as Section 3 does for r_ε. For ϱ = R = Λ = 1 and the α used in c2 the constant c_1 is about 10^{-163}. This is harmless, because n is chosen last.

*Optional.* (1) By a diagonal argument the limit also holds for ℬ_r(Λ(r)) with some function Λ(r) → ∞: put r_k := r(1/(k+4),k), decreasing to 0 without loss of generality, and Λ(r) := k for r_{k+1} ≤ r < r_k. The last line of item 8 suggests that the method cannot reach Λ(r) of the order log²(1/r)/C_ε.
(2) The condition j = 1 is needed only for ∂_xγ_d in Fermi coordinates. Harmonic coordinates might remove it; I did not check this.

## 3. What I verified independently

The scripts are in `reviews/lower_b_checks_ii/`. All were rerun for this report and pass. I changed no existing file. Run `python3 -I -B <script>`; c6 needs `python3 -B`, because it imports, read-only, the exteriors built by the reviewer of Section 2.

| Script (time) | What it checks | Numbers |
|---|---|---|
| `c1_fermi_identities.py` (7 s) | Gauss, Codazzi for Å, Riccati, ∂_dH, and the exact form of (4.14), also for translated graphs; random polynomial metrics dd²+γ_d in rational arithmetic | 24 identities for each of the seeds 1, 2, 3, 7; residual exactly 0 |
| `c2_barrier.py` (20 s) | Claim 1. The choice α = max(16/ϱ², 2√C/ϱ, 4C/ϱ) works; sign of div 𝐧 at random points of all of V in curved collars | 12 pairs (C,ϱ) pass. max over V of W·div 𝐧/(ϵα²t²e^{−αt²}) = −3.33, −3.02, −3.82, −3.97 for (Λ,ϱ,R) = (1,1,1), (1,½,2), (9,0.4,1), (100,0.2,1). Control with α too small: +40.8 |
| `c3_gah_independent.py` (62 s) | Remark 3 in my parametrization, with an explicit closed C⁴ example | \|⟨h,h⟩\|/\|h\|² ≤ 6.1·10^{-26}; \|H−\|tr_SK\|\|/(1+\|H\|) ≤ 8.9·10^{-26} in random slices; H > 0; tr_SK changes sign; max \|Δt\|/\|Δx\| = 0.942 |
| `c4_escape_attempt.py` (1 s) | Item 8, fastest escape from the contact point | Areas in item 8. Ratio to (4π/Λ)log²(1/r) falls from 1.67 to 1.165. Two formulations of the ODE agree to 10 digits |
| `c5_global_slice.py` (36 s) | A complete slice t = F(x), constant for \|x\| ≥ 9, that contains the surface of c3 | sup\|∇F\| = 0.99507 on 3 grids of 6.25 million points; F = t on S to 4.1·10^{-25}; H = \|tr_SK\| from (g,K) alone to 4.0·10^{-11} |
| `c6_exteriors_in_class.py` (24 s) | Exteriors of Theorem 2.1 in the two classes; two random data sets, ε = 0.2, r = 10^{-1},…,10^{-4}, 40 points with 1.0025 ≤ s ≤ 2 (for s ≥ 3/2 the decay is explicit in Section 2) | Original units: \|Rm\| → 58.9 and 402.7, \|∇Rm\| = O(1/r), \|tr K\| ≤ 29.1 and 67.6. Λ needed at r = 0.1: 5.9·10^{-5} and 4.7·10^{-4}; at r = 10^{-4}: 5.9·10^{-23} and 4.0·10^{-22} |
| `c7_hand_proof.py` (1 s) | Every formula of the short proof in item 7, for arbitrary ρ | 12 symbolic identities hold |
| `authors_scripts_copy/` (9 s) | Copies of the author's three gah scripts, identical to those in `solution/checks/` | `gah_symbolic.py` passes; `gah_minkowski.py`: max \|dt\|/dist = 0.9204, \|h\|² ≤ 5.94·10^{-5}; `gah_slice_check.py`: 69 points, worst relative error 1.654·10^{-6}. The numbers in remark 3 are right |

By hand: every inference of Lemma 4.3 and of Section 4.5, including overlapping boundaries in Claim 1, the order of all constants, the calibration in F5 and the double cover in F1. I also compared the citations of [E1], [E2], [B] and arXiv:0910.5042 with the sources.
They are accurate, apart from the hypotheses named in F1 and F4. In particular [B] does name the contact case as unresolved.

## 4. What I did not verify

* Theorem 3.1 with its constant C_ε (given), Theorem 2.1 beyond the numbers above, Sections 4.3-4.4 and Theorem 4.1(i).
* The compactness and regularity theory inside [E1]. I read the paper and rederived only the sign conventions and the area-minimizing property.
* Whether an erratum to arXiv:0910.5042 exists. I made no network requests.
* My explicit example in c3 and c5 is of class C⁴. The construction in item 7 gives smooth ones, but I did not compute one.

## 5. Overall verdict

**Theorem 4.1(ii): proved, given Theorem 3.1 and Eichmair's theorem**, after F1; for orientable exteriors the printed proof suffices, up to the routine details in F4, F5, F7, F8. After the construction of T_n it uses only that E_n is outer-minimizing, and this is why no bound on K is needed.
**Corollary 4.2: (1) proved** (with F1), **(3) proved**, (2) correct if Theorem 4.1(i) is. The result is asymptotic: for each fixed Λ, with a threshold that depends on Λ and is not effective.
F1, F2 and F3 should be done before the text is used. F4-F12 complete or improve the exposition. The lower bound for rule (b) without restriction remains open, as the text says.
