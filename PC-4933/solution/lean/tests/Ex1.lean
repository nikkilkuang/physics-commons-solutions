import PC4933.Check
/-! Non-vacuity of the definitions of the package: generic lemmas -/
open PC4933 Module
noncomputable section
namespace Ex

/-- the translation group -/
abbrev T := Multiplicative (Fin 3 → ℤ)
/-- coordinates of a translation -/
def cd (k : Fin 3) (g : T) : ℤ := Multiplicative.toAdd g k
theorem cd_mul (k) (g h : T) : cd k (g * h) = cd k g + cd k h := rfl
theorem cd_inv (k) (g : T) : cd k g⁻¹ = - cd k g := rfl
theorem cd_one (k) : cd k (1 : T) = 0 := rfl
theorem cd_pow (k) (g : T) (n : ℕ) : cd k (g ^ n) = n * cd k g := by
  change (n • Multiplicative.toAdd g) k = _
  rw [Pi.smul_apply, nsmul_eq_mul]; rfl
theorem cd_zpow (k) (g : T) (n : ℤ) : cd k (g ^ n) = n * cd k g := by
  change (n • Multiplicative.toAdd g) k = _
  rw [Pi.smul_apply, zsmul_eq_mul]; rfl
theorem T_ext {g h : T} (h0 : cd 0 g = cd 0 h) (h1 : cd 1 g = cd 1 h) (h2 : cd 2 g = cd 2 h) : g = h := by
  apply Multiplicative.toAdd.injective
  funext k; fin_cases k
  · exact h0
  · exact h1
  · exact h2
/-- a translation with given coordinates -/
def tl (i j k : ℤ) : T := Multiplicative.ofAdd ![i, j, k]
@[simp] theorem cd0_tl (i j k : ℤ) : cd 0 (tl i j k) = i := rfl
@[simp] theorem cd1_tl (i j k : ℤ) : cd 1 (tl i j k) = j := rfl
@[simp] theorem cd2_tl (i j k : ℤ) : cd 2 (tl i j k) = k := rfl

def bT : Basis (Fin 3) ℤ (Additive T) := (Pi.basisFun ℤ (Fin 3)).map (AddEquiv.additiveMultiplicative (Fin 3 → ℤ)).symm.toIntLinearEquiv

/-- the standard embedding `ℤ³ → ℝ³` -/
def etaT : Additive T →+ (Fin 3 → ℝ) := AddMonoidHom.mk' (fun g k => (cd k g.toMul : ℝ)) (fun g h => by
  funext k; change ((cd k (g.toMul * h.toMul) : ℤ) : ℝ) = _; rw [cd_mul]; push_cast; rfl)

theorem etaT_basis : LinearIndependent ℝ (etaT ∘ bT) := by
  have h : (etaT ∘ bT) = (Pi.basisFun ℝ (Fin 3) : Fin 3 → (Fin 3 → ℝ)) := by
    funext i k
    change ((((Pi.basisFun ℤ (Fin 3)) i k : ℤ)) : ℝ) = _
    rw [Pi.basisFun_apply, Pi.basisFun_apply, Pi.single_apply, Pi.single_apply]
    split_ifs <;> simp
  rw [h]; exact (Pi.basisFun ℝ (Fin 3)).linearIndependent

/-- finitely supported functions that are invariant under a map without periodic points are zero -/
theorem periodic_zero {X A : Type*} [AddCommGroup A] (f : X →₀ A) (φ : X → X) (hφ : ∀ c, Function.Injective (fun n : ℕ => φ^[n] c))
    (h : ∀ c, f (φ c) = f c) : f = 0 := by
  refine Finsupp.ext fun c => ?_
  by_contra hne
  have h1 : ∀ n : ℕ, f (φ^[n] c) = f c := fun n => by
    induction n with
    | zero => rfl
    | succ n ih => rw [Function.iterate_succ_apply', h, ih]
  refine Set.infinite_of_injective_forall_mem (hφ c) (s := (f.support : Set X)) (fun n => ?_) f.support.finite_toSet
  rw [Finset.mem_coe, Finsupp.mem_support_iff, h1]; exact hne

variable {A : Type} [AddCommGroup A]

/-- the function with value `a` at `g` -/
def sg (g : T) (a : A) : Lat T A := (Finsupp.single g a : T →₀ A)
theorem tr_sg (h g : T) (a : A) : tr h • sg g a = sg (h * g) a := by
  exact (Lat.tr_smul_def h (sg g a)).trans Finsupp.mapDomain_single
theorem lat_induction {p : Lat T A → Prop} (f : Lat T A) (h0 : p 0) (ha : ∀ f g, p f → p g → p (f + g)) (hs : ∀ g a, p (sg g a)) : p f :=
  Finsupp.induction_linear (motive := p) f h0 ha hs

/-- summation over the fibres of `π` -/
def fib {G : Type} (π : T → G) : Lat T A →+ (G →₀ A) := (Finsupp.mapDomain.addMonoidHom π : (T →₀ A) →+ (G →₀ A))
theorem fib_sg {G : Type} (π : T → G) (g : T) (a : A) : fib π (sg g a) = Finsupp.single (π g) a := Finsupp.mapDomain_single

/-- a function that sums to zero over the fibres of `π` lies in every submodule that contains the differences `g f - f` with `g` in the kernel -/
theorem mem_of_fib {G : Type} (N : Submodule (MonoidAlgebra ℤ T) (Lat T A)) (π : T → G)
    (hN : ∀ g g' : T, π g = π g' → ∀ f : Lat T A, tr (g * g'⁻¹) • f - f ∈ N) (f : Lat T A) (hf : fib π f = 0) : f ∈ N := by
  classical
  let r : G → T := fun y => if h : ∃ g, π g = y then h.choose else 1
  have hr : ∀ g, π (r (π g)) = π g := fun g => by
    have h : ∃ g', π g' = π g := ⟨g, rfl⟩
    change π (if h : ∃ g', π g' = π g then h.choose else 1) = π g
    rw [dite_eq_left h]; exact h.choose_spec
  let R : (G →₀ A) →+ Lat T A := (Finsupp.mapDomain.addMonoidHom r : (G →₀ A) →+ (T →₀ A))
  have hR : ∀ y a, R (Finsupp.single y a) = sg (r y) a := fun y a => Finsupp.mapDomain_single
  have key : ∀ f : Lat T A, f - R (fib π f) ∈ N := by
    intro f
    induction f using lat_induction with
    | h0 => rw [map_zero, map_zero, sub_zero]; exact N.zero_mem
    | ha f g hf hg => rw [map_add, map_add, add_sub_add_comm]; exact N.add_mem hf hg
    | hs g a =>
      rw [fib_sg, hR]
      have h := hN g (r (π g)) (hr g).symm (sg (r (π g)) a)
      rwa [tr_sg, inv_mul_cancel_right] at h
  have h := key f
  rwa [hf, map_zero, sub_zero] at h

/-- translation and summation over fibres -/
theorem fib_tr {G : Type} [AddCommGroup G] (π : T → G) (hπ : ∀ g h, π (g * h) = π g + π h) (g : T) (f : Lat T A) (c : G) :
    fib π (tr g • f) (π g + c) = fib π f c := by
  classical
  induction f using lat_induction with
  | h0 => rw [smul_zero, map_zero]; rfl
  | ha f f' h h' =>
    rw [smul_add, (fib π).map_add, (fib π).map_add]
    exact congrArg₂ (· + ·) h h'
  | hs h a =>
    rw [tr_sg, fib_sg, fib_sg, hπ, Finsupp.single_apply, Finsupp.single_apply]
    simp only [add_right_inj]

/-- `g` generates: if all generators `h` satisfy `h f - f ∈ N` for all `f`, so does the subgroup generated by them -/
def good (N : Submodule (MonoidAlgebra ℤ T) (Lat T A)) : Subgroup T where
  carrier := {g | ∀ f : Lat T A, tr g • f - f ∈ N}
  one_mem' f := by rw [tr_one_smul, sub_self]; exact N.zero_mem
  mul_mem' {g h} hg hh f := by
    have : tr (g * h) • f - f = (tr g • (tr h • f) - tr h • f) + (tr h • f - f) := by rw [tr_mul_smul]; abel
    rw [this]; exact N.add_mem (hg _) (hh _)
  inv_mem' {g} hg f := by
    have h := N.neg_mem (hg (tr g⁻¹ • f))
    rwa [← tr_mul_smul, mul_inv_cancel, tr_one_smul, neg_sub] at h

end Ex
