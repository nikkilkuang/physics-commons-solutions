import XcubeSectors

/-!
# The X-cube model, part 6: the X-cube complex is a nondegenerate braided fusion complex

`0 → (stabilizer patterns) → (Pauli operators) → (syndromes) → 0`, in the degrees `1, 0, -1`, with the braiding given by the commutation form.
-/

open Module PC4933 CategoryTheory

noncomputable section

set_option linter.unusedSectionVars false

namespace XC

open R11.Ex (T3 X L sh aug SV VX ιX JX)

variable (n : ℕ) [NeZero n] {E : Type} [AddCommGroup E] (c : Coeff E)

/-! ### `D(R_n) ≅ R_n` -/

/-- `ℤ_n ⊂ E`, applied to the values -/
def lfE : Lat T3 (ZMod n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 E := PauliCode.vmap (c.ι.comp (frac n))

theorem lfE_apply (f : Lat T3 (ZMod n)) (h : T3) : lfE n c f h = c.ι (frac n (f h)) := rfl

theorem ι_injective : Function.Injective c.ι := fun x y h => by rw [← c.ρ_ι x, h, c.ρ_ι]

theorem lfE_injective : Function.Injective (lfE n c) := fun f g h => Lat.ext fun k => frac_injective n (ι_injective c (by rw [← lfE_apply, h, lfE_apply]))

theorem dmod_ext {f g : DMod E T3 (Lat T3 (ZMod n))} (h : f (δ n) = g (δ n)) : f = g := LinearMap.ext fun x => by
  obtain ⟨r, rfl⟩ := exists_smul_δ n x
  rw [LinearMap.map_smulₛₗ, LinearMap.map_smulₛₗ, h]

/-- the functional `x ↦ x̄ a / n` -/
def cl₀ (a : Lat T3 (ZMod n)) : DMod E T3 (Lat T3 (ZMod n)) := DMod.push c.ι (toD (pairF n a))

theorem cl₀_δ (a : Lat T3 (ZMod n)) : cl₀ n c a (δ n) = lfE n c a := Lat.ext fun h => by
  unfold cl₀; rw [DMod.push_apply, lfE_apply]; congr 1
  exact DFunLike.congr_fun (gf_pairF n a) h

/-- `a ↦ (x ↦ x̄ a / n)` -/
def cl : Lat T3 (ZMod n) →ₗ[MonoidAlgebra ℤ T3] DMod E T3 (Lat T3 (ZMod n)) where
  toFun := cl₀ n c
  map_add' a b := dmod_ext n (by rw [LinearMap.add_apply, cl₀_δ, cl₀_δ, cl₀_δ, map_add])
  map_smul' r a := dmod_ext n (by rw [RingHom.id_apply, LinearMap.smul_apply, cl₀_δ, cl₀_δ, map_smul])

theorem cl_δ (a : Lat T3 (ZMod n)) : cl n c a (δ n) = lfE n c a := cl₀_δ n c a

theorem cl_injective : Function.Injective (cl n c) := fun a b h => lfE_injective n c (by rw [← cl_δ, h, cl_δ])

theorem exists_of_torsion (u : E) (hu : n • u = 0) : ∃ v : ZMod n, c.ι (frac n v) = u := by
  obtain ⟨d, hd⟩ := c.exists_div n (NeZero.pos n)
  have h1 : u = c.ι (c.ρ u) := by rw [← sub_eq_zero, ← hd, ← map_nsmul, hu, map_zero]
  obtain ⟨v, hv⟩ := exists_frac n (c.ρ u) (by rw [← map_nsmul, hu, map_zero])
  exact ⟨v, by rw [hv, ← h1]⟩

theorem cl_surjective : Function.Surjective (cl n c) := by
  intro f
  have h0 : n • δ n = 0 := Lat.ext fun h => by
    change n • (δ n h) = 0
    rw [nsmul_eq_mul, ZMod.natCast_self, zero_mul]
  have h1 : ∀ h, ∃ v : ZMod n, c.ι (frac n v) = f (δ n) h := fun h => exists_of_torsion n c _ (by
    change (n • f (δ n)) h = 0
    rw [← map_nsmul, h0, map_zero]; rfl)
  choose v hv using h1
  refine ⟨(Finsupp.ofSupportFinite v ((f (δ n)).finite_support.subset fun h hh h2 => hh ?_) : T3 →₀ ZMod n), dmod_ext n ?_⟩
  · exact frac_injective n (ι_injective c (by rw [hv, map_zero, map_zero]; exact h2))
  · exact (cl_δ n c _).trans (Lat.ext fun h => hv h)

theorem cl_D (k : Fin 3) (a y : Lat T3 (ZMod n)) : cl n c a (D k • y) = -(tr (X k)⁻¹ • D k • cl n c a y) := by
  rw [LinearMap.map_smulₛₗ, conj_D]

theorem cl_tr (g : T3) (a y : Lat T3 (ZMod n)) : cl n c a (tr g • y) = tr g⁻¹ • cl n c a y := by
  rw [LinearMap.map_smulₛₗ, conj_tr]

/-! ### the complex -/

/-- patterns of cube terms and vertex terms -/
abbrev Gen : Type := Lat T3 (ZMod n) × Lat T3 (ZMod n) × Lat T3 (ZMod n)

/-- the stabilizer with a given pattern -/
def d₁ : Gen n →ₗ[MonoidAlgebra ℤ T3] Lat T3 (Cell n) := (stabilizers n).subtype ∘ₗ genL n

/-- the syndromes of an operator -/
def d₀ : Lat T3 (Cell n) →ₗ[MonoidAlgebra ℤ T3] Gen n := (Ecr n).prod ((-(Mcr n 2)).prod (Mcr n 1))

theorem d₁_apply (x : Gen n) : d₁ n x = gen n x.1 x.2.1 x.2.2 := rfl
theorem d₀_apply (q : Lat T3 (Cell n)) : d₀ n q = (Ecr n q, -(Mcr n 2 q), Mcr n 1 q) := rfl

theorem d₀_d₁ (x : Gen n) : d₀ n (d₁ n x) = 0 := by
  obtain ⟨h1, h2⟩ := syndromes_of_mem n (gen_mem n x.1 x.2.1 x.2.2)
  rw [d₁_apply, d₀_apply, h1, h2, h2, neg_zero]; rfl

theorem d₁_injective : Function.Injective (d₁ n) := Subtype.val_injective.comp (genL_bijective n).1

theorem Mcr_sum (q : Lat T3 (Cell n)) : Mcr n 0 q + Mcr n 1 q + Mcr n 2 q = 0 := by
  rw [Mcr_apply, Mcr_apply, Mcr_apply]
  change (D 1 • cmp n (1, 0) q - D 2 • cmp n (2, 0) q) + (D 2 • cmp n (2, 0) q - D 0 • cmp n (0, 0) q) + (D 0 • cmp n (0, 0) q - D 1 • cmp n (1, 0) q) = 0
  abel

theorem exact₀ (q : Lat T3 (Cell n)) (h : d₀ n q = 0) : ∃ x, d₁ n x = q := by
  have h1 : Ecr n q = 0 := congrArg Prod.fst h
  have h2 : Mcr n 2 q = 0 := neg_eq_zero.mp (congrArg (fun x => x.2.1) h)
  have h3 : Mcr n 1 q = 0 := congrArg (fun x => x.2.2) h
  have h4 : Mcr n 0 q = 0 := by have := Mcr_sum n q; rw [h2, h3, add_zero, add_zero] at this; exact this
  obtain ⟨s, r₁, r₂, rfl⟩ := exists_gen n h1 (fun k => by fin_cases k; exacts [h4, h3, h2])
  exact ⟨(s, r₁, r₂), rfl⟩

/-- the terms -/
def CX : ℤ → ModuleCat (MonoidAlgebra ℤ T3)
  | Int.ofNat 0 => ModuleCat.of _ (Lat T3 (Cell n))
  | Int.ofNat 1 => ModuleCat.of _ (Gen n)
  | Int.ofNat (_ + 2) => ModuleCat.of _ PUnit
  | Int.negSucc 0 => ModuleCat.of _ (Gen n)
  | Int.negSucc (_ + 1) => ModuleCat.of _ PUnit

/-- the differentials -/
def dX : ∀ i : ℤ, CX n (i + 1) ⟶ CX n i
  | Int.ofNat 0 => ModuleCat.ofHom (d₁ n)
  | Int.ofNat (_ + 1) => 0
  | Int.negSucc 0 => ModuleCat.ofHom (d₀ n)
  | Int.negSucc (_ + 1) => 0

theorem dX_dX : ∀ i : ℤ, dX n (i + 1) ≫ dX n i = 0
  | Int.ofNat 0 => Limits.zero_comp
  | Int.ofNat (_ + 1) => Limits.comp_zero
  | Int.negSucc 0 => ModuleCat.hom_ext (LinearMap.ext fun x => d₀_d₁ n x)
  | Int.negSucc (_ + 1) => Limits.comp_zero

/-- **The X-cube complex.** -/
def cplx : Cplx T3 := ChainComplex.of (CX n) (dX n) (dX_dX n)

theorem subsingleton_CX (i : ℤ) (h0 : i ≠ 0) (h1 : i ≠ 1) (h2 : i ≠ -1) : Subsingleton ((cplx n).X i) := by
  match i with
  | Int.ofNat 0 => exact absurd rfl h0
  | Int.ofNat 1 => exact absurd rfl h1
  | Int.ofNat (k + 2) => exact inferInstanceAs (Subsingleton PUnit)
  | Int.negSucc 0 => exact absurd rfl h2
  | Int.negSucc (k + 1) => exact inferInstanceAs (Subsingleton PUnit)

theorem cplx_d (i : ℤ) : (cplx n).d (i + 1) i = dX n i := ChainComplex.of_d (CX n) (dX n) i

theorem cplx_d₁ (x : Gen n) : ((cplx n).d 1 0).hom x = d₁ n x := by
  have h : (cplx n).d 1 0 = dX n 0 := cplx_d n 0
  rw [h]; rfl

theorem cplx_d₀ (q : Lat T3 (Cell n)) : ((cplx n).d 0 (-1)).hom q = d₀ n q := by
  have h : (cplx n).d 0 (-1) = dX n (-1) := cplx_d n (-1)
  rw [h]; rfl

/-! ### the braiding -/

/-- the pairing of stabilizer patterns with syndromes -/
def lam₁ : Gen n →ₗ[MonoidAlgebra ℤ T3] DMod E T3 (Gen n) :=
  -(DMod.map (LinearMap.fst _ _ _) ∘ₗ cl n c ∘ₗ LinearMap.fst _ _ _ +
    DMod.map (LinearMap.fst (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n)) ∘ₗ LinearMap.snd _ _ _) ∘ₗ cl n c ∘ₗ LinearMap.fst _ _ _ ∘ₗ LinearMap.snd _ _ _ +
    DMod.map (LinearMap.snd (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n)) ∘ₗ LinearMap.snd _ _ _) ∘ₗ cl n c ∘ₗ LinearMap.snd _ _ _ ∘ₗ LinearMap.snd _ _ _)

theorem lam₁_apply (x y : Gen n) : lam₁ n c x y = -(cl n c x.1 y.1 + cl n c x.2.1 y.2.1 + cl n c x.2.2 y.2.2) := rfl

/-- the commutation form -/
def lam₀ : Lat T3 (Cell n) →ₗ[MonoidAlgebra ℤ T3] DMod E T3 (Lat T3 (Cell n)) :=
  ∑ μ : Fin 3, (DMod.map (cmp n (μ, 0)) ∘ₗ cl n c ∘ₗ cmp n (μ, 1) - DMod.map (cmp n (μ, 1)) ∘ₗ cl n c ∘ₗ cmp n (μ, 0))

theorem lam₀_apply (p q : Lat T3 (Cell n)) : lam₀ n c p q = ∑ μ : Fin 3, (cl n c (cmp n (μ, 1) p) (cmp n (μ, 0) q) - cl n c (cmp n (μ, 0) p) (cmp n (μ, 1) q)) := by
  unfold lam₀
  rw [LinearMap.sum_apply, LinearMap.sum_apply]
  exact Finset.sum_congr rfl fun μ _ => rfl

theorem cmp_d₁_X (x : Gen n) (μ : Fin 3) : cmp n (μ, 0) (d₁ n x) = (![D 1 • D 2 • x.1, D 2 • D 0 • x.1, D 0 • D 1 • x.1] : Fin 3 → Lat T3 (ZMod n)) μ := by
  rw [d₁_apply]; unfold gen; rw [cmp_op_X]
theorem cmp_d₁_Z (x : Gen n) (μ : Fin 3) : cmp n (μ, 1) (d₁ n x) =
    (![tr (X 0)⁻¹ • D 0 • (-(x.2.1 + x.2.2)), tr (X 1)⁻¹ • D 1 • x.2.1, tr (X 2)⁻¹ • D 2 • x.2.2] : Fin 3 → Lat T3 (ZMod n)) μ := by
  rw [d₁_apply]; unfold gen; rw [cmp_op_Z]

theorem hX (k : Fin 3) : (tr (X k)⁻¹ * tr (X k) : MonoidAlgebra ℤ T3) = 1 := by rw [← map_mul, inv_mul_cancel, map_one]

theorem cl_DD (i j : Fin 3) (a y : Lat T3 (ZMod n)) : cl n c a (D i • D j • tr (X i)⁻¹ • tr (X j)⁻¹ • y) = D i • D j • cl n c a y := by
  rw [cl_D, cl_D, cl_tr, cl_tr, inv_inv, inv_inv, smul_neg, smul_neg, neg_neg]
  simp only [smul_smul]; congr 1
  linear_combination (D i * D j * (tr (X j)⁻¹ * tr (X j)) : MonoidAlgebra ℤ T3) * hX i + (D i * D j : MonoidAlgebra ℤ T3) * hX j

theorem square₁ (x : Gen n) (q : Lat T3 (Cell n)) : lam₁ n c x (d₀ n q) = lam₀ n c (d₁ n x) q := by
  rw [lam₁_apply, lam₀_apply, Fin.sum_univ_three, d₀_apply]
  simp only [cmp_d₁_X, cmp_d₁_Z]
  change -(cl n c x.1 (Ecr n q) + cl n c x.2.1 (-(D 0 • cmp n (0, 0) q - D 1 • cmp n (1, 0) q)) + cl n c x.2.2 (D 2 • cmp n (2, 0) q - D 0 • cmp n (0, 0) q)) =
    (cl n c (tr (X 0)⁻¹ • D 0 • (-(x.2.1 + x.2.2))) (cmp n (0, 0) q) - cl n c (D 1 • D 2 • x.1) (cmp n (0, 1) q)) +
    (cl n c (tr (X 1)⁻¹ • D 1 • x.2.1) (cmp n (1, 0) q) - cl n c (D 2 • D 0 • x.1) (cmp n (1, 1) q)) +
    (cl n c (tr (X 2)⁻¹ • D 2 • x.2.2) (cmp n (2, 0) q) - cl n c (D 0 • D 1 • x.1) (cmp n (2, 1) q))
  have hE : cl n c x.1 (Ecr n q) = D 1 • D 2 • cl n c x.1 (cmp n (0, 1) q) + D 2 • D 0 • cl n c x.1 (cmp n (1, 1) q) + D 0 • D 1 • cl n c x.1 (cmp n (2, 1) q) := by
    rw [Ecr_apply, map_add, map_add, cl_DD, cl_DD, cl_DD]
  rw [hE]
  simp only [map_add, map_sub, map_neg, map_smul, LinearMap.add_apply, LinearMap.neg_apply, LinearMap.smul_apply, cl_D, smul_add, smul_neg]
  abel

theorem square₀ (p : Lat T3 (Cell n)) (x : Gen n) : lam₁ n c (d₀ n p) x = -(lam₀ n c p (d₁ n x)) := by
  rw [lam₁_apply, lam₀_apply, Fin.sum_univ_three, d₀_apply]
  simp only [cmp_d₁_X, cmp_d₁_Z]
  change -(cl n c (Ecr n p) x.1 + cl n c (-(D 0 • cmp n (0, 0) p - D 1 • cmp n (1, 0) p)) x.2.1 + cl n c (D 2 • cmp n (2, 0) p - D 0 • cmp n (0, 0) p) x.2.2) =
    -((cl n c (cmp n (0, 1) p) (D 1 • D 2 • x.1) - cl n c (cmp n (0, 0) p) (tr (X 0)⁻¹ • D 0 • (-(x.2.1 + x.2.2)))) +
    (cl n c (cmp n (1, 1) p) (D 2 • D 0 • x.1) - cl n c (cmp n (1, 0) p) (tr (X 1)⁻¹ • D 1 • x.2.1)) +
    (cl n c (cmp n (2, 1) p) (D 0 • D 1 • x.1) - cl n c (cmp n (2, 0) p) (tr (X 2)⁻¹ • D 2 • x.2.2)))
  have e1 : ∀ (k : Fin 3) (a y : Lat T3 (ZMod n)), cl n c a (tr (X k)⁻¹ • D k • y) = -(D k • cl n c a y) := fun k a y => by
    rw [cl_tr, inv_inv, cl_D, smul_neg]
    simp only [smul_smul]; congr 2
    linear_combination (D k : MonoidAlgebra ℤ T3) * hX k
  have e2 : ∀ (i j : Fin 3) (a y : Lat T3 (ZMod n)), cl n c a (D i • D j • y) = D i • D j • tr (X i)⁻¹ • tr (X j)⁻¹ • cl n c a y := fun i j a y => by
    rw [cl_D, cl_D, smul_neg, smul_neg, neg_neg]
    simp only [smul_smul]; congr 1; ring
  rw [Ecr_apply]
  simp only [map_add, map_sub, map_neg, map_smul, LinearMap.add_apply, LinearMap.sub_apply, LinearMap.neg_apply, LinearMap.smul_apply, e1, e2, smul_add, smul_neg]
  abel

theorem lam₁_bijective : Function.Bijective (lam₁ n c) := by
  constructor
  · refine (injective_iff_map_eq_zero _).mpr fun x h => ?_
    have h0 : ∀ y, lam₁ n c x y = 0 := fun y => by rw [h]; rfl
    have h1 : cl n c x.1 = 0 := LinearMap.ext fun y => by
      have := h0 (y, 0, 0)
      rw [lam₁_apply, map_zero, map_zero, add_zero, add_zero, neg_eq_zero] at this; exact this
    have h2 : cl n c x.2.1 = 0 := LinearMap.ext fun y => by
      have := h0 (0, y, 0)
      rw [lam₁_apply, map_zero, map_zero, add_zero, zero_add, neg_eq_zero] at this; exact this
    have h3 : cl n c x.2.2 = 0 := LinearMap.ext fun y => by
      have := h0 (0, 0, y)
      rw [lam₁_apply, map_zero, map_zero, zero_add, zero_add, neg_eq_zero] at this; exact this
    have hc : ∀ a, cl n c a = 0 → a = 0 := fun a ha => cl_injective n c (by rw [ha, map_zero])
    exact Prod.ext (hc _ h1) (Prod.ext (hc _ h2) (hc _ h3))
  · intro f
    obtain ⟨a, ha⟩ := cl_surjective n c (f.comp (LinearMap.inl (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n) × Lat T3 (ZMod n))))
    obtain ⟨b, hb⟩ := cl_surjective n c (f.comp (LinearMap.inr (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n) × Lat T3 (ZMod n)) ∘ₗ
      LinearMap.inl (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n))))
    obtain ⟨d, hd⟩ := cl_surjective n c (f.comp (LinearMap.inr (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n) × Lat T3 (ZMod n)) ∘ₗ
      LinearMap.inr (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n))))
    refine ⟨-(a, b, d), LinearMap.ext fun y => ?_⟩
    rw [map_neg, LinearMap.neg_apply, lam₁_apply, neg_neg]
    change cl n c a y.1 + cl n c b y.2.1 + cl n c d y.2.2 = f y
    rw [ha, hb, hd]
    change f (y.1, 0) + f (0, y.2.1, 0) + f (0, 0, y.2.2) = f y
    rw [← map_add, ← map_add]; congr 1
    refine Prod.ext ?_ (Prod.ext ?_ ?_)
    · change y.1 + 0 + 0 = y.1; rw [add_zero, add_zero]
    · change (0 : Lat T3 (ZMod n)) + y.2.1 + 0 = y.2.1; rw [add_zero, zero_add]
    · change (0 : Lat T3 (ZMod n)) + 0 + y.2.2 = y.2.2; rw [add_zero, zero_add]

theorem op_cmp (q : Lat T3 (Cell n)) : op n (fun μ => cmp n (μ, 0) q) (fun μ => cmp n (μ, 1) q) = q := op_ext n fun _ => ⟨cmp_op_X n _ _ _, cmp_op_Z n _ _ _⟩

theorem lam₀_bijective : Function.Bijective (lam₀ n c) := by
  constructor
  · refine (injective_iff_map_eq_zero _).mpr fun p h => ?_
    have h0 : ∀ y, lam₀ n c p y = 0 := fun y => by rw [h]; rfl
    have hc : ∀ a, cl n c a = 0 → a = 0 := fun a ha => cl_injective n c (by rw [ha, map_zero])
    refine op_ext n fun μ => ⟨?_, ?_⟩
    · rw [map_zero]; refine hc _ (LinearMap.ext fun y => ?_)
      have h1 := h0 (ins n (μ, 1) y)
      rw [lam₀_apply, Finset.sum_eq_single μ, cmp_ins_same, cmp_ins_ne n (by simp), map_zero, zero_sub, neg_eq_zero] at h1
      · exact h1
      · intro κ _ hκ; rw [cmp_ins_ne n (by simp), cmp_ins_ne n (by simp [hκ]), map_zero, map_zero, sub_zero]
      · intro h; exact absurd (Finset.mem_univ _) h
    · rw [map_zero]; refine hc _ (LinearMap.ext fun y => ?_)
      have h1 := h0 (ins n (μ, 0) y)
      rw [lam₀_apply, Finset.sum_eq_single μ, cmp_ins_same, cmp_ins_ne n (by simp), map_zero, sub_zero] at h1
      · exact h1
      · intro κ _ hκ; rw [cmp_ins_ne n (by simp [hκ]), cmp_ins_ne n (by simp), map_zero, map_zero, sub_zero]
      · intro h; exact absurd (Finset.mem_univ _) h
  · intro f
    choose a ha using fun μ : Fin 3 => cl_surjective n c (f.comp (ins n (μ, 0)))
    choose b hb using fun μ : Fin 3 => cl_surjective n c (f.comp (ins n (μ, 1)))
    refine ⟨op n (-b) a, LinearMap.ext fun q => ?_⟩
    rw [lam₀_apply]
    have h1 : ∀ μ, cl n c (cmp n (μ, 1) (op n (-b) a)) (cmp n (μ, 0) q) - cl n c (cmp n (μ, 0) (op n (-b) a)) (cmp n (μ, 1) q) =
        f (ins n (μ, 0) (cmp n (μ, 0) q) + ins n (μ, 1) (cmp n (μ, 1) q)) := fun μ => by
      rw [cmp_op_X, cmp_op_Z, Pi.neg_apply, map_neg, LinearMap.neg_apply, sub_neg_eq_add, ha, hb, map_add]; rfl
    rw [Finset.sum_congr rfl fun μ _ => h1 μ, ← map_sum]
    exact congrArg f (op_cmp n q)

/-- the components of the braiding -/
def lamX : ∀ i : ℤ, (cplx n).X i ⟶ (dualComplex E (cplx n)).X i
  | Int.ofNat 0 => ModuleCat.ofHom (lam₀ n c)
  | Int.ofNat 1 => ModuleCat.ofHom (lam₁ n c)
  | Int.ofNat (_ + 2) => 0
  | Int.negSucc 0 => ModuleCat.ofHom (lam₁ n c)
  | Int.negSucc (_ + 1) => 0

theorem subsingleton_dual (i : ℤ) (h : Subsingleton ((cplx n).X (-i))) : Subsingleton ((dualComplex E (cplx n)).X i) :=
  ⟨fun f g => by
    change DMod E T3 ((cplx n).X (-i)) at f g
    exact LinearMap.ext fun x => by rw [Subsingleton.elim x 0, map_zero, map_zero]⟩

theorem lam_comm : ∀ i j : ℤ, j + 1 = i → lamX n c i ≫ (dualComplex E (cplx n)).d i j = (cplx n).d i j ≫ lamX n c j := by
  rintro _ j rfl
  by_cases h0 : j = 0
  · subst h0
    have key : ∀ x : Gen n, (1 - 1 : ℤ).negOnePow • DMod.map (E := E) (T := T3) ((cplx n).d (-0) (-1)).hom (lam₁ n c x) = lam₀ n c (((cplx n).d 1 0).hom x) := fun x => by
      have h1 : (1 - 1 : ℤ).negOnePow = 1 := by decide
      rw [h1, one_smul]
      refine LinearMap.ext fun q => ?_
      have e0 : ((cplx n).d 0 (-1)).hom q = d₀ n q := cplx_d₀ n q
      exact (congrArg (lam₁ n c x) e0).trans ((square₁ n c x q).trans (congrArg (fun z => lam₀ n c z q) (cplx_d₁ n x).symm))
    exact ModuleCat.hom_ext (LinearMap.ext fun x => key x)
  by_cases h1 : j = -1
  · subst h1
    have key : ∀ p : Lat T3 (Cell n), (0 - 1 : ℤ).negOnePow • DMod.map (E := E) (T := T3) ((cplx n).d (- -1) (-0)).hom (lam₀ n c p) = lam₁ n c (((cplx n).d 0 (-1)).hom p) := fun p => by
      have h1 : (0 - 1 : ℤ).negOnePow = -1 := by decide
      rw [h1, Units.neg_smul, one_smul]
      refine LinearMap.ext fun x => ?_
      have e1 : ((cplx n).d 1 0).hom x = d₁ n x := cplx_d₁ n x
      exact (congrArg (fun z => -(lam₀ n c p z)) e1).trans ((square₀ n c p x).symm.trans (congrArg (fun z => lam₁ n c z x) (cplx_d₀ n p).symm))
    exact ModuleCat.hom_ext (LinearMap.ext fun p => key p)
  by_cases h2 : j = -2
  · subst h2
    have := subsingleton_dual n (E := E) (-2) (by rw [neg_neg]; exact subsingleton_CX n 2 (by decide) (by decide) (by decide))
    exact ModuleCat.hom_ext (LinearMap.ext fun x => Subsingleton.elim _ _)
  · have := subsingleton_CX n (j + 1) (by omega) (by omega) (by omega)
    refine ModuleCat.hom_ext (LinearMap.ext fun x => ?_)
    rw [Subsingleton.elim x 0, map_zero, map_zero]

/-- **The braiding of the X-cube complex.** -/
def lam : cplx n ⟶ dualComplex E (cplx n) where
  f := lamX n c
  comm' i j h := lam_comm n c i j h

end XC
