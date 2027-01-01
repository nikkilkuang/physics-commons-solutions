> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 2 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report: contact theorem without topological hypothesis, part 1

* Started 2026-12-30 22:01 UTC, finished 2026-12-30 22:34 UTC (both from `date -u`).
* Object: `solution/parts/04_lower_b.md` (391 lines, sha256 `f0b2e1dc…cd3f87`; unchanged during the review; Section 4 of `solution.md` is the same text). "l.232" = line 232 of this file.
* My part: Prop. 4.4, Step 3 (3d)-(3g), Step 4 (4a)-(4c), and the use of the result in 4.1, 4.4 and Remarks 1, 2 of 4.6.
* Taken as proved, as instructed: Theorem 3.1, Lemma 4.3, Lemma 4.5, Steps 0-2, (3a)-(3c).
* I formed my opinion before I opened any other report. The report of the referee of (4d)-(4g) (`review_nosphere_part2.md`) was being written at the same time; I have not read it.

## 1. Verdict

**Correct.** I found no error and no gap in my part. The new Step 4 proves (4.9) for every topology of X, and Prop. 4.4, Theorem 4.1(i) and Corollary 4.2(2) hold as stated, given the inputs listed above and the quoted regularity theory.

* (A) none.
* (B) none.
* (C) nine points of presentation, Section 2. C1-C5 are places where a reader has to supply a short argument; I give the sentence each time.

The proof has room: the contradiction in (4g) survives as long as the rate constant 1.46 in (∗) is replaced by anything above 0.69, so a factor-2 slip in the second variation would not destroy it.

## 2. Findings

### (A) none
### (B) none
### (C) presentation

**C1. l.247, parity.** "An odd integer has modulus ≥ 1, so P_{1,1}(f) ≥ |Γ_0+∂F|." True, but this is the key inequality and it uses three facts that are not said. Add:
> Df is a pure jump measure with integer jumps. The density of 𝐦_f is jν off Γ_0 and (1+j)N_0 on Γ_0 (j the jump of f), so it is odd exactly on Γ_0+∂F, up to null sets; and the trace of f is odd exactly where the trace of F is 1.

**C2. l.232 and l.234, corners.** "The boundary of D^♭ := D△D^# consists of the circles ∂V" holds after D^♭ is replaced by the interior of its closure (along W_J∩S_σ both D and D^# may change, on opposite sides). "This gives a closed piecewise smooth surface Γ_0 ⊂ int X_σ" needs one line at the edges:
> Near ∂V the two sheets of Γ^♭ bound a wedge of X_σ with angle γ_S or π−γ_S, and N points into this wedge on both sheets. So Γ_0 stays in int X_σ, and the trace of F_0 on S_σ is 1_{D^♭}.

**C3. l.258, "In the same way, near S_σ …".** One more fact is needed than in the interior, because the price depends on the sign of the trace:
> For u, v ≥ 0 we have (u−v)^+ ≤ u and (u−v)^- ≤ v; use this with u = Σ_{j≥1,j≠k}1_{{f≥j}}+1_{E'}, v = f^-.

**C4. l.259-260, sheets that meet on S_σ.** Say why Hopf's lemma applies and why different types cannot meet:
> Same type: the traces are nested and the angles are equal, so the tangent planes agree at a common point, and both surfaces are graphs over the same half disc in suitable coordinates. Different types: the two disjoint sets would have disjoint tangent wedges with angles γ, γ_- > π/2 in a half-space, whose angle is π.

**C5. l.276, "(4.6), (4.7), applied to every sheet".** (4.6), (4.7) were stated for a minimizer Ω with one angle on S_σ. Here a sheet can have curves with two different angles and need not bound a set. Add: "Both formulas are sums of a term on W and of one term for each boundary curve, so they hold for a single sheet, with the angle that belongs to each curve."

**C6. l.111.** "X^+∖E' is connected and adjacent to every component of T'" is not used any more in Steps 1-4; it belongs to the old pocket argument. Delete it. What *is* used in (4b) and should be stressed instead is S_σ∩T' = ∅ (from ∂Y = S_σ⊔T'); without it the identity in l.250 is false.

**C7. l.257.** The letter E' denotes a competitor here and the compact region of Step 1 elsewhere. In l.243, "for all f" should be "for all admissible f".

**C8. l.16.** "Neither class restricts the topology of X, or anything at distances larger than a constant times r³." Rule (b), which is part of both definitions, is a global condition. Add "apart from rule (b)".

**C9. Other files.** `README.md` (l.12, 13, 20), `novelty.md` (l.31) and `status.json` still describe the old class ("embedded 2-spheres separate", "H_1(X;Z_2) = 0"). Update them once both reviews are in.

## 3. The seven questions

### Q1. (4a): spheres, push-off, F_0. Correct.

* S_σ ≅ S², so finitely many disjoint circles 2-colour the complement. D^# has area ≤ ℓ_J²/(3π) < s/(12π) < s/37. If W_J∩S_σ = ∅, then D^# = ∅.
* D^♭ has exactly the circles ∂V, V a cap, as boundary. |D^♭| ≤ (38/37)s < |S_σ|, so no component of D^♭ is all of S_σ. If D^♭ = ∅, then s ≤ s/37, which is absurd.
* A component of D^♭ is a sphere with k ≥ 1 holes. A cap has exactly one boundary circle, and D^♭ lies on one side of it. So each cap closes one hole of one component, and no cap connects two components. Hence: component of D^♭ plus its k caps = embedded sphere, with exactly one component of D^♭. Different spheres are disjoint because the caps are disjoint and meet S_σ only in ∂V.
* A sphere is simply connected, so its normal bundle is trivial, also if X is non-orientable. N is fixed by its value on the one (connected) piece of D^♭.
* Edge: in polar coordinates around ∂V let D^♭ = {θ=0}, V = {θ=α}, S_σ∖D^♭ = {θ=π}. Here α = γ_S if D^♭ = D near ∂V and α = π−γ_S otherwise, so α ∈ (0,π). N points into {0<θ<α} on both sheets. So Γ_0 lies in this wedge, inside int X_σ, and F_0 has trace 1_{D^♭}.
* F_0 is a union of thin one-sided collars, one for each sphere. Nesting, caps that enclose components of T', or caps on both sides of D play no role. Nor does a long thin D^♭: the length of ∂D^♭ is never used.

### Q2. (4b), upper bound. Correct, signs included.

D1_G is the inner normal of G times ℋ²⌊∂G. F_0 has inner normal −N_0 on Γ_0 and +N on 𝒞. So Df_0 = −N_0ℋ²⌊Γ_0+Nℋ²⌊𝒞 in int X_σ and 𝐦_{f_0} = Nℋ²⌊𝒞; the trace is 1_{D^♭} ≥ 0. Hence P_{λ,μ}(f_0) = |𝒞|+λ|D^♭| ≤ 2η_1s+δ_σ+λ(38/37)s for every μ.

### Q3. (4b), lower bound. Correct.

* *Parity.* See C1. At a.e. point of Γ_0 the normal of the jump set is ±N_0, so the density is (1+j)N_0. This gives |𝐦_f|(int X_σ) ≥ ℋ²((Γ_0+∂F)∩int X_σ) and s^+(f)+s^-(f) = ∫|f| ≥ |{tr F = 1}|.
* *Identity, by location.* On S_σ: Γ^♭+Γ^# has part D^♭+D^# = D, as has T'+∂Ω. In int Y: 𝒞+(𝒲∖𝒞) = 𝒲. On T': T'∖∂Ω = T'+(T'∩∂Ω). So Γ^♭+Γ^# = T'+∂Ω. With ∂F_0 = Γ^♭+Γ_0 and ∂Y = S_σ+T' (disjoint) l.250 follows, because ∂ is additive mod 2 up to ℋ²-null sets for sets of finite perimeter.
  Direct check on S_σ: 1+(1+1_D+1_{D^♭}+tr F) = 1_{D^#}+tr F, as it should be.
* *Admissible.* U := Y+Ω+F_0+F is a bounded subset of X_σ of finite perimeter. In int X^+ the boundary of N_σ∪U is ∂U∩int X_σ together with S_σ∖{tr U = 1}, that is S_σ+∂U. Since N_σ∪U ⊃ N_σ is bounded, its area is ≥ A_σ. F and F_0 may reach beyond T'; that does not matter.
* *Constants.* |Γ^#| ≤ |T'|−t+|𝒲|+|D^#| and (4.8) give P_{1,1}(f) ≥ t−|𝒲|−|D^#|−δ_σ ≥ (1−4η−1/37)s−2δ_σ.
  Values: 0.721419+δ_σ/s ≤ 0.7215; 1.029527+δ_σ/s ≤ 1.0296; 0.967973−2δ_σ/s ≥ 0.967. All hold if δ_σ/s ≤ 7·10^{-5}; this is allowed, since s ≥ s_0 and δ_σ → 0.
* Meaning: D∪𝒲∪(T'∖∂Ω) encloses S_σ with area ≤ A_σ+small. If Γ^♭ were homologous (co-oriented, relative to paid area in S_σ) to something of area < 0.967s, exchanging it would beat A_σ. Whether Γ^♭ separates is irrelevant.

### Q4. (4c): minimizers. Correct.

* *Existence.* Beyond Γ_0, |Df| = Σ_{k≥1}|∂{f≥k}|+Σ_{k≤0}|∂{f<k}| (coarea), and each of these bounded sets can be cut along {|x| = ϱ_∞} without increasing its boundary. The extension f̄ by 0 has |Df̄| ≤ |𝐦_f|+|Γ_0|+∫_{S_σ}|f|, bounded because λ, μ > 0. f̄ = 0 on N_σ, so Poincaré's inequality bounds ‖f̄‖_{L¹}. The L¹-limit is integer-valued with bounded support.
* *Lower semicontinuity.* In int X_σ: weak convergence of 𝐦_f. In a collar U without Γ_0, |Df| = |Df^+|+|Df^-|, and for 0 ≤ λ ≤ 1 and u ≥ 0: |Du|(U)+λ∫_{S_σ}u = (1−λ)|Du|(U)+λ|Dū|(U∪N_σ), ū = extension by 0. Both terms are lower semicontinuous. So Reshetnyak's theorem is not even needed.
* *Local minimality, interior.* f' := f+1_{E'}−1_{{f̂≥k}} is integer-valued and admissible. Σ_j|∂{f̂≥j}|(B) = |𝐦_f|(B) ≤ |𝐦_{f'}|(B) ≤ Σ_{j≠k}|∂{f̂≥j}|(B)+|∂E'|(B). So {f̂≥k} has least perimeter in B. The regularity of Γ_0 plays no role; Γ_0 is only a cut.
* *Local minimality at S_σ, k ≥ 1.* f' = u−v with u, v as in C3, so |Df'| ≤ sum of perimeters, s^+(f') ≤ ∫u, s^-(f') ≤ ∫v. Hence {f≥k} minimizes |∂E∩int X_σ|+λ|E∩S_σ| among all local competitors, also those that overlap {f<0}. The case k ≤ 0 is symmetric, with μ.
* *Sources (read on disk).* arXiv:1402.0549: Theorem 1.10 is about (Λ,r_0)-minimizers of (𝚽,σ) in (A,H), a local statement. It needs −Φ(x,−ν_H) < σ < Φ(x,ν_H). In a chart σ = λΦ(x,ν_H), so the condition is λ < 1. It gives M∩∂H = boundary of the contact set, C^{1,1/2} up to the boundary off an ℋ^{n−2}-null set, and Young's law.
  Lemma 2.8 (density up to the wall, for σ = 0) applies after Lemma 6.1 (reduction to σ = 0). arXiv:1407.4834, Theorem 1.5: boundary singular set ℋ^{n−3}-null, so empty for n = 3. All numbers and hypotheses are quoted correctly.
* *Tangential contact with S_σ* is impossible: Young's law holds at every point of M∩S_σ and gives ν_E·ν_H = λ ≠ ±1. (Only λ < 1 enters. The maximum principle alone would not exclude it, because S_σ has H > 0 towards X_σ.)
* *Same type.* {f̂≥k+1} ⊂ {f̂≥k}. Interior common point: strong maximum principle. Common point on S_σ: C4; the difference w ≥ 0 of the two graphs solves a linear elliptic equation with w = 0, Dw = 0 at the point, so w ≡ 0 by Hopf. Self-touching of one sheet is excluded by regularity.
* *Different types on S_σ:* impossible, C4. So the + curves and the − curves are disjoint compact sets.
* *Decomposition.* Coincidence is an open and closed condition along a component, so the multiplicity is constant. N = 𝐦_f/|𝐦_f| is globally defined, although f̂ is not. Finiteness: the perimeter lower bound of Lemma 2.8 is uniform in k. Along Σ_i the labels k shift by one when Γ_0 is crossed. That is how a Σ_i with both types arises, and it is consistent.
* *f̂ is never used globally.* (4e) uses f itself near S_σ and the co-oriented surface elsewhere. The correction term of f_τ is the signed number of crossings of the moving co-oriented surface ψ_t(Γ_0); it needs no orientation of X.
* The known danger of a mod-2 version (one-sided minimizers, or D on different sides of a sheet) does not occur here: every Σ_i carries N, and N points into the paid set at every + curve.

### Q5. (3d)-(3g). Correct; no circularity.

* (3d): a non-cap that meets S_σ either leaves X_σ(ϱ_0) (Lemma 4.5 applies: d_σ|_V is 1-Lipschitz, 0 on V∩S_σ ≠ ∅, max ≥ ϱ_0) or has χ ≤ 0, also for non-orientable V.
* (3f), at every η where G has a second-order expansion and for any minimizer Ω: the boundary term is ≤ 3x; the curvature and cut-off terms are ≤ κ_*²ηs+o(1) ≤ 0.6125x, because √s ≤ 2x by (4.9); the T'-term is ≤ Cσ|W_J|. So Q ≤ 4x.
  With τ = h/4: −F_{η+h}(Ω_τ) ≥ G+hs+h²(x'/4−x/8)−C|h|³, so G'' ≥ x/4 ≥ √s/8. So (4.9) is exactly what is needed.
* (3g): √G' is monotone, so its increase is at least the integral of its a.e. derivative; s(Ω) > 2A_0 for some η < η_1, against s ≤ 1.003A_0.
* Order of choices: X, E_0, q; then ϱ, c_0, s_0 = c_0/(2η_1) (limits σ → 0 with ϱ fixed); then σ small. The conditions on σ are: δ_σ ≤ 7·10^{-5}s_0; κ_σ² close to κ²; (h1), (h2) on S_σ; o(1) ≤ 0.05√s_0 in (3f). None depends on η or Ω. The number μ of (4f) may depend on σ, η, Ω; that is harmless, since Step 4 is a contradiction for one fixed triple.

### Q6. Silent topological hypotheses. None.

| property | where it could enter | result |
|---|---|---|
| spheres separate / H_1 = 0 | (4a)-(4g) | not used; replaced by the hull property A_σ in (4b) |
| X orientable | normals, Gauss-Bonnet, Lemma 4.5, f_τ | not used: walls bound sets, Γ^♭ consists of spheres, Σ_i is co-oriented by 𝐦_f; 2πχ and χ ≤ 1 (∂ ≠ ∅) hold for non-orientable surfaces |
| T connected | (4.5), (4b), 4.4 | not used; components of T' that Ω does not reach stay in Γ^# |
| X^+∖E' connected | nowhere (C6) | not used; X∖E_0 is just the U of Lemma 4.3(a) |
| S ≅ S² | 2-colouring, D^♭ planar, (4d) | used, and it is a hypothesis |
| rule (b) for disconnected surfaces | 4.4 | used, and stated (Section 0, l.23) |

*4.4 and 4.1.* Rescaling by r turns the condition of 𝒜_r(c_ε) into (h3) with κ = c_εr^{-2}, ϱ_0 = r²/c_ε; κ_*²A_0 ≤ 17c_ε²C_ε = 1/80. (h1), (h2) depend only on the prescribed data, so r'_ε is uniform in X. The classes grow with c, so c(r) ≤ c_ε gives the lower bound in Corollary 4.2(2). The exteriors of Theorem 2.1 have R ≥ −C in original units, and c(r)²r^{-6} → ∞.
"What is not covered" is exact: if m(X_r) < (1−ε)V√(a²−|b|²)r³ along a sequence, then by (ii) it leaves every ℬ_r(Λ), and by (i) X_r ∉ 𝒜_r(c_ε), which is (β) with c = c_ε. Remarks 1 and 2 of 4.6 claim nothing more.

### Q7. Attempts at a counterexample. None succeeded.

1. *A handle whose mouth is close to S and tiny.* Then T can have a component T_2 = neck of the handle, and a cap around T_2 gives a non-separating sphere. In (4b) the other components of T' stay in Γ^#, and Γ^♭ competes only with surfaces homologous to T_2, whose area is ≥ |T_2|−o(1). So this case is treated like T = T_2.
   A second, still smaller neck homologous to Γ^♭ would contradict the minimality of T, not (4.9).
2. *H_S = 0.* Contact is excluded by the strong maximum principle, for every topology. So a counterexample must exploit H_S > 0. Under (h1), (h4), H_S√A_0 < 9.5·10^{-5}.
3. *Two-centre metrics (R = 0), S a plane, T_2 around one centre* (`k3`, `k7`). Contact occurs only for H_S√A_0 ≥ 1.19, and (h2) fails in all these cases. For H_S = 0, (h2) holds only if the neck is at distance ≥ about 1.1√A from S; then I found no priced dome that touches S with λ > −0.99.
4. *Arbitrary curvature near the contact point* (`k6`, linearised, radial). For R ≥ 0 the gap u between S and T satisfies Δu ≤ K_Su+H_S. For concentrated curvature of both signs under (h2) I found u ≤ 0.09H_S·area, that is ≤ 10^{-5}√A_0. To close up within area A_0, T needs a gap of order √A_0. The argument is local, so handles cannot help. It is evidence, not proof.
5. *Special positions in (4a)*: nested caps; a thin D^♭ with two long boundary circles; caps around almost all of S_σ; D^♭ inside D^#. All are covered by Q1, and long curves of minimizers by the first case of (4d).

## 4. Scripts (`reviews/nosphere_checks_1/`, own code, exit code 0)

| script | content | result |
|---|---|---|
| `k1_constants.py` | all constants of Steps 3, 4 and 4.4, recomputed | all hold; ∫s^+ ≤ 0.173s against ≥ 0.2244s; critical rate constant 0.689 |
| `k2_priced_domes.py` (65 s) | priced minimal domes in curved R = 0 metrics | dg/dλ = s; −ds/dλ ≥ (ℓ/sinγ)²/Q(1) in all cases |
| `k3_contact_threshold.py` | contact threshold in the two-centre family | item 3 of Q7 |
| `k4_jacobi_identity.py` | exact test of (4.6), (4.7) for cosγ = −λ, H_S ≠ 0, non-constant φ: Q(φ) = −ds/dλ for the Jacobi field of the family | 15 cases, relative error ≤ 1.1·10^{-6} (4.4·10^{-5} in one nearly degenerate case) |
| `k5_mod2_discrete.py` | min P_{1,1} ≥ A_σ−\|Γ^#\| on 60 random weighted cell complexes, 40 with a handle (glued by a rotation or a reflection) | no violation, equality in 33 cases; g concave; minimizers integral |
| `k6_escape_linearised.py` | item 4 of Q7 | maximal u = 0.0896 H_S·area |
| `k7_neck_near_S.py` | item 3 of Q7, H_S = 0 | see there |

Two corrections during the work. The first version of `k5` reported violations; the cause was my set-up, in which E' shared faces with S_σ (see C6). One row of the first `k3` table was an integration artefact at the axis; it is fixed.

The author's `check_contact.py` also passes. I wrote only my report and the scripts above; four temporary output files in `/tmp` were deleted.

## 5. What I did not check

* Theorem 3.1, Lemma 4.3 and Steps 0-2 were not re-proved. I re-derived (4.5), (4.8), (3a)-(3c), and by hand (L3), (L4) and the boundary fluxes in Lemma 4.5, but not part (d) of that lemma or its cited regularity theorem.
* (4d)-(4g): I read them, recomputed all constants and re-derived (4.12) and (∗) without an objection. The detailed review belongs to the other referee.
* The regularity papers: I compared statements and hypotheses, not proofs.
* That the exteriors of Theorem 2.1 have bounded curvature is taken from l.31-32. Section 4.5, Theorem 4.1(ii) and Remarks 3, 4 of 4.6 were not reviewed.
* `k2`, `k3`, `k4`, `k7` are axisymmetric with R = 0; no numerical example contains a handle in a smooth metric (`k5` is combinatorial).
