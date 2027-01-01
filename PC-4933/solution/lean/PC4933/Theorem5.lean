import PC4933.Core
import PC4933.Lattice

/-!
# Theorem 5 for p-theories in the sense of [W, Definition A.12]

First the facts about stabilizers and orientations ([W, Propositions A.7, A.8, Corollary A.11]), then the data of `CoreData`,
then the main theorem `PTheory.constraint_group_dual`.
-/

open Module

noncomputable section

namespace PC4933

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

namespace FusionTheory

variable (F : FusionTheory T S)

include F in
theorem free_T : Module.Free ℤ (Additive T) := Module.Free.of_basis F.basis
include F in
theorem finite_T : Module.Finite ℤ (Additive T) := Module.Finite.of_basis F.basis

include F in
theorem fg_T : Group.FG T := by
  have := F.finite_T
  have h : AddGroup.FG (Additive T) := Module.Finite.iff_addGroup_fg.mp this
  exact GroupFG.iff_add_fg.mpr h

include F in
theorem noetherian : IsNoetherian (MonoidAlgebra ℤ T) S := by
  have := F.fg_T
  have := F.fg
  have : IsNoetherianRing (MonoidAlgebra ℤ T) := Algebra.FiniteType.isNoetherianRing ℤ _
  infer_instance

/-- `η` as a function on `T` -/
def eta (g : T) : Fin 3 → ℝ := F.η (Additive.ofMul g)

theorem eta_mul (g h : T) : F.eta (g * h) = F.eta g + F.eta h := map_add F.η _ _

theorem eta_inv (g : T) : F.eta g⁻¹ = - F.eta g := map_neg F.η _

theorem eta_pow (g : T) (m : ℕ) : F.eta (g ^ m) = (m : ℝ) • F.eta g := by
  rw [Nat.cast_smul_eq_nsmul]; exact map_nsmul F.η m _

theorem eta_zpow (g : T) (k : ℤ) : F.eta (g ^ k) = (k : ℝ) • F.eta g := by
  rw [Int.cast_smul_eq_zsmul]; exact map_zsmul F.η k _

/-- the real span of `η(H)` -/
def spanR (H : Subgroup T) : Submodule ℝ (Fin 3 → ℝ) := Submodule.span ℝ {v | ∃ g ∈ H, v = F.eta g}

theorem eta_mem_spanR {H : Subgroup T} {g : T} (hg : g ∈ H) : F.eta g ∈ F.spanR H := Submodule.subset_span ⟨g, hg, rfl⟩

theorem spanR_mono {H₁ H₂ : Subgroup T} (h : H₁ ≤ H₂) : F.spanR H₁ ≤ F.spanR H₂ :=
  Submodule.span_mono fun _ ⟨g, hg, hv⟩ => ⟨g, h hg, hv⟩

theorem spanR_le {H : Subgroup T} {V : Submodule ℝ (Fin 3 → ℝ)} (h : ∀ g ∈ H, F.eta g ∈ V) : F.spanR H ≤ V :=
  Submodule.span_le.mpr fun _ ⟨g, hg, hv⟩ => hv ▸ h g hg

theorem finrank_spanR (H : Subgroup T) : finrank ℝ (F.spanR H) = finrank ℤ (lat H) := by
  rw [← finrank_span_eta F.basis F.η F.η_basis H]
  have : {v | ∃ g ∈ H, v = F.eta g} = F.η '' (lat H : Set (Additive T)) := by
    ext v; constructor
    · rintro ⟨g, hg, rfl⟩; exact ⟨Additive.ofMul g, hg, rfl⟩
    · rintro ⟨x, hx, rfl⟩; exact ⟨x.toMul, hx, rfl⟩
  unfold spanR
  rw [this]

theorem finrank_le_three (V : Submodule ℝ (Fin 3 → ℝ)) : finrank ℝ V ≤ 3 := by
  have := Submodule.finrank_le V
  rwa [finrank_fin_fun] at this

theorem isPlanon_iff (x : S) : F.IsPlanon x ↔ finrank ℝ (F.orientation x) = 2 := by
  have := F.free_T
  have := F.finite_T
  change _ ↔ finrank ℝ (F.spanR (stab x)) = 2
  rw [finrank_spanR]
  exact ⟨fun ⟨e⟩ => finrank_lat e, fun h => equiv_of_finrank_lat h⟩

theorem eq_zero_of_finrank {x : S} (h : finrank ℝ (F.orientation x) = 3) : x = 0 := by
  have := F.free_T
  have := F.finite_T
  change finrank ℝ (F.spanR (stab x)) = 3 at h
  rw [finrank_spanR] at h
  exact F.no_fully_mobile x (equiv_of_finrank_lat h)

theorem finrank_plane (a : F.Orientation) : finrank ℝ a.1 = 2 := by
  obtain ⟨p, hp, h⟩ := a.2
  rw [← h]; exact (F.isPlanon_iff p).mp hp

/-- the translations in the plane `a` -/
def plane (a : F.Orientation) : Subgroup T where
  carrier := {g | F.eta g ∈ a.1}
  one_mem' := by
    change F.η 0 ∈ a.1
    rw [map_zero]; exact Submodule.zero_mem _
  mul_mem' := fun {g h} hg hh => by
    simp only [Set.mem_ofPred_eq] at hg hh ⊢
    rw [eta_mul]; exact Submodule.add_mem _ hg hh
  inv_mem' := fun {g} hg => by
    simp only [Set.mem_ofPred_eq] at hg ⊢
    rw [eta_inv]; exact Submodule.neg_mem _ hg

theorem mem_plane {a : F.Orientation} {g : T} : g ∈ F.plane a ↔ F.eta g ∈ a.1 := Iff.rfl

theorem stab_le_plane {a : F.Orientation} {p : S} (h : F.orientation p = a.1) : (stab p : Subgroup T) ≤ F.plane a := fun g hg => by
  rw [mem_plane, ← h]; exact F.eta_mem_spanR hg

theorem exists_pow_stab {a : F.Orientation} {p : S} (hp : F.IsPlanon p) (h : F.orientation p = a.1) {u : T} (hu : u ∈ F.plane a) :
    ∃ m : ℕ, 0 < m ∧ u ^ m ∈ (stab p : Subgroup T) := by
  have := F.free_T
  have := F.finite_T
  have hle := F.stab_le_plane h
  refine exists_pow_mem hle ?_ hu
  rw [← F.finrank_spanR, ← F.finrank_spanR]
  apply le_antisymm
  · exact Submodule.finrank_mono (F.spanR_mono hle)
  · have h1 : finrank ℝ (F.spanR (F.plane a)) ≤ finrank ℝ a.1 := Submodule.finrank_mono (F.spanR_le fun g hg => hg)
    have h2 : finrank ℝ (F.spanR (stab p : Subgroup T)) = 2 := (F.isPlanon_iff p).mp hp
    rw [h2]; rwa [F.finrank_plane a] at h1

theorem exists_pow_fix {a : F.Orientation} {x : S} (hx : x ∈ F.planonModule a) {u : T} (hu : u ∈ F.plane a) :
    ∃ m : ℕ, 0 < m ∧ u ^ m ∈ (stab x : Subgroup T) := by
  induction hx using Submodule.span_induction with
  | mem p hp => exact F.exists_pow_stab hp.1 hp.2 hu
  | zero => exact ⟨1, one_pos, by rw [mem_stab, smul_zero]⟩
  | add x y _ _ hx hy =>
    obtain ⟨m, hm, h⟩ := hx
    obtain ⟨m', hm', h'⟩ := hy
    refine ⟨m * m', Nat.mul_pos hm hm', ?_⟩
    have h1 : u ^ (m * m') ∈ (stab x : Subgroup T) := by rw [pow_mul]; exact Subgroup.pow_mem _ h _
    have h2 : u ^ (m * m') ∈ (stab y : Subgroup T) := by rw [mul_comm, pow_mul]; exact Subgroup.pow_mem _ h' _
    rw [mem_stab] at h1 h2 ⊢
    rw [smul_add, h1, h2]
  | smul r x _ hx =>
    obtain ⟨m, hm, h⟩ := hx
    refine ⟨m, hm, ?_⟩
    rw [mem_stab] at h ⊢
    rw [smul_comm, h]

/-- `T_a`, the stabilizer of the module `S_a` ([W, Eq. (4)]) -/
def Ta (a : F.Orientation) : Subgroup T := ⨅ p : F.planonModule a, stab (p : S)

theorem mem_Ta {a : F.Orientation} {g : T} : g ∈ F.Ta a ↔ ∀ p ∈ F.planonModule a, tr g • p = p := by
  unfold Ta
  rw [Subgroup.mem_iInf]
  exact ⟨fun h p hp => h ⟨p, hp⟩, fun h p => h p.1 p.2⟩

/-- [W, Proposition A.8], in the form: every translation in the plane `a` has a positive power in `T_a`. -/
theorem exists_pow_Ta {a : F.Orientation} {u : T} (hu : u ∈ F.plane a) : ∃ m : ℕ, 0 < m ∧ u ^ m ∈ F.Ta a := by
  classical
  have := F.noetherian
  obtain ⟨X, hX⟩ : (F.planonModule a).FG := IsNoetherian.noetherian _
  have hXa : ∀ x ∈ X, x ∈ F.planonModule a := fun x hx => hX ▸ Submodule.subset_span hx
  have key : ∀ Y : Finset S, (∀ y ∈ Y, y ∈ F.planonModule a) → ∃ m : ℕ, 0 < m ∧ ∀ y ∈ Y, u ^ m ∈ (stab y : Subgroup T) := by
    intro Y
    induction Y using Finset.induction_on with
    | empty => exact fun _ => ⟨1, one_pos, fun y hy => absurd hy (Finset.notMem_empty y)⟩
    | insert y Y _ ih =>
      intro hY
      obtain ⟨m, hm, h⟩ := ih fun z hz => hY z (Finset.mem_insert_of_mem hz)
      obtain ⟨m', hm', h'⟩ := F.exists_pow_fix (hY y (Finset.mem_insert_self y Y)) hu
      refine ⟨m * m', Nat.mul_pos hm hm', fun z hz => ?_⟩
      rcases Finset.mem_insert.mp hz with rfl | hz
      · rw [mul_comm, pow_mul]; exact Subgroup.pow_mem _ h' _
      · rw [pow_mul]; exact Subgroup.pow_mem _ (h z hz) _
  obtain ⟨m, hm, h⟩ := key X hXa
  refine ⟨m, hm, F.mem_Ta.mpr fun p hp => ?_⟩
  rw [← hX] at hp
  induction hp using Submodule.span_induction with
  | mem p hp => exact h p hp
  | zero => rw [smul_zero]
  | add x y _ _ hx hy => rw [smul_add, hx, hy]
  | smul r x _ hx => rw [smul_comm, hx]

theorem Ta_le_stab {a : F.Orientation} {p : S} (hp : p ∈ F.planonModule a) : F.Ta a ≤ stab p := fun _ hg => F.mem_Ta.mp hg p hp

/-- `T_a` spans the plane `a`. -/
theorem spanR_Ta (a : F.Orientation) : F.spanR (F.Ta a) = a.1 := by
  obtain ⟨p, hp, h⟩ := a.2
  have hpa : p ∈ F.planonModule a := Submodule.subset_span ⟨hp, h⟩
  apply le_antisymm
  · rw [← h]; exact F.spanR_mono (F.Ta_le_stab hpa)
  · conv_lhs => rw [← h]
    refine F.spanR_le (H := stab p) fun g hg => ?_
    obtain ⟨m, hm, hgm⟩ := F.exists_pow_Ta (F.stab_le_plane h hg)
    have h1 := F.eta_mem_spanR hgm
    rw [eta_pow] at h1
    have hm' : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
    have h2 := Submodule.smul_mem _ (m : ℝ)⁻¹ h1
    rwa [smul_smul, inv_mul_cancel₀ hm', one_smul] at h2

theorem eta_mem_of_mem_Ta {a : F.Orientation} {g : T} (hg : g ∈ F.Ta a) : F.eta g ∈ a.1 := by
  have := F.eta_mem_spanR hg
  rwa [F.spanR_Ta] at this

/-- Lemma 1(3), first equality: `S_a` consists of the elements that are fixed by `T_a`. -/
theorem mem_planonModule_iff (a : F.Orientation) (x : S) : x ∈ F.planonModule a ↔ ∀ g ∈ F.Ta a, tr g • x = x := by
  constructor
  · exact fun hx g hg => F.mem_Ta.mp hg x hx
  · intro h
    by_cases hx : x = 0
    · rw [hx]; exact Submodule.zero_mem _
    have hle : a.1 ≤ F.orientation x := by
      rw [← F.spanR_Ta a]; exact F.spanR_mono h
    have h2 : finrank ℝ a.1 ≤ finrank ℝ (F.orientation x) := Submodule.finrank_mono hle
    have h3 := finrank_le_three (F.orientation x)
    have h4 : finrank ℝ (F.orientation x) ≠ 3 := fun h => hx (F.eq_zero_of_finrank h)
    rw [F.finrank_plane a] at h2
    have h5 : finrank ℝ (F.orientation x) = 2 := by omega
    refine Submodule.subset_span ⟨(F.isPlanon_iff x).mpr h5, ?_⟩
    exact (Submodule.eq_of_le_of_finrank_eq hle (by rw [F.finrank_plane a, h5])).symm

/-- a planon that is fixed by a power of a transverse translation is zero -/
theorem eq_zero_of_fix {a : F.Orientation} {g : T} (hg : F.eta g ∉ a.1) {p : S} (hp : p ∈ F.planonModule a) {i : ℤ} (hi : i ≠ 0)
    (h : tr (g ^ i) • p = p) : p = 0 := by
  have hle : a.1 ≤ F.orientation p := by
    rw [← F.spanR_Ta a]; exact F.spanR_mono (F.Ta_le_stab hp)
  have hgp : F.eta g ∈ F.orientation p := by
    have h1 : F.eta (g ^ i) ∈ F.orientation p := F.eta_mem_spanR (H := stab p) h
    rw [eta_zpow] at h1
    have hi' : (i : ℝ) ≠ 0 := by exact_mod_cast hi
    have h2 := Submodule.smul_mem _ (i : ℝ)⁻¹ h1
    rwa [smul_smul, inv_mul_cancel₀ hi', one_smul] at h2
  have hlt : a.1 < F.orientation p := lt_of_le_of_ne hle fun h => hg (h ▸ hgp)
  have h2 := Submodule.finrank_lt_finrank_of_lt hlt
  have h3 := finrank_le_three (F.orientation p)
  rw [F.finrank_plane a] at h2
  exact F.eq_zero_of_finrank (by omega)

theorem exists_transverse {a b : F.Orientation} (hab : a ≠ b) : ∃ g ∈ F.Ta b, F.eta g ∉ a.1 := by
  by_contra h
  push Not at h
  have hle : b.1 ≤ a.1 := by rw [← F.spanR_Ta b]; exact F.spanR_le h
  exact hab (Subtype.ext (Submodule.eq_of_le_of_finrank_eq hle (by rw [F.finrank_plane, F.finrank_plane])).symm)

/-- `T_a` and a transverse translation generate a subgroup of finite index. -/
theorem exists_pow_eq {a : F.Orientation} {g : T} (hg : F.eta g ∉ a.1) (u : T) :
    ∃ m : ℕ, 0 < m ∧ ∃ k : ℤ, ∃ h ∈ F.Ta a, u ^ m = h * g ^ k := by
  have := F.free_T
  have := F.finite_T
  let H := F.Ta a ⊔ Subgroup.zpowers g
  have hle : a.1 ≤ F.spanR H := by rw [← F.spanR_Ta a]; exact F.spanR_mono le_sup_left
  have hgH : F.eta g ∈ F.spanR H := F.eta_mem_spanR (le_sup_right (a := F.Ta a) (Subgroup.mem_zpowers g))
  have hlt : a.1 < F.spanR H := lt_of_le_of_ne hle fun h => hg (h ▸ hgH)
  have h2 := Submodule.finrank_lt_finrank_of_lt hlt
  rw [F.finrank_plane a] at h2
  have h3 := finrank_le_three (F.spanR (⊤ : Subgroup T))
  have h4 : finrank ℝ (F.spanR H) ≤ finrank ℝ (F.spanR (⊤ : Subgroup T)) := Submodule.finrank_mono (F.spanR_mono le_top)
  obtain ⟨m, hm, h⟩ := exists_pow_mem (le_top : H ≤ ⊤) (by rw [← F.finrank_spanR, ← F.finrank_spanR]; omega) (Subgroup.mem_top u)
  obtain ⟨y, hy, z, hz, hyz⟩ := Subgroup.mem_sup.mp h
  obtain ⟨k, rfl⟩ := Subgroup.mem_zpowers_iff.mp hz
  exact ⟨m, hm, k, y, hy, hyz.symm⟩

end FusionTheory

namespace PTheory

variable (P : PTheory T S)

theorem mem_K {a : P.Orientation} {x : S} : x ∈ P.K a ↔ ∀ p : P.planonModule a, P.pair a p x = 0 := Iff.rfl

/-- Lemma 1(1) -/
theorem sub_mem_K (a : P.Orientation) {g : T} (hg : g ∈ P.Ta a) (x : S) : tr g • x - x ∈ P.K a := by
  intro p
  have h := P.pair_inv a g p x
  have h1 : tr g • p = p := Subtype.ext (P.mem_Ta.mp hg p.1 p.2)
  rw [h1] at h
  rw [map_sub, h, sub_self]

/-- Lemma 1(2) -/
theorem mem_K_of_transverse (a : P.Orientation) {g : T} (hg : P.eta g ∉ a.1) {x : S} (h : tr g • x - x ∈ P.K a) : x ∈ P.K a := by
  intro p
  by_cases hp : p = 0
  · rw [hp, map_zero, AddMonoidHom.zero_apply]
  obtain ⟨m, hm⟩ := P.pair_local a p x g (fun i hi => by
    by_contra hne
    exact hp (Subtype.ext (P.eq_zero_of_fix hg p.2 hne (congrArg Subtype.val hi))))
  have hx : ∀ k : ℕ, tr (g ^ k) • x - x ∈ P.K a := by
    intro k
    induction k with
    | zero => rw [pow_zero, tr_one_smul, sub_self]; exact Submodule.zero_mem _
    | succ k ih =>
      have h1 : tr (g ^ (k + 1)) • x - x = tr (g ^ k) • (tr g • x - x) + (tr (g ^ k) • x - x) := by
        rw [pow_succ, tr_mul_smul, smul_sub]; abel
      rw [h1]
      exact Submodule.add_mem _ (Submodule.smul_mem _ _ h) ih
  have h1 := P.pair_inv a (g ^ m) p x
  have h2 : P.pair a (tr (g ^ m) • p) (tr (g ^ m) • x) = P.pair a (tr (g ^ m) • p) x := by
    have := hx m (tr (g ^ m) • p)
    rw [map_sub] at this
    exact sub_eq_zero.mp this
  have h3 := hm (m : ℤ) (by rw [abs_of_nonneg (Int.natCast_nonneg m)])
  rw [zpow_natCast] at h3
  rw [← h1, h2, h3]

/-- the algebraic data used in the proof -/
def coreData (hP : P.PlanonModular) : CoreData T S P.Orientation where
  Sa := P.planonModule
  K := P.K
  Ta := P.Ta
  tv a g := P.eta g ∉ a.1
  mem_Sa := P.mem_planonModule_iff
  sub_mem_K a g hg x := P.sub_mem_K a hg x
  mem_K_of_tv a g hg x h := P.mem_K_of_transverse a hg h
  exists_tv a b h := P.exists_transverse h
  tv_inv a g h := by rw [P.eta_inv, Submodule.neg_mem_iff]; exact h
  tv_pow a g h m hm := by
    rw [P.eta_pow]
    have hm' : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
    exact fun h' => h ((Submodule.smul_mem_iff _ hm').mp h')
  exists_pow a g h u := P.exists_pow_eq h u
  pow_notMem a g h m hm := by
    intro h1
    have h2 := P.eta_mem_of_mem_Ta h1
    rw [P.eta_pow] at h2
    have hm' : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
    exact h ((Submodule.smul_mem_iff _ hm').mp h2)
  modular x h := by
    by_contra hx
    obtain ⟨a, p, hp⟩ := hP x hx
    exact hp (h a p)

/-- The set of orientations is finite ([W, Corollary A.11]), so `Q` is the direct sum of the `S / K_a`. -/
theorem finite_orientation (hP : P.PlanonModular) : Finite P.Orientation := by
  have := P.noetherian
  have hind : iSupIndep P.planonModule := by
    intro a
    rw [disjoint_iff_inf_le]
    intro x hx
    have hx1 : x ∈ P.planonModule a := hx.1
    have hx2 : x ∈ ⨆ b, ⨆ (_ : b ≠ a), P.planonModule b := hx.2
    have hle : (⨆ b, ⨆ (_ : b ≠ a), P.planonModule b) ≤ P.K a :=
      iSup_le fun b => iSup_le fun hb y hy => ((P.coreData hP).mem_Sa_iff b y).mp hy a (Ne.symm hb)
    refine (Submodule.mem_bot _).mpr ((P.coreData hP).modular x fun b => ?_)
    by_cases hb : b = a
    · rw [hb]; exact hle hx2
    · exact ((P.coreData hP).mem_Sa_iff a x).mp hx1 b hb
  have hfin := WellFoundedGT.finite_ne_bot_of_iSupIndep hind
  have huniv : {a | P.planonModule a ≠ ⊥} = Set.univ := by
    refine Set.eq_univ_of_forall fun a => ?_
    obtain ⟨p, hp, h⟩ := a.2
    intro hbot
    have h0 : p = 0 := by
      have : p ∈ P.planonModule a := Submodule.subset_span ⟨hp, h⟩
      rw [hbot] at this
      exact (Submodule.mem_bot _).mp this
    -- the stabilizer of `0` is `T`, which has rank 3
    have h1 := (P.isPlanon_iff p).mp hp
    have := P.free_T
    have := P.finite_T
    have h2 : finrank ℝ (P.orientation p) = 3 := by
      change finrank ℝ (P.spanR (stab p)) = 3
      have htop : (stab p : Subgroup T) = ⊤ := by
        rw [eq_top_iff]; intro g _; rw [mem_stab, h0, smul_zero]
      rw [P.finrank_spanR, htop]
      have e : lat (⊤ : Subgroup T) = ⊤ := by ext x; exact ⟨fun _ => trivial, fun _ => trivial⟩
      rw [e, finrank_top, finrank_eq_card_basis P.basis, Fintype.card_fin]
    omega
  rw [huniv] at hfin
  exact Set.finite_univ_iff.mp hfin

/-- an isomorphism `Φ : S ≅ S^⋆` as a pairing -/
def duality (hP : P.PlanonModular) (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    (Φ : S ≃+ localDual S t) (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) : CoreData.Duality (P.coreData hP) QZ t where
  β := (localDual S t).subtype.comp Φ.toAddMonoidHom
  inv g x y := by
    change (Φ (tr g • x)).1 (tr g • y) = (Φ x).1 y
    rw [hΦ, ← tr_mul_smul, inv_mul_cancel, tr_one_smul]
  loc x := (Φ x).2
  inj x h := by
    have h1 : Φ x = 0 := Subtype.ext (AddMonoidHom.ext h)
    exact Φ.map_eq_zero_iff.mp h1
  surj φ hφ := ⟨Φ.symm ⟨φ, hφ⟩, fun y => by
    change (Φ (Φ.symm ⟨φ, hφ⟩)).1 y = φ y
    rw [Φ.apply_symm_apply]⟩
  tv := ht

/-- **Main theorem.**  Let `P` be a planon-modular p-theory, `t` a translation that lies in none of the planes `a ∈ 𝒜`, and suppose that
`S ≅ S^⋆` as `T`-modules, where `T` acts on `S^⋆` by `(g φ)(y) = φ(g⁻¹ y)`.  Then `C` and `W₁` are finite and `C ≅ Hom(W₁, ℚ/ℤ) ≅ W₁`. -/
theorem constraint_group_dual (hP : P.PlanonModular) (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    (Φ : S ≃+ localDual S t) (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have := P.fg
  exact ⟨hfin, (P.coreData hP).core P.n_pos P.n_smul (P.duality hP t ht Φ hΦ)⟩

/-- in the situation of Theorem 5 some power `t ^ j`, `j > 0`, acts trivially on the finite group `W₁` -/
theorem exists_pow_trivial_W₁ (hP : P.PlanonModular) (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    (Φ : S ≃+ localDual S t) (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) : ∃ j : ℕ, 0 < j ∧ ∀ w : P.W₁, tr (t ^ j) • w = w := by
  obtain ⟨_, _, hW, _⟩ := P.constraint_group_dual hP t ht Φ hΦ
  exact CoreData.exists_pow_trivial t P.W₁

/-- **Formula (4.3).**  In the situation of Theorem 5 let `t ^ j`, `j > 0`, act trivially on `W₁`.  Then for every `s ∈ S` there are `p_a ∈ S_a` with `(t ^ j - 1) s = Σ_a p_a`, and
there is an isomorphism `C ≅ Hom(W₁, ℚ/ℤ)` that maps the class of `(π_a(x_a))_a` to the character `s ↦ Σ_a Σ_k Φ(x_a)(t^{jk} p_a)`.  It commutes with translations, which act on
characters by `(g χ)(w) = χ(g⁻¹ w)`. -/
theorem constraint_group_dual_formula (hP : P.PlanonModular) (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    (Φ : S ≃+ localDual S t) (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) {j : ℕ} (hj : 0 < j) (hW : ∀ w : P.W₁, tr (t ^ j) • w = w) :
    (∀ s : S, ∃ p : ∀ a, P.planonModule a, ∑ᶠ a, (p a : S) = tr (t ^ j) • s - s) ∧
    ∃ e : P.C ≃+ (P.W₁ →+ QZ), (∀ (x : P.Orientation → S) (s : S) (p : ∀ a, P.planonModule a), ∑ᶠ a, (p a : S) = tr (t ^ j) • s - s →
      e ((LinearMap.range P.π).mkQ fun a => (P.K a).mkQ (x a)) ((⨆ a, P.planonModule a).mkQ s) = ∑ᶠ a, ∑ᶠ k : ℤ, (Φ (x a)).1 (tr ((t ^ j) ^ k) • (p a : S))) ∧
      ∀ (g : T) (c : P.C) (w : P.W₁), e (tr g • c) w = e c (tr g⁻¹ • w) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have := P.fg
  have hex : ∀ s : S, ∃ p : ∀ a, P.planonModule a, ∑ᶠ a, (p a : S) = tr (t ^ j) • s - s := by
    intro s
    have h1 : tr (t ^ j) • s - s ∈ LinearMap.range (P.coreData hP).sum := by
      rw [(P.coreData hP).range_sum, ← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply, map_sub, map_smul]
      exact sub_eq_zero.mpr (hW _)
    obtain ⟨p, hp⟩ := h1
    exact ⟨p, by rw [← hp, (P.coreData hP).sum_apply, finsum_eq_sum_of_fintype]⟩
  obtain ⟨e, he'⟩ := (P.coreData hP).core_formula P.n_pos P.n_smul (P.duality hP t ht Φ hΦ) hj hW
  have he : ∀ (x : P.Orientation → S) (s : S) (p : ∀ a, P.planonModule a), ∑ᶠ a, (p a : S) = tr (t ^ j) • s - s →
      e ((LinearMap.range P.π).mkQ fun a => (P.K a).mkQ (x a)) ((⨆ a, P.planonModule a).mkQ s) = ∑ᶠ a, ∑ᶠ k : ℤ, (Φ (x a)).1 (tr ((t ^ j) ^ k) • (p a : S)) := by
    intro x s p hp
    rw [finsum_eq_sum_of_fintype] at hp ⊢
    exact he' x s p hp
  refine ⟨hex, e, he, fun g c w => ?_⟩
  obtain ⟨q, rfl⟩ := Submodule.mkQ_surjective _ c
  choose x hx using fun a => (P.K a).mkQ_surjective (q a)
  obtain rfl : (fun a => (P.K a).mkQ (x a)) = q := funext hx
  obtain ⟨s, rfl⟩ := Submodule.mkQ_surjective _ w
  obtain ⟨p, hp⟩ := hex (tr g⁻¹ • s)
  have h1 := he (fun a => tr g • x a) s (fun a => tr g • p a) (by
    rw [finsum_eq_sum_of_fintype] at hp ⊢
    change ∑ a, tr g • (p a : S) = _
    have h0 : tr g • tr g⁻¹ • s = s := by rw [← tr_mul_smul, mul_inv_cancel, tr_one_smul]
    rw [← Finset.smul_sum, hp, smul_sub, smul_comm (tr g) (tr (t ^ j)), h0])
  refine Eq.trans (?_ : _ = e ((LinearMap.range P.π).mkQ fun a => (P.K a).mkQ (tr g • x a)) ((⨆ a, P.planonModule a).mkQ s)) (h1.trans (Eq.trans ?_ (he x _ p hp).symm))
  · rfl
  · refine finsum_congr fun a => finsum_congr fun k => ?_
    change (Φ (tr g • x a)).1 (tr ((t ^ j) ^ k) • tr g • (p a : S)) = _
    rw [hΦ, smul_comm (tr ((t ^ j) ^ k)) (tr g), ← tr_mul_smul, inv_mul_cancel, tr_one_smul]

end PTheory

end PC4933
