import Ey1
import PC4933.BFC
/-! Non-vacuity, part 3: the stack of layers of Wen's plaquette model (`ℤ₂` toric code), stabilizer `X_r X_{r+x+y} Z_{r+x} Z_{r+y}`, as a `PauliCode` -/
open PC4933 Module
noncomputable section
namespace Ey
/-- the module of sectors of a stack of layers with two types of particles `e`, `m` that are exchanged by `x` and by `y`: `ℤ₂[G]`, `G = ℤ₂ × ℤ` -/
abbrev G := ZMod 2 × ℤ
/-- the action of translations on the labels -/
def kap (g : T) : G := (((cd 0 g + cd 1 g : ℤ) : ZMod 2), cd 2 g)
theorem kap_mul (g h : T) : kap (g * h) = kap g + kap h := by
  refine Prod.ext ?_ rfl
  change (((cd 0 (g * h) + cd 1 (g * h) : ℤ) : ZMod 2)) = ((cd 0 g + cd 1 g : ℤ) : ZMod 2) + ((cd 0 h + cd 1 h : ℤ) : ZMod 2)
  rw [cd_mul, cd_mul, ← Int.cast_add]; congr 1; ring
def kapHom : Additive T →+ G := AddMonoidHom.mk' (fun g => kap g.toMul) (fun _ _ => kap_mul _ _)
theorem kap_zpow (g : T) (i : ℤ) : kap (g ^ i) = i • kap g := map_zsmul kapHom i (Additive.ofMul g)
theorem kap_pow (g : T) (i : ℕ) : kap (g ^ i) = i • kap g := map_nsmul kapHom i (Additive.ofMul g)

/-- exchange of `e` and `m` -/
def u : G := (1, 0)
theorem u_u : u + u = 0 := by decide

abbrev F2 := ZMod 2


abbrev V := F2 × F2
/-- the commutation form of one qubit; `(1,0) = X`, `(0,1) = Z` -/
def om : V →+ V →+ QZ := AddMonoidHom.mk' (fun v => AddMonoidHom.mk' (fun w => frac 2 (v.1 * w.2 + v.2 * w.1))
  (fun w w' => by rw [← map_add]; congr 1; change v.1 * (w.2 + w'.2) + v.2 * (w.1 + w'.1) = _; ring))
  (fun v v' => AddMonoidHom.ext fun w => by
    change frac 2 ((v.1 + v'.1) * w.2 + (v.2 + v'.2) * w.1) = frac 2 _ + frac 2 _
    rw [← map_add]; congr 1; ring)
theorem om_apply (v w : V) : om v w = frac 2 (v.1 * w.2 + v.2 * w.1) := rfl

/-- the form `a b / 2` -/
def m2 : F2 →+ F2 →+ QZ := AddMonoidHom.mk' (fun a => AddMonoidHom.mk' (fun b => frac 2 (a * b)) (fun b b' => by rw [← map_add, mul_add]))
  (fun a a' => AddMonoidHom.ext fun b => by
    change frac 2 ((a + a') * b) = frac 2 _ + frac 2 _
    rw [← map_add, add_mul])
theorem m2_apply (a b : F2) : m2 a b = frac 2 (a * b) := rfl

def x : T := tl 1 0 0
def y : T := tl 0 1 0

/-- `c ↦ ∑ c(g) g s`, where `s = X_1 X_{xy} Z_x Z_y` is the plaquette operator -/
def M : Lat T F2 →ₗ[MonoidAlgebra ℤ T] Lat T V :=
  (1 + tr (x * y) : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.inl F2 F2) + (tr x + tr y : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.inr F2 F2)

theorem M_apply (c : Lat T F2) (h : T) : M c h = (c h + c ((x * y)⁻¹ * h), c (x⁻¹ * h) + c (y⁻¹ * h)) := by
  change ((1 + tr (x * y) : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.inl F2 F2) c + (tr x + tr y : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.inr F2 F2) c) h = _
  rw [add_smul, add_smul, one_smul, Lat.add_apply, Lat.add_apply, Lat.add_apply, Lat.tr_smul_apply, Lat.tr_smul_apply, Lat.tr_smul_apply,
    latMap_apply, latMap_apply, latMap_apply, latMap_apply]
  refine Prod.ext ?_ ?_
  · change c h + c ((x * y)⁻¹ * h) + (0 + 0) = _
    rw [add_zero, add_zero]
  · change 0 + 0 + (c (x⁻¹ * h) + c (y⁻¹ * h)) = _
    rw [add_zero, zero_add]

/-- the syndrome of `v`: `g ↦ 2 ω(g s, v)` -/
def syn2 : Lat T V →ₗ[MonoidAlgebra ℤ T] Lat T F2 :=
  (1 + tr (x * y)⁻¹ : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.snd F2 F2) + (tr x⁻¹ + tr y⁻¹ : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.fst F2 F2)
theorem syn2_apply (v : Lat T V) (h : T) : syn2 v h = ((v h).2 + (v (x * y * h)).2) + ((v (x * h)).1 + (v (y * h)).1) := by
  change ((1 + tr (x * y)⁻¹ : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.snd F2 F2) v + (tr x⁻¹ + tr y⁻¹ : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.fst F2 F2) v) h = _
  rw [add_smul, add_smul, one_smul, Lat.add_apply, Lat.add_apply, Lat.add_apply, Lat.tr_smul_apply, Lat.tr_smul_apply, Lat.tr_smul_apply,
    latMap_apply, latMap_apply, latMap_apply, latMap_apply, inv_inv, inv_inv, inv_inv]
  rfl

/-- `comm` with a function supported at one point -/
theorem comm_sg {A : Type} [AddCommGroup A] (w : A →+ A →+ QZ) (g : T) (a : A) (v : Lat T A) : PC4933.comm w (sg g a) v = w a (v g) := by
  classical
  unfold PC4933.comm
  rw [finsum_eq_single _ g]
  · congr 2; exact Finsupp.single_eq_same
  · intro h hh
    have : (sg g a : Lat T A) h = 0 := Finsupp.single_eq_of_ne hh
    rw [this, map_zero]; rfl

theorem comm_zero_left {A : Type} [AddCommGroup A] (w : A →+ A →+ QZ) (v : Lat T A) : PC4933.comm w 0 v = 0 := by
  have := comm_add_left w 0 0 v
  rw [add_zero] at this
  exact left_eq_add.mp this

theorem M_sg (g : T) (a : F2) : M (sg g a) = sg g (a, 0) + sg (x * y * g) (a, 0) + (sg (x * g) (0, a) + sg (y * g) (0, a)) := by
  have h1 : ∀ (φ : F2 →+ V) (g : T) (a : F2), latMap φ (sg g a : Lat T F2) = sg g (φ a) := fun φ g a => Finsupp.mapRange_single (hf := map_zero φ)
  change (1 + tr (x * y) : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.inl F2 F2) (sg g a) + (tr x + tr y : MonoidAlgebra ℤ T) • latMap (AddMonoidHom.inr F2 F2) (sg g a) = _
  rw [h1, h1, add_smul, add_smul, one_smul, tr_sg, tr_sg, tr_sg]; rfl

/-- commutation with the stabilizers -/
theorem comm_M (c : Lat T F2) (v : Lat T V) : PC4933.comm om (M c) v = PC4933.comm m2 c (syn2 v) := by
  induction c using lat_induction with
  | h0 => rw [map_zero, comm_zero_left, comm_zero_left]
  | ha f g hf hg => rw [map_add, comm_add_left, comm_add_left, hf, hg]
  | hs g a =>
    rw [M_sg, comm_add_left, comm_add_left, comm_add_left, comm_sg, comm_sg, comm_sg, comm_sg, comm_sg, om_apply, om_apply, om_apply, om_apply, m2_apply,
      syn2_apply, ← map_add, ← map_add, ← map_add]
    congr 1; ring

theorem two_eq (a : F2) : a + a = 0 := CharTwo.add_self_eq_zero a

/-- stabilizers commute -/
theorem syn2_M (c : Lat T F2) : syn2 (M c) = 0 := by
  refine Lat.ext fun h => ?_
  rw [syn2_apply, M_apply, M_apply, M_apply, M_apply]
  have e1 : x⁻¹ * (x * y * h) = y * h := by rw [mul_assoc, inv_mul_cancel_left]
  have e2 : y⁻¹ * (x * y * h) = x * h := by rw [mul_comm x y, mul_assoc, inv_mul_cancel_left]
  have e3 : (x * y)⁻¹ * (x * h) = y⁻¹ * h := by rw [mul_inv, mul_comm x⁻¹, mul_assoc, inv_mul_cancel_left]
  have e4 : (x * y)⁻¹ * (y * h) = x⁻¹ * h := by rw [mul_inv, mul_assoc, inv_mul_cancel_left]
  change (c (x⁻¹ * h) + c (y⁻¹ * h)) + (c (x⁻¹ * (x * y * h)) + c (y⁻¹ * (x * y * h))) + ((c (x * h) + c ((x * y)⁻¹ * (x * h))) + (c (y * h) + c ((x * y)⁻¹ * (y * h)))) = 0
  rw [e1, e2, e3, e4]
  have : ∀ a b c d : F2, (a + b) + (c + d) + ((d + b) + (c + a)) = (a + a) + (b + b) + ((c + c) + (d + d)) := fun a b c d => by ring
  rw [this]; simp only [two_eq]

/-! ### exactness -/

/-- `h₁ = x y`, `h₂ = y x⁻¹` -/
def h1 : T := x * y
def h2 : T := y * x⁻¹
theorem cd_h1 : cd 0 h1 = 1 ∧ cd 1 h1 = 1 ∧ cd 2 h1 = 0 := ⟨rfl, rfl, rfl⟩
theorem cd_h2 : cd 0 h2 = -1 ∧ cd 1 h2 = 1 ∧ cd 2 h2 = 0 := ⟨rfl, rfl, rfl⟩

/-- the quotient by `h₂` -/
def pi2 (g : T) : ℤ × ℤ := (cd 0 g + cd 1 g, cd 2 g)
theorem pi2_mul (g h : T) : pi2 (g * h) = pi2 g + pi2 h := by
  refine Prod.ext ?_ rfl
  change cd 0 (g * h) + cd 1 (g * h) = (cd 0 g + cd 1 g) + (cd 0 h + cd 1 h)
  rw [cd_mul, cd_mul]; ring

/-- the submodule `(w - 1) Lat` -/
def Im (w : T) : Submodule (MonoidAlgebra ℤ T) (Lat T F2) := LinearMap.range ((tr w - 1 : MonoidAlgebra ℤ T) • (LinearMap.id : Lat T F2 →ₗ[MonoidAlgebra ℤ T] Lat T F2))
theorem mem_Im {w : T} {f : Lat T F2} : f ∈ Im w ↔ ∃ c, tr w • c - c = f := by
  constructor
  · rintro ⟨c, hc⟩; exact ⟨c, by rw [← hc]; exact (sub_one_smul'' w c).symm⟩
  · rintro ⟨c, hc⟩; exact ⟨c, by rw [← hc]; exact sub_one_smul'' w c⟩

theorem fib2_zero {f : Lat T F2} (h : fib pi2 f = 0) : f ∈ Im h2 := by
  refine mem_of_fib (Im h2) pi2 (fun g g' hg f => ?_) f h
  have h1 : h2 ∈ good (Im h2) := fun f => mem_Im.mpr ⟨f, rfl⟩
  have e : g * g'⁻¹ = h2 ^ (cd 1 g - cd 1 g') := by
    have a1 : cd 0 g + cd 1 g = cd 0 g' + cd 1 g' := congrArg Prod.fst hg
    have a2 : cd 2 g = cd 2 g' := congrArg Prod.snd hg
    refine T_ext ?_ ?_ ?_
    · rw [cd_mul, cd_inv, cd_zpow, cd_h2.1]; linarith
    · rw [cd_mul, cd_inv, cd_zpow, cd_h2.2.1]; ring
    · rw [cd_mul, cd_inv, cd_zpow, cd_h2.2.2, a2]; ring
  rw [e]
  exact (good (Im h2)).zpow_mem h1 _ f

/-- a function that is invariant under a translation is zero -/
theorem inv_zero {f : Lat T F2} {w : T} (hw : ∃ k, cd k w ≠ 0) (h : tr w • f = f) : f = 0 := by
  obtain ⟨k, hk⟩ := hw
  refine periodic_zero (f : T →₀ F2) (w * ·) (fun c n m hnm => ?_) (fun c => ?_)
  · have it : ∀ n : ℕ, (w * ·)^[n] c = w ^ n * c := fun n => by
      induction n with
      | zero => rw [pow_zero, one_mul]; rfl
      | succ n ih => rw [Function.iterate_succ_apply', ih, pow_succ', mul_assoc]
    have h1 := congrArg (cd k) (show w ^ n * c = w ^ m * c from (it n).symm.trans (hnm.trans (it m)))
    rw [cd_mul, cd_mul, cd_pow, cd_pow] at h1
    exact_mod_cast mul_right_cancel₀ hk (add_right_cancel h1)
  · have h1 := Lat.tr_smul_apply w f (w * c)
    rw [h, inv_mul_cancel_left] at h1
    exact h1

/-- exactness of the Koszul complex of `h₁ - 1`, `h₂ - 1` in the middle -/
theorem koszul {a b : Lat T F2} (h : tr h1 • a - a = tr h2 • b - b) : ∃ c, tr h2 • c - c = a ∧ tr h1 • c - c = b := by
  have h3 : fib pi2 a = 0 := by
    have e : ∀ d, fib pi2 (tr h1 • a) d = fib pi2 a d := fun d => by
      have e1 : tr h1 • a = a + (tr h2 • b - b) := by rw [← h]; abel
      have e2 : fib pi2 (tr h2 • b) = fib pi2 b := by
        refine Finsupp.ext fun d => ?_
        have := fib_tr pi2 pi2_mul h2 b d
        rwa [show pi2 h2 = 0 from rfl, zero_add] at this
      rw [e1, map_add, map_sub, e2, sub_self, add_zero]
    refine periodic_zero _ (pi2 h1 + ·) (fun c n m hnm => ?_) (fun d => ?_)
    · have it : ∀ n : ℕ, (pi2 h1 + ·)^[n] c = n • pi2 h1 + c := fun n => by
        induction n with
        | zero => rw [zero_smul, zero_add]; rfl
        | succ n ih => rw [Function.iterate_succ_apply', ih, succ_nsmul']; abel
      have h1 := congrArg Prod.fst (show n • pi2 h1 + c = m • pi2 h1 + c from (it n).symm.trans (hnm.trans (it m)))
      have h2 : (n : ℤ) * 2 + c.1 = (m : ℤ) * 2 + c.1 := by rw [← nsmul_eq_mul, ← nsmul_eq_mul]; exact h1
      omega
    · rw [← e, fib_tr pi2 pi2_mul]
  obtain ⟨c, hc⟩ := mem_Im.mp (fib2_zero h3)
  refine ⟨c, hc, ?_⟩
  have h4 : tr h2 • (tr h1 • c - c - b) = tr h1 • c - c - b := by
    have e1 : tr h2 • c = c + a := by rw [← hc]; abel
    have e2 : tr h2 • b = b + (tr h1 • a - a) := by rw [h]; abel
    rw [smul_sub, smul_sub, tr_smul_comm h2, e1, e2, smul_add]; abel
  exact sub_eq_zero.mp (inv_zero ⟨1, by rw [cd_h2.2.1]; exact one_ne_zero⟩ h4)

/-- an operator without syndrome is a stabilizer -/
theorem exact_M {v : Lat T V} (h : syn2 v = 0) : ∃ c, M c = v := by
  -- the components of `v`
  let v1 : Lat T F2 := latMap (AddMonoidHom.fst F2 F2) v
  let v2 : Lat T F2 := latMap (AddMonoidHom.snd F2 F2) v
  have hs : (1 + tr (x * y)⁻¹ : MonoidAlgebra ℤ T) • v2 + (tr x⁻¹ + tr y⁻¹ : MonoidAlgebra ℤ T) • v1 = 0 := h
  have neg : ∀ a : Lat T F2, -a = a := fun a => Lat.ext fun g => CharTwo.neg_eq (a g)
  have hk : tr h1 • v2 - v2 = tr h2 • (tr x • v1) - tr x • v1 := by
    have h5 := congrArg (tr (x * y) • ·) hs
    simp only [smul_add, add_smul, one_smul, smul_zero, ← tr_mul_smul] at h5
    rw [mul_inv_cancel, tr_one_smul, show x * y * x⁻¹ = y by rw [mul_comm x y, mul_inv_cancel_right], show x * y * y⁻¹ = x by rw [mul_inv_cancel_right]] at h5
    rw [← tr_mul_smul, show h2 * x = y from inv_mul_cancel_right y x, show h1 = x * y from rfl]
    have h6 := eq_neg_of_add_eq_zero_left h5
    rw [neg] at h6
    rw [sub_eq_add_neg, neg, h6, sub_eq_add_neg, neg]
  obtain ⟨c', hc1, hc2⟩ := koszul hk
  obtain ⟨c, hc'⟩ : ∃ c : Lat T F2, c' = tr x • c :=
    ⟨tr x⁻¹ • c', by rw [← tr_mul_smul, mul_inv_cancel, tr_one_smul]⟩
  have hv1 : v1 = tr h1 • c - c := by
    have h7 := congrArg (tr x⁻¹ • ·) hc2
    simp only [smul_sub] at h7
    rw [hc', ← tr_mul_smul x⁻¹ x, inv_mul_cancel, tr_one_smul, ← tr_mul_smul, ← tr_mul_smul, ← tr_mul_smul,
      inv_mul_cancel, tr_one_smul, mul_assoc, mul_comm h1 x, inv_mul_cancel_left] at h7
    exact h7.symm
  have hv2 : v2 = tr y • c - tr x • c := by
    rw [← hc1, hc', ← tr_mul_smul, show h2 * x = y from inv_mul_cancel_right y x]
  refine ⟨c, Lat.ext fun g => ?_⟩
  rw [M_apply]
  refine Prod.ext ?_ ?_
  · change c g + c ((x * y)⁻¹ * g) = v1 g
    rw [hv1, sub_eq_add_neg, neg, Lat.add_apply, Lat.tr_smul_apply, add_comm]; rfl
  · change c (x⁻¹ * g) + c (y⁻¹ * g) = v2 g
    rw [hv2, sub_eq_add_neg, neg, Lat.add_apply, Lat.tr_smul_apply, Lat.tr_smul_apply, add_comm]

/-- the code: the stabilizer group is generated by the translates of `s = X_1 X_{xy} Z_x Z_y` -/
def code : PauliCode T V where
  ω₀ := om
  alt v := by rw [om_apply, mul_comm v.2, two_eq, map_zero]
  nondeg v h := by
    have h1 := h (0, 1)
    have h2 := h (1, 0)
    rw [om_apply] at h1 h2
    have h3 := (injective_iff_map_eq_zero (frac 2)).mp (frac_injective 2) _ h1
    have h4 := (injective_iff_map_eq_zero (frac 2)).mp (frac_injective 2) _ h2
    refine Prod.ext ?_ ?_
    · change v.1 = 0
      have h5 : v.1 * 1 + v.2 * 0 = 0 := h3
      rwa [mul_one, mul_zero, add_zero] at h5
    · change v.2 = 0
      have h5 : v.1 * 0 + v.2 * 1 = 0 := h4
      rwa [mul_one, mul_zero, zero_add] at h5
  L := LinearMap.range M
  lagrangian v := by
    constructor
    · rintro ⟨c, rfl⟩ _ ⟨c', rfl⟩
      rw [comm_M, syn2_M]
      have := comm_add_right m2 c' 0 0
      rw [add_zero] at this
      exact left_eq_add.mp this
    · intro h
      refine exact_M (Lat.ext fun g => ?_)
      have h1 := h (M (sg g 1)) ⟨_, rfl⟩
      rw [comm_M, comm_sg, m2_apply, one_mul] at h1
      exact (injective_iff_map_eq_zero (frac 2)).mp (frac_injective 2) _ h1

end Ey
