import LitA2

/-!
Referee R21, negative control for `PauliCode.CSS`.  The code with one qubit per unit cell and the stabilizers `X_g Z_{xg} Z_{x⁻¹g}` (`g ∈ T`; `x` a translation of "height" 1) has `L = L^⊥`, but it has no
`CSS` structure: `noCSS`.  (It is a cluster state; its sectors are trivial.)  So the structure `CSS` is a real restriction.  `noCSS3`: the case `T = ℤ³`.
-/

open Module PC4933

noncomputable section

namespace R21.NoCss

abbrev F2 := ZMod 2

/-- the phase of `X^a` and `Z^b` for a qubit: `ab/2` -/
def b₂ : F2 →+ F2 →+ QZ := AddMonoidHom.mk' (fun a => (frac 2).comp (AddMonoidHom.mulLeft a)) (fun a a' => AddMonoidHom.ext fun z => by
  change frac 2 ((a + a') * z) = frac 2 (a * z) + frac 2 (a' * z)
  rw [add_mul, map_add])

theorem b₂_apply (a z : F2) : b₂ a z = frac 2 (a * z) := rfl

variable {T : Type*} [CommGroup T] (x : T)

/-- `A = x + x⁻¹` -/
def A : MonoidAlgebra ℤ T := tr x + tr x⁻¹

theorem A_apply (p : Lat T F2) (g : T) : (A x • p) g = p (x⁻¹ * g) + p (x * g) := by
  unfold A
  rw [add_smul, Lat.add_apply, Lat.tr_smul_apply, Lat.tr_smul_apply, inv_inv]

omit [CommGroup T] in
theorem phase_symm (p q : Lat T F2) : phase b₂ p q = phase b₂ q p := finsum_congr fun g => by rw [b₂_apply, b₂_apply, mul_comm]

theorem phase_A (p q : Lat T F2) : phase b₂ (A x • p) q = phase b₂ p (A x • q) := by
  unfold A
  rw [phase_eq_comm, phase_eq_comm, map_smul, map_smul, add_smul, add_smul, comm_add_left, comm_add_right, comm_tr_left, comm_tr_left, inv_inv, add_comm]

/-- one Pauli operator at the site `g` -/
def δ (g : T) : Lat T F2 := (Finsupp.single g 1 : T →₀ F2)

omit [CommGroup T] in
theorem δ_self (g : T) : (δ g : Lat T F2) g = 1 := Finsupp.single_eq_same
omit [CommGroup T] in
theorem δ_ne {g h : T} (hg : h ≠ g) : (δ g : Lat T F2) h = 0 := Finsupp.single_eq_of_ne hg

omit [CommGroup T] in
theorem phase_δ (g : T) (q : Lat T F2) : phase b₂ (δ g) q = frac 2 (q g) := by
  unfold phase
  rw [finsum_eq_single _ g fun h hh => by rw [δ_ne hh, map_zero, AddMonoidHom.zero_apply], δ_self, b₂_apply, one_mul]

/-- the stabilizers: all operators whose `Z` part is `(x + x⁻¹)` times the `X` part -/
def L : Submodule (MonoidAlgebra ℤ T) (Lat T (F2 × F2)) := LinearMap.ker (toZ - A x • toX)

theorem mem_L (p : Lat T (F2 × F2)) : p ∈ L x ↔ toZ p = A x • toX p := by
  unfold L
  rw [LinearMap.mem_ker, LinearMap.sub_apply, LinearMap.smul_apply, sub_eq_zero]

/-- the generator `X_g Z_{xg} Z_{x⁻¹g}` -/
def gen (g : T) : Lat T (F2 × F2) := inX (δ g) + inZ (A x • δ g)

theorem gen_X (g : T) : toX (gen x g) = δ g := by unfold gen; rw [map_add, toX_inX, toX_inZ, add_zero]
theorem gen_Z (g : T) : toZ (gen x g) = A x • δ g := by unfold gen; rw [map_add, toZ_inX, toZ_inZ, zero_add]
theorem gen_mem (g : T) : gen x g ∈ L x := by rw [mem_L, gen_X, gen_Z]

/-- the code; `L = L^⊥` -/
def code : PauliCode T (F2 × F2) where
  ω₀ := form b₂
  alt u := by rw [form_apply, sub_self]
  nondeg u h := by
    have h1 := h (0, 1)
    have h2 := h (1, 0)
    rw [form_apply, b₂_apply, b₂_apply, mul_one, zero_mul, map_zero, sub_zero] at h1
    rw [form_apply, b₂_apply, b₂_apply, mul_zero, one_mul, map_zero, zero_sub, neg_eq_zero] at h2
    exact Prod.ext ((map_eq_zero_iff _ (frac_injective 2)).mp h1) ((map_eq_zero_iff _ (frac_injective 2)).mp h2)
  L := L x
  lagrangian p := by
    constructor
    · intro hp l hl
      rw [comm_form, (mem_L x p).mp hp, (mem_L x l).mp hl, ← phase_A, phase_symm, sub_self]
    · intro h
      refine (mem_L x p).mpr (Lat.ext fun g => frac_injective 2 ?_)
      have h1 := h _ (gen_mem x g)
      rw [comm_form, gen_X, gen_Z, ← phase_A, phase_symm (A x • toX p), phase_δ, phase_δ, sub_eq_zero] at h1
      exact h1

/-- a stabilizer with values in a subgroup on which the commutation form vanishes is trivial -/
theorem eq_zero_of_isotropic (χ : T →* Multiplicative ℤ) (hχ : χ x = Multiplicative.ofAdd 1) {p : Lat T (F2 × F2)} (hp : p ∈ L x) (h : ∀ g k, form b₂ (p g) (p k) = 0) : p = 0 := by
  rw [mem_L] at hp
  have hz : ∀ g, (p g).2 = (p (x⁻¹ * g)).1 + (p (x * g)).1 := fun g => (DFunLike.congr_fun hp g).trans (A_apply x _ g)
  have h1 : ∀ g k, (p g).1 * (p k).2 = (p k).1 * (p g).2 := fun g k => by
    have h2 := h g k
    rw [form_apply, b₂_apply, b₂_apply, sub_eq_zero] at h2
    exact frac_injective 2 h2
  have hX : ∀ g, (p g).1 = 0 := by
    by_contra hne
    obtain ⟨g₀, hg₀⟩ := not_forall.mp hne
    -- a site of maximal height where the `X` part is not trivial
    have hfin : {g : T | (p g).1 ≠ 0}.Finite := p.finite_support.subset fun g hg h0 => hg (by rw [show p g = 0 from h0]; rfl)
    obtain ⟨g, hg, hmax⟩ := hfin.exists_maximalFor (fun g => Multiplicative.toAdd (χ g)) _ ⟨g₀, hg₀⟩
    have hup : ∀ m : ℕ, 0 < m → (p (x ^ m * g)).1 = 0 := fun m hm => by
      by_contra hc
      have h3 : Multiplicative.toAdd (χ (x ^ m * g)) = (m : ℤ) + Multiplicative.toAdd (χ g) := by
        rw [map_mul, map_pow, hχ, toAdd_mul, toAdd_pow, toAdd_ofAdd, nsmul_eq_mul, mul_one]
      have h4 : Multiplicative.toAdd (χ (x ^ m * g)) ≤ Multiplicative.toAdd (χ g) := hmax (show x ^ m * g ∈ {g : T | (p g).1 ≠ 0} from hc) (by
        change Multiplicative.toAdd (χ g) ≤ Multiplicative.toAdd (χ (x ^ m * g))
        rw [h3]; omega)
      rw [h3] at h4
      omega
    have h5 : (p (x * g)).1 = 0 := by have := hup 1 one_pos; rwa [pow_one] at this
    have h6 : (p (x * (x * g))).1 = 0 := by have := hup 2 two_pos; rwa [pow_two, mul_assoc] at this
    have h7 : (p (x * g)).2 = (p g).1 := by rw [hz, inv_mul_cancel_left, h6, add_zero]
    have h8 := h1 g (x * g)
    rw [h7, h5, zero_mul] at h8
    exact hg ((show ∀ a : F2, a * a = 0 → a = 0 by decide) _ h8)
  refine Lat.ext fun g => Prod.ext (hX g) ?_
  rw [hz, hX, hX, add_zero]; rfl

/-- **the code has no CSS structure** -/
theorem noCSS (χ : T →* Multiplicative ℤ) (hχ : χ x = Multiplicative.ofAdd 1) : IsEmpty (code x).CSS := ⟨fun h => by
  obtain ⟨a, ha, b, hb, h1, h2, h3⟩ := h.split _ (gen_mem x 1)
  have ha0 : a = 0 := eq_zero_of_isotropic x χ hχ ha fun g k => h.commX _ (h1 g) _ (h1 k)
  have hb0 : b = 0 := eq_zero_of_isotropic x χ hχ hb fun g k => h.commZ _ (h2 g) _ (h2 k)
  have h4 : toX (gen x (1 : T)) = 0 := by rw [h3, ha0, hb0, add_zero, map_zero]
  rw [gen_X] at h4
  have h5 := DFunLike.congr_fun h4 (1 : T)
  rw [δ_self] at h5
  exact one_ne_zero h5⟩

/-- the case `T = ℤ³` -/
theorem noCSS3 : IsEmpty (code (T := Multiplicative (Fin 3 → ℤ)) (Multiplicative.ofAdd (Pi.single 0 1))).CSS :=
  noCSS _ (AddMonoidHom.toMultiplicative (Pi.evalAddMonoidHom (fun _ : Fin 3 => ℤ) 0)) rfl

end R21.NoCss

#print axioms R21.NoCss.noCSS
#print axioms R21.NoCss.noCSS3
