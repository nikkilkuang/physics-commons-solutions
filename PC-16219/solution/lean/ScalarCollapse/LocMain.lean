import ScalarCollapse.LocDev
import ScalarCollapse.LocUnique

/-!
# Critical solutions of families of characteristic data

Theorem B of `solution.md` for characteristic data, for families of data: no property of the
initial value problem is assumed here. `exists_maximal_development` and `unique_development` say
that `C¹` data on the initial cone have a maximal development and that developments are unique
(Proposition A (1) of `solution.md`). The continuation criterion (Proposition A (2)) and the part of
Proposition A (3) that is used, continuous dependence of `r`, `m`, `∂_r α`, are proved in
`LocDomain.lean`; here they are transferred to an arbitrary maximal development
(`IsMaximalOf.maximal'`, `contDepAt_of_data`), and `critical_naked_singularity_of_data` follows from
`critical_naked_singularity`.

What the words mean:
* *Maximal* (`Development.IsMaximalOf`) means maximal among the solutions without trapped or
  marginally trapped spheres (`Development`). It is the region `∂_v r > 0` of the maximal development
  with trapped spheres allowed (`DevOm.IsMaximalOf`), and all of it if it is complete or a naked
  singularity; this is proved in `TrappedMax.lean`, and `critical_data_naked_singularity` in `TrappedMain.lean` is the theorem for
  developments in which trapped spheres are allowed.
* *Complete* means `IngoingComplete`: the ingoing radial null geodesics that do not end on the centre
  are complete; this is the same as `D = Q`. For these data it is equivalent to future causal geodesic
  completeness; both directions are arguments on paper (`solution.md`, "Completeness implies (i)",
  Theorem A (a), Lemma 8).
* *Naked singularity* means `Development.NakedSingularity`. This is type (N) of `solution.md` without
  its last statement (the lower bound for `r |∂_r α|`). Finite proper time of the centre, completeness
  of the outgoing cones, the last cone and inextendibility follow from it (`Naked.lean`,
  `NakedBondi.lean`, `NakedMax.lean`).
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

/-- `S` is a maximal development of the data `∂_v (r φ) = ψ` on the initial cone, on which
`∂_v r = 1/2`: it contains every other `Development` of these data. So it is maximal among the
solutions without trapped or marginally trapped spheres. It is the region `∂_v r > 0` of the maximal
development with trapped spheres allowed (`DevOm.IsMaximalOf`), and all of it if `S` is complete or a
naked singularity (`TrappedMax.lean`). -/
structure Development.IsMaximalOf (S : Development) (ψ : ℝ → ℝ) : Prop where
  normalised : S.Normalised
  data : ∀ v, 1 ≤ v → S.P 1 v = ψ v
  maximal : ∀ S' : Development, S'.Normalised → (∀ v, 1 ≤ v → S'.P 1 v = ψ v) → S'.D ⊆ S.D

namespace LocMain

open Loc

/-- The functionals at `(u, y)` depend only on the values on `[u, y]`. -/
lemma s_congr {l l' a a' : ℝ → ℝ} {u v : ℝ} (hl : ∀ y ∈ Icc u v, l y = l' y)
    (ha : ∀ y ∈ Icc u v, a y = a' y) :
    ∀ y ∈ Icc u v, sR l u y = sR l' u y ∧ sM l a u y = sM l' a' u y ∧
      sT l a u y = sT l' a' u y ∧ sH l a u y = sH l' a' u y := by
  have hsub : ∀ {y x : ℝ}, y ∈ Icc u v → x ∈ uIcc u y → x ∈ Icc u v := fun {y x} hy hx => by
    rw [uIcc_of_le hy.1] at hx
    exact ⟨hx.1, hx.2.trans hy.2⟩
  have hint : ∀ {F G : ℝ → ℝ}, (∀ x ∈ Icc u v, F x = G x) → ∀ y ∈ Icc u v,
      ∫ x in u..y, F x = ∫ x in u..y, G x := fun hFG y hy =>
    intervalIntegral.integral_congr (fun x hx => hFG x (hsub hy hx))
  have h1 : ∀ y ∈ Icc u v, sR l u y = sR l' u y := hint hl
  have h2 : ∀ y ∈ Icc u v, sT l a u y = sT l' a' u y := fun y hy =>
    congrArg₂ (· / ·) (hint (F := fun x => sR l u x * a x * l x)
      (G := fun x => sR l' u x * a' x * l' x)
      (fun x hx => by rw [h1 x hx, hl x hx, ha x hx]) y hy) (h1 y hy)
  have h3 : ∀ y ∈ Icc u v, sG l a u y = sG l' a' u y := fun y hy =>
    congrArg Real.exp (hint (F := fun x => sT l a u x ^ 2 * l x / sR l u x)
      (G := fun x => sT l' a' u x ^ 2 * l' x / sR l' u x)
      (fun x hx => by rw [h1 x hx, hl x hx, h2 x hx]) y hy)
  have h4 : ∀ y ∈ Icc u v, sH l a u y = sH l' a' u y := fun y hy =>
    congrArg₂ (fun p q : ℝ => p / q ^ 2) (hint (F := fun x => sG l a u x * sT l a u x ^ 2 * l x)
      (G := fun x => sG l' a' u x * sT l' a' u x ^ 2 * l' x)
      (fun x hx => by rw [h3 x hx, hl x hx, h2 x hx]) y hy) (h1 y hy)
  have h5 : ∀ y ∈ Icc u v, sB l a u y = sB l' a' u y := fun y hy =>
    congrArg (fun p : ℝ => 1 + p) (hint (F := fun x => sH l a u x * l x)
      (G := fun x => sH l' a' u x * l' x) (fun x hx => by rw [h4 x hx, hl x hx]) y hy)
  intro y hy
  refine ⟨h1 y hy, ?_, h2 y hy, h4 y hy⟩
  unfold sM
  rw [h1 y hy, h3 y hy, h5 y hy]

/-- `φ` at `(u, v)` depends only on the values on the past of `(u, v)`. -/
lemma ph_congr {l l' a a' : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v)
    (h : ∀ x y, (x, y) ∈ QQ u v → l x y = l' x y ∧ a x y = a' x y) :
    ph l a ψ u v = ph l' a' ψ u v := by
  have h1 : ∀ s ∈ Icc 1 u, tt l a s v = tt l' a' s v ∧ hh l a s v = hh l' a' s v := fun s hs => by
    obtain ⟨-, -, h2, h3⟩ := s_congr (l := l s) (l' := l' s) (a := a s) (a' := a' s)
      (fun y hy => (h s y ⟨hs.1, hs.2, hy.1, hy.2⟩).1)
      (fun y hy => (h s y ⟨hs.1, hs.2, hy.1, hy.2⟩).2) v ⟨hs.2.trans huv, le_rfl⟩
    exact ⟨h2, h3⟩
  have h4 : al l a ψ u v = al l' a' ψ u v := by
    unfold al
    refine congrArg (fun p : ℝ => 2 * ψ v + p) (intervalIntegral.integral_congr (fun s hs => ?_))
    rw [uIcc_of_le hu] at hs
    rw [(h1 s hs).1, (h1 s hs).2, (h s s ⟨hs.1, hs.2, le_rfl, hs.2.trans huv⟩).1]
  unfold ph
  rw [h4, (h1 u ⟨hu, le_rfl⟩).1]

variable {S : Development} {d : Data}

/-- A development of the data `d` is a part of the solution on `Dom`. -/
lemma sub_Dom (hn : S.Normalised) (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) : S.D ⊆ Dom d.dψ :=
  fun _ h => Dom_of_rsol (rsol_of_dev hn hP h)

lemma mem_QQ {u v : ℝ} (h : (u, v) ∈ S.D) : (u, v) ∈ QQ u v :=
  ⟨(S.D_sub h).1, le_rfl, (S.D_sub h).2, le_rfl⟩

lemma values (hn : S.Normalised) (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) {u v : ℝ}
    (h : (u, v) ∈ S.D) : S.lam u v = lD d.dψ u v ∧ S.a u v = aD d.dψ u v ∧
      S.r u v = rr (lD d.dψ) u v ∧ S.m u v = mm (lD d.dψ) (aD d.dψ) u v := by
  have h1 : ∀ y ∈ Icc u v, (u, y) ∈ S.D := fun y hy =>
    S.D_past u v u y h (S.D_sub h).1 le_rfl hy.1 hy.2
  have h2 : ∀ y ∈ Icc u v, lD d.dψ u y = S.lam u y ∧ aD d.dψ u y = S.a u y := fun y hy =>
    D_eq_of_rsol (rsol_of_dev hn hP (h1 y hy)) (mem_QQ (h1 y hy))
  have huv : v ∈ Icc u v := ⟨(S.D_sub h).2, le_rfl⟩
  obtain ⟨h3, h4, -⟩ := s_congr (l := S.lam u) (l' := lD d.dψ u) (a := S.a u) (a' := aD d.dψ u)
    (fun y hy => (h2 y hy).1.symm) (fun y hy => (h2 y hy).2.symm) v huv
  obtain ⟨h5, h6, -⟩ := dev_rm h
  exact ⟨(h2 v huv).1.symm, (h2 v huv).2.symm, h5.trans h3, h6.trans h4⟩

lemma phi_eq (hn : S.Normalised) (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) {u v : ℝ}
    (h : (u, v) ∈ S.D) (huv : u < v) : S.φ u v = ph (lD d.dψ) (aD d.dψ) d.ψ u v := by
  rw [dev_phi hn hP h huv]
  refine ph_congr (S.D_sub h).1 huv.le (fun x y hxy => ?_)
  have h1 := values hn hP (S.D_past u v x y h hxy.1 hxy.2.1 hxy.2.2.1 hxy.2.2.2)
  exact ⟨h1.1, h1.2.1⟩

/-- On the initial cone `r = (v-1)/2`. -/
lemma r_one (hn : S.Normalised) {v : ℝ} (hv : 1 ≤ v) : S.r 1 v = (v - 1) / 2 := by
  rw [(dev_rm (S.D_init v hv)).1]
  change ∫ y in (1 : ℝ)..v, S.lam 1 y = (v - 1) / 2
  rw [intervalIntegral.integral_congr (g := fun _ => (1 / 2 : ℝ)) (fun y hy => by
    rw [uIcc_of_le hv] at hy
    exact hn y hy.1), intervalIntegral.integral_const]
  simp only [smul_eq_mul]
  ring

/-- `∂_v² (r φ) = ψ'` on the initial cone. -/
lemma P_v_one (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) {v : ℝ} (hv : 1 ≤ v) :
    S.P_v 1 v = d.dψ v := by
  have h1 : ∀ y, 1 < y → S.P_v 1 y = d.dψ y := fun y hy => by
    refine (S.P_C1.deriv_v 1 y (S.D_init y hy.le) hy).unique ?_
    refine (d.deriv y hy).congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds hy] with z hz
    exact hP z hz.le
  have hc : ContinuousOn (fun y => S.P_v 1 y) (Ici 1) :=
    S.P_C1.cont_v.comp (f := fun y : ℝ => ((1, y) : ℝ × ℝ))
      (continuous_const.prodMk continuous_id).continuousOn (fun y hy => S.D_init y hy)
  have h2 : EqOn (fun y => S.P_v 1 y) d.dψ (closure (Ioi 1)) := by
    refine EqOn.of_subset_closure (s := Ioi (1 : ℝ)) (fun y hy => h1 y hy) ?_ ?_ subset_closure
      subset_rfl
    · rwa [closure_Ioi]
    · rw [closure_Ioi]; exact d.dcont
  exact h2 (by rw [closure_Ioi]; exact hv)

end LocMain

open Loc LocMain

/-- **Existence of the maximal development** of `C¹` data on the initial cone, in the sense of
`Development.IsMaximalOf`: maximal among the solutions without trapped or marginally trapped spheres. -/
theorem exists_maximal_development (d : Data) : ∃ S : Development, S.IsMaximalOf d.ψ :=
  ⟨dev d, dev_normalised d, fun _ hv => dev_data d hv, fun _ hn hP => sub_Dom hn hP⟩

/-- **Uniqueness**: two developments of the same data agree on the intersection of their domains.
(The structure `Development` does not say anything about the value of `φ` on the centre; `φ` has a
unique continuous extension to the centre, `DevCentre.lean`. The other fields agree too:
`DataUnique.lean`.) -/
theorem unique_development (d : Data) {S S' : Development} (hn : S.Normalised)
    (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) (hn' : S'.Normalised)
    (hP' : ∀ v, 1 ≤ v → S'.P 1 v = d.ψ v) {u v : ℝ} (h : (u, v) ∈ S.D) (h' : (u, v) ∈ S'.D) :
    S.r u v = S'.r u v ∧ S.m u v = S'.m u v ∧ (u < v → S.φ u v = S'.φ u v) := by
  obtain ⟨-, -, h1, h2⟩ := values hn hP h
  obtain ⟨-, -, h1', h2'⟩ := values hn' hP' h'
  exact ⟨h1.trans h1'.symm, h2.trans h2'.symm, fun huv =>
    (phi_eq hn hP h huv).trans (phi_eq hn' hP' h' huv).symm⟩

namespace Development.IsMaximalOf

variable {S : Development} {d : Data}

lemma domain_eq (H : S.IsMaximalOf d.ψ) : S.D = Dom d.dψ :=
  Subset.antisymm (sub_Dom H.normalised H.data)
    (H.maximal (dev d) (dev_normalised d) (fun _ hv => dev_data d hv))

/-- The continuation criterion (Proposition A (2)) -/
theorem maximal' (H : S.IsMaximalOf d.ψ) : S.Maximal := by
  intro u1 v1 h1 h2 h3 h4
  rw [H.domain_eq]
  refine Dom_max d.dcont h1 h2 (fun u v a b c e => by rw [← H.domain_eq]; exact h3 u v a b c e) ?_
  obtain ⟨C, hC⟩ := h4
  refine ⟨C, fun u v a b c e => ?_⟩
  rw [← (values H.normalised H.data (h3 u v a b c e)).2.1]
  exact hC u v a b c e

lemma asympFlatWith (H : S.IsMaximalOf d.ψ) {ω I : ℝ}
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I) : S.AsympFlatWith ω I := by
  intro v hv
  rw [r_one H.normalised hv, H.data v hv, P_v_one H.data hv]
  exact hA v hv

end Development.IsMaximalOf

/-- Continuous dependence on the parameter: the part of Proposition A (3) that is used, namely the
convergence of `r`, `m` and `∂_r α`. -/
theorem contDepAt_of_data {d : ℝ → Data} {S : ℝ → Development}
    (hS : ∀ t ∈ Icc (0 : ℝ) 1, (S t).IsMaximalOf (d t).ψ) {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (hc : ∀ V ε : ℝ, 0 < ε → ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
      ∀ v ∈ Icc 1 V, |(d t).dψ v - (d t0).dψ v| ≤ ε) : ContDepAt S t0 := by
  intro u0 v0 h0 ε hε
  have H0 := hS t0 ht0
  have h0' : (u0, v0) ∈ Dom (d t0).dψ := by rw [← H0.domain_eq]; exact h0
  filter_upwards [Dom_contDep (dψ := fun t => (d t).dψ) ht0 (fun t _ => (d t).dcont) hc h0' hε,
    self_mem_nhdsWithin] with t ht htI
  have H := hS t htI
  have h1 : (u0, v0) ∈ (S t).D := by rw [H.domain_eq]; exact ht.1
  refine ⟨h1, fun u v a b c e => ?_⟩
  obtain ⟨-, b1, b2, b3⟩ := values H.normalised H.data ((S t).D_past u0 v0 u v h1 a b c e)
  obtain ⟨-, c1, c2, c3⟩ := values H0.normalised H0.data ((S t0).D_past u0 v0 u v h0 a b c e)
  rw [b1, b2, b3, c1, c2, c3]
  exact ht.2 u v ⟨a, b, c, e⟩

/-- **Theorem B for characteristic data, without hypotheses about the initial value problem.**
Let `d t`, `t ∈ [0,1]`, be `C¹` data on the initial cone (`∂_v (r φ) = ψ_t` as a function of
`v = 2r + 1`), such that `ψ_t'` depends continuously on `t`, uniformly on compact sets, and such
that `ψ_t = O(r^{-ω})`, `ψ_t' = O(r^{-ω-1})` with one constant and with some `ω > 1/2`. (Together this
is the same as continuity in `C¹` on compact sets and the uniform fall-off, `DataFamily.lean`.) Let
`S t` be the maximal development. If `S 0` is complete and `S 1` is not, then the critical solution,
for the supremum of all complete parameters, is a naked singularity. For the meaning of "maximal",
"complete" and "naked singularity" see the header of `LocMain.lean`. -/
theorem critical_naked_singularity_of_data (d : ℝ → Data) (S : ℝ → Development)
    (hS : ∀ t ∈ Icc (0 : ℝ) 1, (S t).IsMaximalOf (d t).ψ)
    (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ∀ V ε : ℝ, 0 < ε → ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
      ∀ v ∈ Icc 1 V, |(d t).dψ v - (d t0).dψ v| ≤ ε)
    {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : (S 0).IngoingComplete) (h1 : ¬ (S 1).IngoingComplete) :
    ∃ us, (S (sSup {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete})).NakedSingularity us :=
  critical_naked_singularity S (fun t ht => (hS t ht).maximal')
    (fun t ht => contDepAt_of_data hS ht (hc t ht)) (fun t ht => (hS t ht).normalised) hω
    (fun t ht => (hS t ht).asympFlatWith (hA t ht)) h0 h1

end ScalarCollapse
