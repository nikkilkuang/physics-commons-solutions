import PC4933.Local

/-!
# The algebraic core of Theorem 5

`CoreData` collects what the proof uses of a planon-modular p-theory (Lemma 1(1), (2) and the ranks of the stabilizers);
`Duality` is an isomorphism `S ≅ S^⋆`.  `CoreData.core` is Theorem 5 in these terms.
-/

open Module

noncomputable section

set_option linter.unusedSectionVars false

namespace PC4933

/-- The algebraic data of a planon-modular p-theory that the proof uses.  `tv a g`: the translation `g` is transverse to the orientation `a`. -/
structure CoreData (T S : Type*) [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (A : Type*) where
  Sa : A → Submodule (MonoidAlgebra ℤ T) S
  K : A → Submodule (MonoidAlgebra ℤ T) S
  Ta : A → Subgroup T
  tv : A → T → Prop
  mem_Sa : ∀ a x, x ∈ Sa a ↔ ∀ g ∈ Ta a, tr g • x = x
  sub_mem_K : ∀ a, ∀ g ∈ Ta a, ∀ x, tr g • x - x ∈ K a
  mem_K_of_tv : ∀ a g, tv a g → ∀ x, tr g • x - x ∈ K a → x ∈ K a
  exists_tv : ∀ a b, a ≠ b → ∃ g ∈ Ta b, tv a g
  tv_inv : ∀ a g, tv a g → tv a g⁻¹
  tv_pow : ∀ a g, tv a g → ∀ m : ℕ, 0 < m → tv a (g ^ m)
  exists_pow : ∀ a g, tv a g → ∀ u : T, ∃ m : ℕ, 0 < m ∧ ∃ k : ℤ, ∃ h ∈ Ta a, u ^ m = h * g ^ k
  pow_notMem : ∀ a g, tv a g → ∀ m : ℕ, 0 < m → g ^ m ∉ Ta a
  modular : ∀ x, (∀ a, x ∈ K a) → x = 0

namespace CoreData

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] {A : Type*}
variable (D : CoreData T S A)

/-- Lemma 1(3) -/
theorem mem_Sa_iff (a : A) (x : S) : x ∈ D.Sa a ↔ ∀ b, b ≠ a → x ∈ D.K b := by
  constructor
  · intro hx b hb
    obtain ⟨g, hg, htv⟩ := D.exists_tv b a hb
    refine D.mem_K_of_tv b g htv x ?_
    rw [(D.mem_Sa a x).mp hx g hg, sub_self]
    exact Submodule.zero_mem _
  · intro hx
    rw [D.mem_Sa]
    intro g hg
    refine sub_eq_zero.mp (D.modular _ fun b => ?_)
    by_cases hb : b = a
    · subst hb; exact D.sub_mem_K b g hg x
    · exact Submodule.sub_mem _ (Submodule.smul_mem _ _ (hx b hb)) (hx b hb)

variable [Fintype A] [DecidableEq A]

/-- a choice of translations `g a b` in the plane `b`, transverse to `a` -/
structure Trans where
  g : A → A → T
  mem : ∀ a b, b ≠ a → g a b ∈ D.Ta b
  tv : ∀ a b, b ≠ a → D.tv a (g a b)

theorem exists_trans : Nonempty D.Trans := by
  choose g hg using fun a b (h : a ≠ b) => D.exists_tv a b h
  exact ⟨⟨fun a b => if h : a ≠ b then g a b h else 1, fun a b h => by
    rw [dite_eq_left (Ne.symm h)]; exact (hg a b (Ne.symm h)).1, fun a b h => by
    rw [dite_eq_left (Ne.symm h)]; exact (hg a b (Ne.symm h)).2⟩⟩

variable {D}

def Trans.inv (t : D.Trans) : D.Trans where
  g a b := (t.g a b)⁻¹
  mem a b h := (D.Ta b).inv_mem (t.mem a b h)
  tv a b h := D.tv_inv a _ (t.tv a b h)

/-- `α_a` (up to a sign) -/
def Trans.alpha (t : D.Trans) (a : A) : MonoidAlgebra ℤ T := ∏ b ∈ Finset.univ.erase a, (tr (t.g a b) - 1)

theorem sub_one_smul' (g : T) (x : S) : (tr g - 1 : MonoidAlgebra ℤ T) • x = tr g • x - x := by rw [sub_smul, one_smul]

/-- Lemma 1(4), first part -/
theorem alpha_smul_mem (t : D.Trans) (a : A) (x : S) : t.alpha a • x ∈ D.Sa a := by
  rw [D.mem_Sa_iff]
  intro b hb
  unfold Trans.alpha
  rw [← Finset.mul_prod_erase _ _ (Finset.mem_erase.mpr ⟨hb, Finset.mem_univ b⟩), mul_smul, sub_one_smul']
  exact D.sub_mem_K b _ (t.mem a b hb) _

theorem mem_K_of_prod (a : A) (s : Finset A) (g : A → T) (hg : ∀ b ∈ s, D.tv a (g b)) (x : S)
    (h : (∏ b ∈ s, (tr (g b) - 1 : MonoidAlgebra ℤ T)) • x ∈ D.K a) : x ∈ D.K a := by
  induction s using Finset.induction_on generalizing x with
  | empty => simpa using h
  | insert i s hi ih =>
    refine ih (fun j hj => hg j (Finset.mem_insert_of_mem hj)) x ?_
    refine D.mem_K_of_tv a (g i) (hg i (Finset.mem_insert_self i s)) _ ?_
    rwa [Finset.prod_insert hi, mul_smul, sub_one_smul'] at h

/-- Lemma 1(4), second part -/
theorem mem_K_iff (t : D.Trans) (a : A) (x : S) : x ∈ D.K a ↔ t.alpha a • x = 0 := by
  constructor
  · intro hx
    refine D.modular _ fun b => ?_
    by_cases hb : b = a
    · subst hb; exact Submodule.smul_mem _ _ hx
    · exact (D.mem_Sa_iff a _).mp (alpha_smul_mem t a x) b hb
  · intro hx
    refine mem_K_of_prod a (Finset.univ.erase a) (t.g a) (fun b hb => t.tv a b (Finset.ne_of_mem_erase hb)) x ?_
    unfold Trans.alpha at hx
    rw [hx]; exact Submodule.zero_mem _

/-- A functional that is local along `t` and invariant under `T_a` is local along every translation transverse to `a`. -/
theorem isLocal_of_tv {M G : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M] [AddCommGroup G] {φ : M →+ G} {t g : T} (a : A)
    (ht : D.tv a t) (hg : D.tv a g) (hφ : IsLocal t φ) (hinv : ∀ h ∈ D.Ta a, ∀ y, φ (tr h • y) = φ y) : IsLocal g φ := by
  obtain ⟨m, hm, k, h, hh, he⟩ := D.exists_pow a t ht g
  have hk : k ≠ 0 := by
    rintro rfl
    rw [zpow_zero, mul_one] at he
    exact D.pow_notMem a g hg m hm (he ▸ hh)
  refine IsLocal.of_pow hm ?_
  intro y
  refine ((hφ.zpow hk) y).subset ?_
  intro q hq
  simp only [Set.mem_ofPred_eq, ne_eq] at hq ⊢
  rw [he, mul_zpow, tr_mul_smul, hinv _ ((D.Ta a).zpow_mem hh q)] at hq
  exact hq

/-- An invariant local pairing that represents every local functional exactly once, i.e. an isomorphism `S ≅ S^⋆` of `T`-modules. -/
structure Duality (D : CoreData T S A) (G : Type*) [AddCommGroup G] (t : T) where
  β : S →+ S →+ G
  inv : ∀ (g : T) (x y : S), β (tr g • x) (tr g • y) = β x y
  loc : ∀ x : S, IsLocal t (β x)
  inj : ∀ x : S, (∀ y : S, β x y = 0) → x = 0
  surj : ∀ φ : S →+ G, IsLocal t φ → ∃ x, ∀ y, β x y = φ y
  tv : ∀ a, D.tv a t

namespace Duality

variable {G : Type*} [AddCommGroup G] {t : T} (B : Duality D G t)

theorem adj (g : T) (x y : S) : B.β (tr g • x) y = B.β x (tr g⁻¹ • y) := by
  rw [← B.inv g x (tr g⁻¹ • y), ← tr_mul_smul, mul_inv_cancel, tr_one_smul]

theorem adj_prod (s : Finset A) (g : A → T) (x y : S) :
    B.β ((∏ b ∈ s, (tr (g b) - 1 : MonoidAlgebra ℤ T)) • x) y = B.β x ((∏ b ∈ s, (tr (g b)⁻¹ - 1 : MonoidAlgebra ℤ T)) • y) := by
  induction s using Finset.induction_on generalizing x y with
  | empty => simp
  | insert i s hi ih =>
    rw [Finset.prod_insert hi, Finset.prod_insert hi, mul_comm (tr (g i)⁻¹ - 1), mul_smul, mul_smul, ← ih, sub_one_smul', sub_one_smul',
      map_sub, map_sub, AddMonoidHom.sub_apply, adj]

theorem adj_alpha (u : D.Trans) (a : A) (x y : S) : B.β (u.alpha a • x) y = B.β x (u.inv.alpha a • y) :=
  B.adj_prod _ _ x y

/-- Lemma 4(1): the functional of an element of `S_a` vanishes on `K_a`. -/
theorem vanish_K {a : A} {x z : S} (hx : x ∈ D.Sa a) (hz : z ∈ D.K a) : B.β x z = 0 := by
  obtain ⟨u⟩ := D.exists_trans
  have hinv : ∀ h ∈ D.Ta a, ∀ y, B.β x (tr h • y) = B.β x y := by
    intro h hh y
    have := B.adj h⁻¹ x y
    rw [inv_inv] at this
    rw [← this, (D.mem_Sa a x).mp hx _ ((D.Ta a).inv_mem hh)]
  have hloc : ∀ b ∈ Finset.univ.erase a, IsLocal (u.g a b) (B.β x) := fun b hb =>
    isLocal_of_tv a (B.tv a) (u.tv a b (Finset.ne_of_mem_erase hb)) (B.loc x) hinv
  have h1 := kill_of_prod (Finset.univ.erase a) (u.g a) hloc (x := z) (fun r => by
    have h2 : (∏ b ∈ Finset.univ.erase a, (tr (u.g a b) - 1 : MonoidAlgebra ℤ T)) • z = 0 := (mem_K_iff u a z).mp hz
    rw [h2, smul_zero, map_zero]) 1
  rwa [one_smul] at h1

/-- Lemma 4(2), first half: the functional of an element of `K_a` vanishes on `S_a`. -/
theorem vanish_Sa {a : A} {x p : S} (hx : x ∈ D.K a) (hp : p ∈ D.Sa a) : B.β x p = 0 := by
  obtain ⟨u⟩ := D.exists_trans
  let φ : D.Sa a →+ G := (B.β x).comp (D.Sa a).subtype.toAddMonoidHom
  have hφ : ∀ y : D.Sa a, φ y = B.β x (y : S) := fun y => rfl
  have hinv : ∀ h ∈ D.Ta a, ∀ y, φ (tr h • y) = φ y := by
    intro h hh y
    rw [hφ, hφ, Submodule.coe_smul, (D.mem_Sa a _).mp y.2 h hh]
  have hloct : IsLocal t φ := fun y => B.loc x (y : S)
  have hloc : ∀ b ∈ Finset.univ.erase a, IsLocal (u.inv.g a b) φ := fun b hb =>
    isLocal_of_tv a (B.tv a) (u.inv.tv a b (Finset.ne_of_mem_erase hb)) hloct hinv
  have h1 := kill_of_prod (Finset.univ.erase a) (u.inv.g a) hloc (x := (⟨p, hp⟩ : D.Sa a)) (fun r => by
    rw [hφ, smul_comm r]
    change B.β x (u.inv.alpha a • (r • p)) = 0
    rw [← adj_alpha, (mem_K_iff u a x).mp hx, map_zero, AddMonoidHom.zero_apply]) 1
  rwa [one_smul] at h1

/-- Lemma 4(2), second half -/
theorem mem_K_of_vanish {a : A} {z : S} (h : ∀ p ∈ D.Sa a, B.β z p = 0) : z ∈ D.K a := by
  obtain ⟨u⟩ := D.exists_trans
  rw [mem_K_iff u]
  refine B.inj _ fun y => ?_
  rw [adj_alpha]
  exact h _ (alpha_smul_mem u.inv a y)

/-- An element whose functional is invariant under `T_a` lies in `S_a`. -/
theorem mem_Sa_of_inv {a : A} {x : S} (h : ∀ g ∈ D.Ta a, ∀ y, B.β x (tr g • y) = B.β x y) : x ∈ D.Sa a := by
  rw [D.mem_Sa]
  intro g hg
  refine sub_eq_zero.mp (B.inj _ fun y => ?_)
  rw [map_sub, AddMonoidHom.sub_apply, adj, h _ ((D.Ta a).inv_mem hg), sub_self]

end Duality

variable (D)

/-- `Q = ⊕ S/K_a` -/
abbrev Q := ∀ a, S ⧸ D.K a

/-- `π : S → Q` -/
def pi : S →ₗ[MonoidAlgebra ℤ T] D.Q := LinearMap.pi fun a => (D.K a).mkQ

theorem pi_apply (x : S) (a : A) : D.pi x a = (D.K a).mkQ x := rfl

theorem pi_injective : Function.Injective D.pi := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro x hx
  refine D.modular x fun a => ?_
  have := congrFun hx a
  rwa [pi_apply, Pi.zero_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at this

/-- `⊕ S_a → S` -/
def sum : (∀ a, D.Sa a) →ₗ[MonoidAlgebra ℤ T] S := ∑ a, (D.Sa a).subtype ∘ₗ LinearMap.proj a

theorem sum_apply (p : ∀ a, D.Sa a) : D.sum p = ∑ a, (p a : S) := by
  simp [sum]

theorem sum_injective : Function.Injective D.sum := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro p hp
  rw [sum_apply] at hp
  funext a
  refine Subtype.ext (D.modular _ fun b => ?_)
  by_cases hb : b = a
  · subst hb
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ b)] at hp
    rw [eq_neg_of_add_eq_zero_left hp]
    exact Submodule.neg_mem _ (Submodule.sum_mem _ fun c hc => (D.mem_Sa_iff c _).mp (p c).2 b (Finset.ne_of_mem_erase hc).symm)
  · exact (D.mem_Sa_iff a _).mp (p a).2 b hb

theorem range_sum : LinearMap.range D.sum = ⨆ a, D.Sa a := by
  apply le_antisymm
  · rintro _ ⟨p, rfl⟩
    rw [sum_apply]
    exact Submodule.sum_mem _ fun a _ => Submodule.mem_iSup_of_mem a (p a).2
  · refine iSup_le fun a x hx => ⟨Pi.single a ⟨x, hx⟩, ?_⟩
    rw [sum_apply, Finset.sum_eq_single a]
    · rw [Pi.single_eq_same]
    · intro b _ hb; rw [Pi.single_eq_of_ne hb]; rfl
    · intro h; exact absurd (Finset.mem_univ a) h

/-- `C = Q / π(S)` -/
abbrev C := D.Q ⧸ LinearMap.range D.pi

/-- `W₁ = S / Σ S_a` -/
abbrev W := S ⧸ ⨆ a, D.Sa a

variable {D}

namespace Duality

variable {G : Type*} [AddCommGroup G] {t : T} (B : Duality D G t)

/-- Step 1 of Theorem 5 -/
theorem step1 (c : D.Q →ₗ[MonoidAlgebra ℤ T] S) (hc : ∀ q, D.pi (c q) = tr t • q - q)
    (hc' : ∀ s, c (D.pi s) = tr t • s - s) (x : S) :
    (∀ q, trace t (B.β x) (c q) = 0) ↔ x ∈ ⨆ a, D.Sa a := by
  constructor
  · intro h
    obtain ⟨ψ, hψ, hψ'⟩ := exists_extension D.pi c hc' (B.loc x) h
    -- the components of `ψ`
    let i : ∀ a, S →ₗ[MonoidAlgebra ℤ T] D.Q := fun a => LinearMap.single (MonoidAlgebra ℤ T) (fun a => S ⧸ D.K a) a ∘ₗ (D.K a).mkQ
    have hloc : ∀ a, IsLocal t (ψ.comp (i a).toAddMonoidHom) := by
      intro a y
      refine (hψ (i a y)).subset ?_
      intro k hk
      simp only [Set.mem_ofPred_eq, ne_eq] at hk ⊢
      rwa [← map_smul]
    choose p hp using fun a => B.surj _ (hloc a)
    have hpa : ∀ a, p a ∈ D.Sa a := by
      intro a
      refine B.mem_Sa_of_inv fun g hg y => ?_
      rw [hp, hp]
      change ψ (i a (tr g • y)) = ψ (i a y)
      refine congrArg ψ (sub_eq_zero.mp ?_)
      rw [← map_sub]
      change (Pi.single a ((D.K a).mkQ (tr g • y - y)) : D.Q) = 0
      rw [(Submodule.mkQ_apply _ _).trans ((Submodule.Quotient.mk_eq_zero _).mpr (D.sub_mem_K a g hg y)), Pi.single_zero]
    have hx : x = ∑ a, p a := by
      refine sub_eq_zero.mp (B.inj _ fun y => ?_)
      have h1 : D.pi y = ∑ a, i a y := by
        change D.pi y = ∑ a, Pi.single a ((D.K a).mkQ y)
        rw [show (fun a => Pi.single a ((D.K a).mkQ y)) = fun a => (Pi.single a (D.pi y a) : D.Q) from rfl, Finset.univ_sum_single]
      rw [map_sub, AddMonoidHom.sub_apply, map_sum, AddMonoidHom.finsetSum_apply, ← hψ' y, h1, map_sum, sub_eq_zero]
      exact Finset.sum_congr rfl fun a _ => (hp a y).symm
    rw [hx]
    exact Submodule.sum_mem _ fun a _ => Submodule.mem_iSup_of_mem a (hpa a)
  · intro hx q
    induction hx using Submodule.iSup_induction' with
    | zero =>
      rw [map_zero]; unfold trace; simp
    | add x y _ _ ih1 ih2 =>
      rw [map_add, trace_add_left (B.loc x) (B.loc y), ih1, ih2, add_zero]
    | mem a x hx =>
      -- `β x` vanishes on `K_a`, so it extends to `Q`
      let φ : (S ⧸ D.K a) →+ G := QuotientAddGroup.lift (D.K a).toAddSubgroup (B.β x) (fun z hz => B.vanish_K hx hz)
      have hφ : ∀ y : S, φ ((D.K a).mkQ y) = B.β x y := fun y => rfl
      let ψ : D.Q →+ G := φ.comp (Pi.evalAddMonoidHom _ a)
      have hψ : ∀ q : D.Q, ψ q = φ (q a) := fun q => rfl
      have hloc : IsLocal t ψ := by
        intro q
        obtain ⟨y, hy⟩ := (D.K a).mkQ_surjective (q a)
        refine (B.loc x y).subset ?_
        intro k hk
        simp only [Set.mem_ofPred_eq, ne_eq] at hk ⊢
        rwa [hψ, Pi.smul_apply, ← hy, ← map_smul, hφ] at hk
      rw [trace_comp D.pi (φ := B.β x) (ψ := ψ) (fun m => by rw [hψ, pi_apply, hφ]), hc]
      exact trace_sub_eq_zero hloc q

/-- the pairing `S/K_a × S_a → G` -/
def bar (a : A) : (S ⧸ D.K a) →+ (D.Sa a →+ G) :=
  QuotientAddGroup.lift (D.K a).toAddSubgroup
    (AddMonoidHom.mk' (fun x => (B.β x).comp (D.Sa a).subtype.toAddMonoidHom) (fun x y => by ext p; simp))
    (fun z hz => by ext p; exact B.vanish_Sa hz p.2)

theorem bar_mk (a : A) (x : S) (p : D.Sa a) : B.bar a ((D.K a).mkQ x) p = B.β x (p : S) := rfl

/-- the functional `(p_a) ↦ Σ_a β(x_a, p_a)` of an element `q = (π_a(x_a))_a` of `Q` -/
def lam : D.Q →+ ((∀ a, D.Sa a) →+ G) :=
  AddMonoidHom.mk' (fun q => ∑ a, (B.bar a (q a)).comp (Pi.evalAddMonoidHom _ a)) (fun q q' => by
    ext p; simp [Finset.sum_add_distrib])

theorem lam_apply (q : D.Q) (p : ∀ a, D.Sa a) : B.lam q p = ∑ a, B.bar a (q a) (p a) := by
  simp [lam]

theorem lam_local (q : D.Q) : IsLocal t (B.lam q) := by
  intro p
  choose x hx using fun a => (D.K a).mkQ_surjective (q a)
  refine (Set.finite_iUnion fun a => B.loc (x a) (p a : S)).subset ?_
  intro k hk
  by_contra hno
  apply hk
  simp only [Set.mem_iUnion, Set.mem_ofPred_eq, ne_eq, not_exists, not_not] at hno
  rw [lam_apply]
  refine Finset.sum_eq_zero fun a _ => ?_
  rw [← hx a, bar_mk]
  exact hno a

theorem lam_pi (x : S) (p : ∀ a, D.Sa a) : B.lam (D.pi x) p = B.β x (D.sum p) := by
  rw [lam_apply, sum_apply, map_sum]
  rfl

/-- Step 2 of Theorem 5 -/
theorem step2 (c : S →ₗ[MonoidAlgebra ℤ T] ∀ a, D.Sa a) (hc : ∀ s, D.sum (c s) = tr t • s - s)
    (hc' : ∀ p, c (D.sum p) = tr t • p - p) (q : D.Q) :
    (∀ s, trace t (B.lam q) (c s) = 0) ↔ q ∈ LinearMap.range D.pi := by
  constructor
  · intro h
    obtain ⟨ψ, hψ, hψ'⟩ := exists_extension D.sum c hc' (B.lam_local q) h
    obtain ⟨x, hx⟩ := B.surj ψ hψ
    refine ⟨x, funext fun a => ?_⟩
    obtain ⟨y, hy⟩ := (D.K a).mkQ_surjective (q a)
    rw [pi_apply, ← hy, ← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    refine B.mem_K_of_vanish fun p hp => ?_
    have h1 : D.sum (Pi.single a (⟨p, hp⟩ : D.Sa a)) = p := by
      rw [sum_apply, Finset.sum_eq_single a]
      · rw [Pi.single_eq_same]
      · intro b _ hb; rw [Pi.single_eq_of_ne hb]; rfl
      · intro h; exact absurd (Finset.mem_univ a) h
    have h2 : B.lam q (Pi.single a (⟨p, hp⟩ : D.Sa a)) = B.β y p := by
      rw [lam_apply, Finset.sum_eq_single a]
      · rw [Pi.single_eq_same, ← hy, bar_mk]
      · intro b _ hb; rw [Pi.single_eq_of_ne hb, map_zero]
      · intro h; exact absurd (Finset.mem_univ a) h
    rw [map_sub, AddMonoidHom.sub_apply, hx, ← h2, ← hψ', h1, sub_self]
  · rintro ⟨x, rfl⟩ s
    rw [trace_comp D.sum (φ := B.lam (D.pi x)) (ψ := B.β x) (B.lam_pi x), hc]
    exact trace_sub_eq_zero (B.loc x) s

end Duality

end CoreData

namespace CoreData

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] {A : Type*}
variable (D : CoreData T S A) [Fintype A] [DecidableEq A]

/-- Lemma 2(2): the group `Q / π(Σ S_a)` is finite. -/
theorem finite_D [Group.FG T] [Module.Finite (MonoidAlgebra ℤ T) S] {n : ℕ} (hn : 0 < n) (hS : ∀ x : S, n • x = 0) :
    Finite (D.Q ⧸ Submodule.map D.pi (⨆ a, D.Sa a)) := by
  obtain ⟨u⟩ := D.exists_trans
  let N := Submodule.map D.pi (⨆ a, D.Sa a)
  let f : ∀ a, S →ₗ[MonoidAlgebra ℤ T] (D.Q ⧸ N) := fun a =>
    N.mkQ ∘ₗ LinearMap.single (MonoidAlgebra ℤ T) (fun a => S ⧸ D.K a) a ∘ₗ (D.K a).mkQ
  have hf : ∀ a x, f a x = N.mkQ (Pi.single a ((D.K a).mkQ x) : D.Q) := fun a x => rfl
  have hfin : ∀ a, Finite (LinearMap.range (f a)) := by
    intro a
    refine finite_of_prod (D.Ta a) (Finset.univ.erase a) (u.g a) ?_ hn ?_ ?_ ?_
    · intro b hb v
      exact D.exists_pow a _ (u.tv a b (Finset.ne_of_mem_erase hb)) v
    · rintro ⟨_, x, rfl⟩
      refine Subtype.ext ?_
      change n • f a x = 0
      rw [← map_nsmul, hS, map_zero]
    · rintro h hh ⟨_, x, rfl⟩
      refine Subtype.ext ?_
      change tr h • f a x = f a x
      rw [← map_smul, ← sub_eq_zero, ← map_sub, hf, (Submodule.mkQ_apply _ _).trans ((Submodule.Quotient.mk_eq_zero _).mpr (D.sub_mem_K a h hh x)),
        Pi.single_zero, map_zero]
    · rintro ⟨_, x, rfl⟩
      refine Subtype.ext ?_
      change u.alpha a • f a x = 0
      have h1 : (Pi.single a ((D.K a).mkQ (u.alpha a • x)) : D.Q) = D.pi (u.alpha a • x) := by
        funext b
        by_cases hb : b = a
        · subst hb; rw [Pi.single_eq_same, pi_apply]
        · rw [Pi.single_eq_of_ne hb, pi_apply, Submodule.mkQ_apply, eq_comm, Submodule.Quotient.mk_eq_zero]
          exact (D.mem_Sa_iff a _).mp (alpha_smul_mem u a x) b hb
      rw [← map_smul, hf, h1, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
      exact ⟨_, Submodule.mem_iSup_of_mem a (alpha_smul_mem u a x), rfl⟩
  refine Finite.of_surjective (fun d : ∀ a, LinearMap.range (f a) => ∑ a, (d a : D.Q ⧸ N)) ?_
  intro z
  obtain ⟨q, rfl⟩ := N.mkQ_surjective z
  choose x hx using fun a => (D.K a).mkQ_surjective (q a)
  refine ⟨fun a => ⟨f a (x a), x a, rfl⟩, ?_⟩
  change ∑ a, f a (x a) = _
  conv_rhs => rw [← Finset.univ_sum_single q, map_sum]
  exact Finset.sum_congr rfl fun a _ => by rw [hf, hx]

theorem finite_C (h : Finite (D.Q ⧸ Submodule.map D.pi (⨆ a, D.Sa a))) : Finite D.C := by
  have hle : Submodule.map D.pi (⨆ a, D.Sa a) ≤ LinearMap.range D.pi := LinearMap.map_le_range
  refine Finite.of_surjective (Submodule.factor hle) (Submodule.factor_surjective hle)

theorem finite_W (h : Finite (D.Q ⧸ Submodule.map D.pi (⨆ a, D.Sa a))) : Finite D.W := by
  let f : D.W →ₗ[MonoidAlgebra ℤ T] D.Q ⧸ Submodule.map D.pi (⨆ a, D.Sa a) :=
    Submodule.mapQ _ _ D.pi (Submodule.le_comap_map _ _)
  refine Finite.of_injective f ?_
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro w hw
  obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ w
  change Submodule.mkQ _ (D.pi x) = 0 at hw
  rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at hw ⊢
  obtain ⟨y, hy, hyx⟩ := hw
  rwa [D.pi_injective hyx] at hy

/-- some positive power of a translation acts trivially on a finite module -/
theorem exists_pow_trivial (t : T) (M : Type*) [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M] [Finite M] :
    ∃ j : ℕ, 0 < j ∧ ∀ x : M, tr (t ^ j) • x = x := by
  let _ : MulAction T M := MulAction.compHom M (MonoidAlgebra.of ℤ T)
  have h := isOfFinOrder_iff_pow_eq_one.mp (isOfFinOrder_of_finite (MulAction.toPermHom T M t))
  obtain ⟨j, hj, h⟩ := h
  refine ⟨j, hj, fun x => ?_⟩
  rw [← map_pow] at h
  exact Equiv.congr_fun h x

namespace Duality

variable {D} {G : Type*} [AddCommGroup G]

/-- the same pairing for a power of `t` -/
def pow {t : T} (B : Duality D G t) (j : ℕ) (hj : 0 < j) : Duality D G (t ^ j) where
  β := B.β
  inv := B.inv
  loc x := by
    have := (B.loc x).zpow (j := (j : ℤ)) (by exact_mod_cast hj.ne')
    rwa [zpow_natCast] at this
  inj := B.inj
  surj φ hφ := B.surj φ (hφ.of_pow hj)
  tv a := D.tv_pow a t (B.tv a) j hj

/-- Step 1 of Theorem 5: a character of `C` for every sector; it is trivial exactly for the elements of `Σ S_a` -/
theorem exists_char_C {τ : T} (B : Duality D G τ) (hC : ∀ z : D.C, tr τ • z = z) :
    ∃ F : S → (D.C →+ G), ∀ x y, F x = F y → x - y ∈ ⨆ a, D.Sa a := by
  obtain ⟨c, hc, hc'⟩ := exists_connect (τ := τ) D.pi D.pi_injective (fun q => by
    rw [← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply, map_sub, map_smul, hC, sub_self])
  let f : S → (D.Q →+ G) := fun x => AddMonoidHom.mk' (fun q => trace τ (B.β x) (c q)) (fun q q' => by
    rw [map_add, trace_add (B.loc x)])
  have hf : ∀ x, ∀ q ∈ (LinearMap.range D.pi).toAddSubgroup, f x q = 0 := by
    rintro x _ ⟨s, rfl⟩
    change trace τ (B.β x) (c (D.pi s)) = 0
    rw [hc']; exact trace_sub_eq_zero (B.loc x) s
  refine ⟨fun x => QuotientAddGroup.lift (LinearMap.range D.pi).toAddSubgroup (f x) (hf x), fun x y hxy => ?_⟩
  refine (B.step1 c hc hc' (x - y)).mp fun q => ?_
  have h1 : trace τ (B.β x) (c q) = trace τ (B.β y) (c q) := DFunLike.congr_fun hxy ((LinearMap.range D.pi).mkQ q)
  have h2 := trace_add_left (B.loc (x - y)) (B.loc y) (c q)
  rw [← map_add, sub_add_cancel, h1] at h2
  exact (right_eq_add.mp h2)

/-- Step 2 of Theorem 5: an injective homomorphism from `C` to the characters of `W₁`, given by formula (4.3) -/
theorem exists_char_W {τ : T} (B : Duality D G τ) (hW : ∀ w : D.W, tr τ • w = w) :
    ∃ F : D.C →+ (D.W →+ G), Function.Injective F ∧ ∀ (x : A → S) (s : S) (p : ∀ a, D.Sa a), ∑ a, (p a : S) = tr τ • s - s →
      F ((LinearMap.range D.pi).mkQ fun a => (D.K a).mkQ (x a)) ((⨆ a, D.Sa a).mkQ s) = ∑ a, trace τ (B.β (x a)) (p a : S) := by
  obtain ⟨c, hc, hc'⟩ := exists_connect (τ := τ) D.sum D.sum_injective (fun s => by
    rw [range_sum, ← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply, map_sub, map_smul, hW, sub_self])
  let f : D.Q → (S →+ G) := fun q => AddMonoidHom.mk' (fun s => trace τ (B.lam q) (c s)) (fun s s' => by
    rw [map_add, trace_add (B.lam_local q)])
  have hf : ∀ q, ∀ s ∈ (⨆ a, D.Sa a).toAddSubgroup, f q s = 0 := by
    intro q s hs
    have hs' : s ∈ LinearMap.range D.sum := by rw [range_sum]; exact hs
    obtain ⟨p, rfl⟩ := hs'
    change trace τ (B.lam q) (c (D.sum p)) = 0
    rw [hc']; exact trace_sub_eq_zero (B.lam_local q) p
  let F₀ : D.Q →+ (D.W →+ G) := AddMonoidHom.mk' (fun q => QuotientAddGroup.lift (⨆ a, D.Sa a).toAddSubgroup (f q) (hf q)) (fun q q' => by
    ext w
    obtain ⟨s, rfl⟩ := Submodule.mkQ_surjective _ w
    change trace τ (B.lam (q + q')) (c s) = trace τ (B.lam q) (c s) + trace τ (B.lam q') (c s)
    rw [map_add, trace_add_left (B.lam_local q) (B.lam_local q')])
  have hF₀ : ∀ q, F₀ q = 0 ↔ q ∈ LinearMap.range D.pi := by
    intro q
    rw [← B.step2 c hc hc' q]
    constructor
    · intro h s
      exact DFunLike.congr_fun h ((⨆ a, D.Sa a).mkQ s)
    · intro h
      ext w
      obtain ⟨s, rfl⟩ := Submodule.mkQ_surjective _ w
      exact h s
  let F : D.C →+ (D.W →+ G) := QuotientAddGroup.lift (LinearMap.range D.pi).toAddSubgroup F₀ (fun q hq => (hF₀ q).mpr hq)
  refine ⟨F, (injective_iff_map_eq_zero F).mpr ?_, fun x s p hp => ?_⟩
  · intro z hz
    obtain ⟨q, rfl⟩ := Submodule.mkQ_surjective _ z
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact (hF₀ q).mp hz
  · have h1 : c s = p := D.sum_injective (by rw [hc, sum_apply, hp])
    change trace τ (B.lam fun a => (D.K a).mkQ (x a)) (c s) = _
    rw [h1]
    unfold trace
    rw [← finsum_sum_comm _ _ fun a _ => B.loc (x a) (p a : S)]
    exact finsum_congr fun k => by rw [lam_apply]; rfl

end Duality

/-- **Theorem 5** in terms of `CoreData`. -/
theorem core [Group.FG T] [Module.Finite (MonoidAlgebra ℤ T) S] {n : ℕ} (hn : 0 < n) (hS : ∀ x : S, n • x = 0) {t : T} (B : Duality D QZ t) :
    Finite D.C ∧ Finite D.W ∧ Nonempty (D.C ≃+ (D.W →+ QZ)) ∧ Nonempty (D.C ≃+ D.W) := by
  have hD := D.finite_D hn hS
  have hC := D.finite_C hD
  have hW := D.finite_W hD
  obtain ⟨j, hj, h⟩ := exists_pow_trivial t (D.C × D.W)
  let B' := B.pow j hj
  obtain ⟨F₁, hF₁⟩ := B'.exists_char_C (fun z => congrArg Prod.fst (h (z, 0)))
  obtain ⟨F₂, hF₂, _⟩ := B'.exists_char_W (fun w => congrArg Prod.snd (h (0, w)))
  obtain ⟨eC⟩ := dual_equiv D.C
  obtain ⟨eW⟩ := dual_equiv D.W
  have hfin : Finite (D.C →+ QZ) := Finite.of_equiv _ eC.symm.toEquiv
  have hfin' : Finite (D.W →+ QZ) := Finite.of_equiv _ eW.symm.toEquiv
  have h1 : Nat.card D.W ≤ Nat.card D.C := by
    rw [← Nat.card_congr eC.toEquiv]
    refine Nat.card_le_card_of_injective (fun w : D.W => F₁ w.out) fun w w' hww => ?_
    have h2 := hF₁ _ _ hww
    rw [← Submodule.Quotient.mk_eq_zero, Submodule.Quotient.mk_sub, sub_eq_zero] at h2
    rwa [show (Submodule.Quotient.mk w.out : D.W) = w from Quotient.out_eq' w, show (Submodule.Quotient.mk w'.out : D.W) = w' from Quotient.out_eq' w'] at h2
  have h3 : Function.Bijective F₂ := hF₂.bijective_of_nat_card_le (by rw [Nat.card_congr eW.toEquiv]; exact h1)
  let e := AddEquiv.ofBijective F₂ h3
  exact ⟨hC, hW, ⟨e⟩, ⟨e.trans eW⟩⟩

/-- **Formula (4.3)**: if `t ^ j` acts trivially on `W₁`, an isomorphism `C ≅ Hom(W₁, ℚ/ℤ)` maps the class of `(π_a(x_a))_a` to the character
`s ↦ Σ_a Σ_k β(x_a, t^{jk} p_a)`, where `(t ^ j - 1) s = Σ_a p_a` with `p_a ∈ S_a`. -/
theorem core_formula [Group.FG T] [Module.Finite (MonoidAlgebra ℤ T) S] {n : ℕ} (hn : 0 < n) (hS : ∀ x : S, n • x = 0) {t : T} (B : Duality D QZ t)
    {j : ℕ} (hj : 0 < j) (hW : ∀ w : D.W, tr (t ^ j) • w = w) :
    ∃ e : D.C ≃+ (D.W →+ QZ), ∀ (x : A → S) (s : S) (p : ∀ a, D.Sa a), ∑ a, (p a : S) = tr (t ^ j) • s - s →
      e ((LinearMap.range D.pi).mkQ fun a => (D.K a).mkQ (x a)) ((⨆ a, D.Sa a).mkQ s) = ∑ a, trace (t ^ j) (B.β (x a)) (p a : S) := by
  obtain ⟨_, _, ⟨e₀⟩, _⟩ := D.core hn hS B
  obtain ⟨F, hF, h⟩ := (B.pow j hj).exists_char_W hW
  have : Finite (D.W →+ QZ) := Finite.of_equiv _ e₀.toEquiv
  exact ⟨AddEquiv.ofBijective F (hF.bijective_of_nat_card_le (le_of_eq (Nat.card_congr e₀.toEquiv).symm)), h⟩

end CoreData

end PC4933
