import XcubePlanes
import PC4933.BFC

/-!
# The X-cube model, part 3: the `ℤ_n` X-cube code as a `PauliCode`

One qudit on every edge of the cubic lattice.  The index `(μ, 0)` stands for the X-part and `(μ, 1)` for the Z-part of the Pauli operator on the edge in direction `μ`
that starts at the given site.  Stabilizers: one cube term (product of `X^{±1}` over the twelve edges of a cube) and three vertex terms (products of `Z^{±1}` over the four edges at a
vertex that lie in a coordinate plane).
-/

open Module PC4933

noncomputable section

set_option linter.unusedSectionVars false

namespace XC

open R11.Ex (T3 X L sh aug SV VX ιX JX)

variable (n : ℕ) [NeZero n]

/-! ### components -/

/-- the Pauli operators of a unit cell, modulo phases -/
abbrev Cell : Type := JX → ZMod n

/-- `p q = exp(2πi ω₀(p, q)) q p`, `ω₀(a, b) = (1/n) Σ_μ (a_{μ0} b_{μ1} - a_{μ1} b_{μ0})` -/
def ω₀ : Cell n →+ Cell n →+ QZ :=
  AddMonoidHom.mk' (fun a => AddMonoidHom.mk' (fun b => frac n (∑ μ : Fin 3, (a (μ, 0) * b (μ, 1) - a (μ, 1) * b (μ, 0)))) (fun b b' => by
      rw [← map_add, ← Finset.sum_add_distrib]; congr 1
      exact Finset.sum_congr rfl fun μ _ => by rw [Pi.add_apply, Pi.add_apply]; ring))
    (fun a a' => AddMonoidHom.ext fun b => by
      change frac n (∑ μ : Fin 3, ((a + a') (μ, 0) * b (μ, 1) - (a + a') (μ, 1) * b (μ, 0))) =
        frac n (∑ μ : Fin 3, (a (μ, 0) * b (μ, 1) - a (μ, 1) * b (μ, 0))) + frac n (∑ μ : Fin 3, (a' (μ, 0) * b (μ, 1) - a' (μ, 1) * b (μ, 0)))
      rw [← map_add, ← Finset.sum_add_distrib]; congr 1
      exact Finset.sum_congr rfl fun μ _ => by rw [Pi.add_apply, Pi.add_apply]; ring)

theorem ω₀_apply (a b : Cell n) : ω₀ n a b = frac n (∑ μ : Fin 3, (a (μ, 0) * b (μ, 1) - a (μ, 1) * b (μ, 0))) := rfl

theorem ω₀_X (μ : Fin 3) (b : Cell n) : ω₀ n (Pi.single (μ, 0) 1) b = frac n (b (μ, 1)) := by
  rw [ω₀_apply]; congr 1
  rw [Finset.sum_eq_single μ]
  · rw [Pi.single_eq_same, Pi.single_eq_of_ne (by simp), one_mul, zero_mul, sub_zero]
  · intro κ _ hκ
    rw [Pi.single_eq_of_ne (by simp [hκ]), Pi.single_eq_of_ne (by simp), zero_mul, zero_mul, sub_zero]
  · intro h; exact absurd (Finset.mem_univ _) h

theorem ω₀_Z (μ : Fin 3) (b : Cell n) : ω₀ n (Pi.single (μ, 1) 1) b = - frac n (b (μ, 0)) := by
  rw [ω₀_apply, ← map_neg]; congr 1
  rw [Finset.sum_eq_single μ]
  · rw [Pi.single_eq_same, Pi.single_eq_of_ne (by simp), one_mul, zero_mul, zero_sub]
  · intro κ _ hκ
    rw [Pi.single_eq_of_ne (by simp), Pi.single_eq_of_ne (by simp [hκ]), zero_mul, zero_mul, sub_zero]
  · intro h; exact absurd (Finset.mem_univ _) h

/-- the operator with component `j` equal to `f` and all others zero -/
def ins (j : JX) : Lat T3 (ZMod n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 (Cell n) := PauliCode.vmap (AddMonoidHom.single (fun _ : JX => ZMod n) j)

/-- the component `j` of an operator -/
def cmp (j : JX) : Lat T3 (Cell n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n) := PauliCode.vmap (Pi.evalAddMonoidHom (fun _ : JX => ZMod n) j)

theorem ins_apply (j : JX) (f : Lat T3 (ZMod n)) (h : T3) : ins n j f h = Pi.single j (f h) := rfl
theorem cmp_apply (j : JX) (p : Lat T3 (Cell n)) (h : T3) : cmp n j p h = p h j := rfl

theorem cmp_ins_same (j : JX) (f : Lat T3 (ZMod n)) : cmp n j (ins n j f) = f := Lat.ext fun h => by rw [cmp_apply, ins_apply, Pi.single_eq_same]
theorem cmp_ins_ne {j k : JX} (h : j ≠ k) (f : Lat T3 (ZMod n)) : cmp n j (ins n k f) = 0 := Lat.ext fun g => by
  rw [cmp_apply, ins_apply, Pi.single_eq_of_ne h]; rfl

theorem op_ext {p q : Lat T3 (Cell n)} (h : ∀ μ, cmp n (μ, 0) p = cmp n (μ, 0) q ∧ cmp n (μ, 1) p = cmp n (μ, 1) q) : p = q := by
  refine Lat.ext fun g => funext fun ⟨μ, s⟩ => ?_
  fin_cases s
  · exact DFunLike.congr_fun (h μ).1 g
  · exact DFunLike.congr_fun (h μ).2 g

/-- the operator with X-part `a` and Z-part `b` -/
def op (a b : Fin 3 → Lat T3 (ZMod n)) : Lat T3 (Cell n) := ∑ μ, (ins n (μ, 0) (a μ) + ins n (μ, 1) (b μ))

theorem cmp_op_X (a b : Fin 3 → Lat T3 (ZMod n)) (μ : Fin 3) : cmp n (μ, 0) (op n a b) = a μ := by
  unfold op
  rw [map_sum, Finset.sum_eq_single μ]
  · rw [map_add, cmp_ins_same, cmp_ins_ne n (by simp), add_zero]
  · intro κ _ hκ
    rw [map_add, cmp_ins_ne n (by simp [hκ.symm]), cmp_ins_ne n (by simp), add_zero]
  · intro h; exact absurd (Finset.mem_univ _) h

theorem cmp_op_Z (a b : Fin 3 → Lat T3 (ZMod n)) (μ : Fin 3) : cmp n (μ, 1) (op n a b) = b μ := by
  unfold op
  rw [map_sum, Finset.sum_eq_single μ]
  · rw [map_add, cmp_ins_same, cmp_ins_ne n (by simp), zero_add]
  · intro κ _ hκ
    rw [map_add, cmp_ins_ne n (by simp), cmp_ins_ne n (by simp [hκ.symm]), add_zero]
  · intro h; exact absurd (Finset.mem_univ _) h

/-! ### the stabilizers -/

/-- the generator of the operators on one kind of edges -/
abbrev δ : Lat T3 (ZMod n) := delta 1

/-- the cube term: `X`-part `(x_ν - 1)(x_λ - 1)` on the edges in direction `μ`, `{μ, ν, λ} = {0, 1, 2}` -/
def cube : Lat T3 (Cell n) := op n ![D 1 • D 2 • δ n, D 2 • D 0 • δ n, D 0 • D 1 • δ n] 0

/-- `Z` on the edge in direction `μ` that starts at the origin, `Z⁻¹` on the one that ends there -/
def leg (μ : Fin 3) : Lat T3 (Cell n) := ins n (μ, 1) (δ n - tr (X μ)⁻¹ • δ n)

/-- the vertex term in the coordinate plane orthogonal to `k` -/
def vertex (k : Fin 3) : Lat T3 (Cell n) := leg n (k + 1) - leg n (k + 2)

/-- the stabilizer group of the X-cube code, generated by the translates of the cube term and of the three vertex terms -/
def stabilizers : Submodule (MonoidAlgebra ℤ T3) (Lat T3 (Cell n)) := Submodule.span _ {cube n, vertex n 0, vertex n 1, vertex n 2}

/-! ### syndromes -/

/-- `ℤ_n ⊂ ℚ/ℤ`, applied to the values -/
def lf : Lat T3 (ZMod n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 QZ := PauliCode.vmap (frac n)

theorem lf_apply (f : Lat T3 (ZMod n)) (h : T3) : lf n f h = frac n (f h) := rfl

theorem lf_injective : Function.Injective (lf n) := fun f g h => Lat.ext fun k => frac_injective n (by rw [← lf_apply, h, lf_apply])

/-- the functional `p ↦ ω(p, q)` -/
def com (q : Lat T3 (Cell n)) : LocDual T3 (Lat T3 (Cell n)) :=
  ⟨toDual (AddMonoidHom.mk' (fun p => comm (ω₀ n) p q) (fun _ _ => comm_add_left _ _ _ _)), fun p => comm_local (ω₀ n) p q⟩

theorem com_apply (q p : Lat T3 (Cell n)) : (com n q : Dual (Lat T3 (Cell n))) p = comm (ω₀ n) p q := rfl

theorem gf_add {N : Type} [AddCommGroup N] [Module (MonoidAlgebra ℤ T3) N] (ζ : LocDual T3 N) (m m' : N) : gf ζ (m + m') = gf ζ m + gf ζ m' :=
  Lat.ext fun h => by rw [gf_apply, smul_add, map_add]; rfl

theorem gf_sub {N : Type} [AddCommGroup N] [Module (MonoidAlgebra ℤ T3) N] (ζ : LocDual T3 N) (m m' : N) : gf ζ (m - m') = gf ζ m - gf ζ m' :=
  Lat.ext fun h => by rw [gf_apply, smul_sub, map_sub]; rfl

theorem comm_sg {P₀ : Type*} [AddCommGroup P₀] (ω : P₀ →+ P₀ →+ QZ) (h : T3) (v : P₀) (q : Lat T3 P₀) : PC4933.comm ω (sg h v) q = ω v (q h) := by
  unfold PC4933.comm
  rw [finsum_eq_single _ h]
  · congr 1; exact congrArg ω Finsupp.single_eq_same
  · intro g hg
    have : (sg h v : Lat T3 P₀) g = 0 := Finsupp.single_eq_of_ne hg
    rw [this, map_zero, AddMonoidHom.zero_apply]

theorem gf_ins_X (q : Lat T3 (Cell n)) (μ : Fin 3) : gf (com n q) (ins n (μ, 0) (δ n)) = lf n (cmp n (μ, 1) q) := Lat.ext fun h => by
  rw [gf_apply, com_apply, lf_apply, cmp_apply, ← ω₀_X]
  have : tr h • ins n (μ, 0) (δ n) = sg h (Pi.single (μ, 0) 1 : Cell n) := by
    rw [← map_smul]
    have h1 : tr h • δ n = sg h 1 := by change tr h • sg 1 1 = _; rw [tr_sg, mul_one]
    rw [h1]
    exact Finsupp.mapRange_single (hf := map_zero _)
  rw [this, comm_sg]

theorem gf_ins_Z (q : Lat T3 (Cell n)) (μ : Fin 3) : gf (com n q) (ins n (μ, 1) (δ n)) = - lf n (cmp n (μ, 0) q) := Lat.ext fun h => by
  rw [gf_apply, com_apply]
  change _ = - (lf n (cmp n (μ, 0) q) h)
  rw [lf_apply, cmp_apply, ← ω₀_Z]
  have : tr h • ins n (μ, 1) (δ n) = sg h (Pi.single (μ, 1) 1 : Cell n) := by
    rw [← map_smul]
    have h1 : tr h • δ n = sg h 1 := by change tr h • sg 1 1 = _; rw [tr_sg, mul_one]
    rw [h1]
    exact Finsupp.mapRange_single (hf := map_zero _)
  rw [this, comm_sg]

theorem conj_D (k : Fin 3) {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T3) M] (f : M) : conj T3 (D k) • f = - (tr (X k)⁻¹ • D k • f) := by
  unfold D; rw [map_sub, map_one, conj_tr, sub_smul, one_smul, sub_smul, one_smul, smul_sub, ← tr_mul_smul, inv_mul_cancel, tr_one_smul]; abel

/-- the violations of the cube terms that the operator `q` creates -/
def Ecr : Lat T3 (Cell n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n) :=
  (D 1 * D 2 * (tr (X 1)⁻¹ * tr (X 2)⁻¹)) • cmp n (0, 1) + (D 2 * D 0 * (tr (X 2)⁻¹ * tr (X 0)⁻¹)) • cmp n (1, 1) +
    (D 0 * D 1 * (tr (X 0)⁻¹ * tr (X 1)⁻¹)) • cmp n (2, 1)

theorem Ecr_apply (q : Lat T3 (Cell n)) : Ecr n q =
    D 1 • D 2 • tr (X 1)⁻¹ • tr (X 2)⁻¹ • cmp n (0, 1) q + D 2 • D 0 • tr (X 2)⁻¹ • tr (X 0)⁻¹ • cmp n (1, 1) q + D 0 • D 1 • tr (X 0)⁻¹ • tr (X 1)⁻¹ • cmp n (2, 1) q := by
  simp only [Ecr, LinearMap.add_apply, LinearMap.smul_apply, mul_smul]

/-- the violations of the vertex terms that the operator `q` creates -/
def Mcr (k : Fin 3) : Lat T3 (Cell n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n) := D (k + 1) • cmp n (k + 1, 0) - D (k + 2) • cmp n (k + 2, 0)

theorem Mcr_apply (k : Fin 3) (q : Lat T3 (Cell n)) : Mcr n k q = D (k + 1) • cmp n (k + 1, 0) q - D (k + 2) • cmp n (k + 2, 0) q := rfl

theorem gf_cube (q : Lat T3 (Cell n)) : gf (com n q) (cube n) = lf n (Ecr n q) := by
  have hc : cube n = D 1 • D 2 • ins n (0, 0) (δ n) + D 2 • D 0 • ins n (1, 0) (δ n) + D 0 • D 1 • ins n (2, 0) (δ n) := by
    unfold cube op
    rw [Fin.sum_univ_three]
    simp only [← map_smul, Pi.zero_apply, map_zero, add_zero]; rfl
  have h1 : ∀ i j (f : Lat T3 QZ), conj T3 (D i) • conj T3 (D j) • f = D i • D j • tr (X i)⁻¹ • tr (X j)⁻¹ • f := fun i j f => by
    rw [conj_D, conj_D, smul_neg, smul_neg, neg_neg]
    simp only [smul_smul]; congr 1; ring
  rw [hc, gf_add, gf_add]
  simp only [gf_smul, h1, gf_ins_X]
  rw [Ecr_apply]
  simp only [map_add, map_smul]

theorem gf_leg (q : Lat T3 (Cell n)) (μ : Fin 3) : gf (com n q) (leg n μ) = lf n (D μ • cmp n (μ, 0) q) := by
  unfold leg
  rw [map_sub, map_smul, gf_sub, gf_smul, conj_tr, inv_inv, gf_ins_Z, D_smul, map_sub, map_smul, smul_neg]; abel

theorem gf_vertex (q : Lat T3 (Cell n)) (k : Fin 3) : gf (com n q) (vertex n k) = lf n (Mcr n k q) := by
  unfold vertex
  rw [gf_sub, gf_leg, gf_leg, Mcr_apply, map_sub]

/-! ### `L = L^⊥` -/

theorem leg_eq (μ : Fin 3) (f : Lat T3 (ZMod n)) : f - tr (X μ)⁻¹ • f = tr (X μ)⁻¹ • D μ • f := by
  rw [D_smul, smul_sub, ← tr_mul_smul, inv_mul_cancel, tr_one_smul]

theorem cmp_leg_X (κ μ : Fin 3) : cmp n (κ, 0) (leg n μ) = 0 := cmp_ins_ne n (by simp) _
theorem cmp_leg_same (μ : Fin 3) : cmp n (μ, 1) (leg n μ) = tr (X μ)⁻¹ • D μ • δ n := (cmp_ins_same n _ _).trans (leg_eq n μ _)
theorem cmp_leg_ne {κ μ : Fin 3} (h : κ ≠ μ) : cmp n (κ, 1) (leg n μ) = 0 := cmp_ins_ne n (by simp [h]) _

/-- all legs create the same violations of cube terms -/
theorem Ecr_leg (μ : Fin 3) : Ecr n (leg n μ) = (D 0 * D 1 * D 2 * (tr (X 0)⁻¹ * tr (X 1)⁻¹ * tr (X 2)⁻¹)) • δ n := by
  rw [Ecr_apply]
  fin_cases μ
  · change D 1 • D 2 • tr (X 1)⁻¹ • tr (X 2)⁻¹ • cmp n (0, 1) (leg n 0) + D 2 • D 0 • tr (X 2)⁻¹ • tr (X 0)⁻¹ • cmp n (1, 1) (leg n 0) +
      D 0 • D 1 • tr (X 0)⁻¹ • tr (X 1)⁻¹ • cmp n (2, 1) (leg n 0) = _
    rw [cmp_leg_same, cmp_leg_ne n (by decide), cmp_leg_ne n (by decide)]
    simp only [smul_zero, add_zero, smul_smul]; congr 1; ring
  · change D 1 • D 2 • tr (X 1)⁻¹ • tr (X 2)⁻¹ • cmp n (0, 1) (leg n 1) + D 2 • D 0 • tr (X 2)⁻¹ • tr (X 0)⁻¹ • cmp n (1, 1) (leg n 1) +
      D 0 • D 1 • tr (X 0)⁻¹ • tr (X 1)⁻¹ • cmp n (2, 1) (leg n 1) = _
    rw [cmp_leg_same, cmp_leg_ne n (by decide), cmp_leg_ne n (by decide)]
    simp only [smul_zero, add_zero, zero_add, smul_smul]; congr 1; ring
  · change D 1 • D 2 • tr (X 1)⁻¹ • tr (X 2)⁻¹ • cmp n (0, 1) (leg n 2) + D 2 • D 0 • tr (X 2)⁻¹ • tr (X 0)⁻¹ • cmp n (1, 1) (leg n 2) +
      D 0 • D 1 • tr (X 0)⁻¹ • tr (X 1)⁻¹ • cmp n (2, 1) (leg n 2) = _
    rw [cmp_leg_same, cmp_leg_ne n (by decide), cmp_leg_ne n (by decide)]
    simp only [smul_zero, zero_add, smul_smul]; congr 1; ring

theorem cmp_cube_Z (μ : Fin 3) : cmp n (μ, 1) (cube n) = 0 := cmp_op_Z n _ _ _
theorem cmp_cube_X (μ : Fin 3) : cmp n (μ, 0) (cube n) = (![D 1 • D 2 • δ n, D 2 • D 0 • δ n, D 0 • D 1 • δ n] : Fin 3 → Lat T3 (ZMod n)) μ := cmp_op_X n _ _ _

/-- stabilizers create no violations -/
theorem syndromes_of_mem {q : Lat T3 (Cell n)} (hq : q ∈ stabilizers n) : Ecr n q = 0 ∧ ∀ k, Mcr n k q = 0 := by
  have h : stabilizers n ≤ LinearMap.ker (Ecr n) ⊓ ⨅ k, LinearMap.ker (Mcr n k) := by
    refine Submodule.span_le.mpr ?_
    have hv : ∀ k, vertex n k ∈ LinearMap.ker (Ecr n) ⊓ ⨅ k, LinearMap.ker (Mcr n k) := fun k => by
      refine ⟨?_, Submodule.mem_iInf _ |>.mpr fun j => ?_⟩
      · refine LinearMap.mem_ker.mpr ?_
        rw [vertex, map_sub, Ecr_leg, Ecr_leg, sub_self]
      · rw [LinearMap.mem_ker, Mcr_apply, vertex]
        simp only [map_sub, cmp_leg_X, sub_self, smul_zero]
    rintro q (rfl | rfl | rfl | rfl)
    · refine ⟨?_, Submodule.mem_iInf _ |>.mpr fun k => ?_⟩
      · refine LinearMap.mem_ker.mpr ?_
        rw [Ecr_apply]
        simp only [cmp_cube_Z, smul_zero, add_zero]
      · rw [LinearMap.mem_ker, Mcr_apply, cmp_cube_X, cmp_cube_X, sub_eq_zero]
        fin_cases k
        · change D 1 • D 2 • D 0 • δ n = D 2 • D 0 • D 1 • δ n
          simp only [smul_smul]; congr 1; ring
        · change D 2 • D 0 • D 1 • δ n = D 0 • D 1 • D 2 • δ n
          simp only [smul_smul]; congr 1; ring
        · change D 0 • D 1 • D 2 • δ n = D 1 • D 2 • D 0 • δ n
          simp only [smul_smul]; congr 1; ring
    · exact hv 0
    · exact hv 1
    · exact hv 2
  have h1 := h hq
  exact ⟨LinearMap.mem_ker.mp h1.1, fun k => LinearMap.mem_ker.mp ((Submodule.mem_iInf _).mp h1.2 k)⟩

/-- the general stabilizer: a product of cube terms (pattern `s`) and of vertex terms (patterns `r₁`, `r₂`) -/
def gen (s r₁ r₂ : Lat T3 (ZMod n)) : Lat T3 (Cell n) :=
  op n ![D 1 • D 2 • s, D 2 • D 0 • s, D 0 • D 1 • s] ![tr (X 0)⁻¹ • D 0 • (-(r₁ + r₂)), tr (X 1)⁻¹ • D 1 • r₁, tr (X 2)⁻¹ • D 2 • r₂]

theorem exists_smul_δ (f : Lat T3 (ZMod n)) : ∃ r : MonoidAlgebra ℤ T3, r • δ n = f := by
  obtain ⟨r, hr⟩ := span_delta (T := T3) (x := (1 : ZMod n)) (fun a => by
    obtain ⟨z, hz⟩ := ZMod.intCast_surjective a
    exact ⟨z, by rw [zsmul_eq_mul, mul_one, hz]⟩) f
  exact ⟨r, hr⟩

theorem gen_mem (s r₁ r₂ : Lat T3 (ZMod n)) : gen n s r₁ r₂ ∈ stabilizers n := by
  obtain ⟨a, rfl⟩ := exists_smul_δ n s
  obtain ⟨b, rfl⟩ := exists_smul_δ n r₁
  obtain ⟨c, rfl⟩ := exists_smul_δ n r₂
  have h : gen n (a • δ n) (b • δ n) (c • δ n) = a • cube n - b • vertex n 2 + c • vertex n 1 := by
    refine op_ext n fun μ => ⟨?_, ?_⟩
    · unfold gen
      rw [cmp_op_X, map_add, map_sub, map_smul, map_smul, map_smul, vertex, vertex, map_sub, map_sub, cmp_leg_X, cmp_leg_X, cmp_leg_X, cmp_leg_X, sub_self, smul_zero, smul_zero,
        sub_zero, add_zero, cmp_cube_X]
      fin_cases μ
      · change D 1 • D 2 • a • δ n = a • D 1 • D 2 • δ n
        simp only [smul_smul]; congr 1; ring
      · change D 2 • D 0 • a • δ n = a • D 2 • D 0 • δ n
        simp only [smul_smul]; congr 1; ring
      · change D 0 • D 1 • a • δ n = a • D 0 • D 1 • δ n
        simp only [smul_smul]; congr 1; ring
    · unfold gen
      have e1 : vertex n 2 = leg n 0 - leg n 1 := rfl
      have e2 : vertex n 1 = leg n 2 - leg n 0 := rfl
      rw [cmp_op_Z, map_add, map_sub, map_smul, map_smul, map_smul, cmp_cube_Z, e1, e2, map_sub, map_sub, smul_zero, zero_sub]
      fin_cases μ
      · change tr (X 0)⁻¹ • D 0 • (-(b • δ n + c • δ n)) = -(b • (cmp n (0, 1) (leg n 0) - cmp n (0, 1) (leg n 1))) + c • (cmp n (0, 1) (leg n 2) - cmp n (0, 1) (leg n 0))
        rw [cmp_leg_same, cmp_leg_ne n (by decide), cmp_leg_ne n (by decide), sub_zero, zero_sub, smul_neg, smul_neg, smul_neg, smul_add, smul_add, neg_add]
        congr 2 <;> · simp only [smul_smul]; congr 1; ring
      · change tr (X 1)⁻¹ • D 1 • b • δ n = -(b • (cmp n (1, 1) (leg n 0) - cmp n (1, 1) (leg n 1))) + c • (cmp n (1, 1) (leg n 2) - cmp n (1, 1) (leg n 0))
        rw [cmp_leg_same, cmp_leg_ne n (by decide), cmp_leg_ne n (by decide), sub_zero, zero_sub, smul_zero, add_zero, smul_neg, neg_neg]
        simp only [smul_smul]; congr 1; ring
      · change tr (X 2)⁻¹ • D 2 • c • δ n = -(b • (cmp n (2, 1) (leg n 0) - cmp n (2, 1) (leg n 1))) + c • (cmp n (2, 1) (leg n 2) - cmp n (2, 1) (leg n 0))
        rw [cmp_leg_same, cmp_leg_ne n (by decide), cmp_leg_ne n (by decide), sub_zero, sub_zero, smul_zero, neg_zero, zero_add]
        simp only [smul_smul]; congr 1; ring
  rw [h]
  have hc : ∀ q ∈ ({cube n, vertex n 0, vertex n 1, vertex n 2} : Set _), q ∈ stabilizers n := fun q hq => Submodule.subset_span hq
  exact Submodule.add_mem _ (Submodule.sub_mem _ (Submodule.smul_mem _ _ (hc _ (by simp))) (Submodule.smul_mem _ _ (hc _ (by simp)))) (Submodule.smul_mem _ _ (hc _ (by simp)))

/-- an operator that creates no violations is a stabilizer -/
theorem exists_gen {q : Lat T3 (Cell n)} (hE : Ecr n q = 0) (hM : ∀ k, Mcr n k q = 0) : ∃ s r₁ r₂, q = gen n s r₁ r₂ := by
  have h2 : D 0 • cmp n (0, 0) q = D 1 • cmp n (1, 0) q := sub_eq_zero.mp (hM 2)
  have h1 : D 0 • cmp n (0, 0) q = D 2 • cmp n (2, 0) q := (sub_eq_zero.mp (hM 1)).symm
  obtain ⟨s, e0, e1, e2⟩ := exists_cube h2 h1
  rw [Ecr_apply] at hE
  obtain ⟨r₀, r₁, r₂, hr, f0, f1, f2⟩ := exists_vertex hE
  have hinv : ∀ (g : T3) (f : Lat T3 (ZMod n)), tr g • tr g⁻¹ • f = f := fun g f => by rw [← tr_mul_smul, mul_inv_cancel, tr_one_smul]
  let U : MonoidAlgebra ℤ T3 := tr (X 0) * tr (X 1) * tr (X 2)
  have hr0 : r₀ = -(r₁ + r₂) := by rw [eq_neg_iff_add_eq_zero, ← hr]; abel
  have hX : ∀ k : Fin 3, (tr (X k)⁻¹ * tr (X k) : MonoidAlgebra ℤ T3) = 1 := fun k => by
    rw [← map_mul, inv_mul_cancel, map_one]
  -- the `Z`-parts
  have key : ∀ (i j k : Fin 3) (f r : Lat T3 (ZMod n)), (tr (X i) * tr (X j) * tr (X k) : MonoidAlgebra ℤ T3) = U → tr (X j)⁻¹ • tr (X k)⁻¹ • f = D i • r →
      f = tr (X i)⁻¹ • D i • U • r := by
    intro i j k f r hU h
    have h3 : f = tr (X k) • tr (X j) • D i • r := by rw [← h, hinv, hinv]
    rw [h3, ← hU]
    simp only [smul_smul]
    congr 1
    linear_combination (-(D i * tr (X j) * tr (X k)) : MonoidAlgebra ℤ T3) * hX i
  refine ⟨s, U • r₁, U • r₂, op_ext n fun μ => ⟨?_, ?_⟩⟩
  · unfold gen; rw [cmp_op_X]
    fin_cases μ
    · exact e0
    · exact e1
    · exact e2
  · unfold gen; rw [cmp_op_Z]
    fin_cases μ
    · change cmp n (0, 1) q = tr (X 0)⁻¹ • D 0 • (-(U • r₁ + U • r₂))
      rw [← smul_add, ← smul_neg, ← hr0]
      exact key 0 1 2 _ _ rfl f0
    · change cmp n (1, 1) q = tr (X 1)⁻¹ • D 1 • U • r₁
      exact key 1 2 0 _ _ (by change _ = tr (X 0) * tr (X 1) * tr (X 2); ring) f1
    · change cmp n (2, 1) q = tr (X 2)⁻¹ • D 2 • U • r₂
      exact key 2 0 1 _ _ (by change _ = tr (X 0) * tr (X 1) * tr (X 2); ring) f2

theorem gf_eq_zero_of_span {N : Type} [AddCommGroup N] [Module (MonoidAlgebra ℤ T3) N] (ζ : LocDual T3 N) {s : Set N} (h : ∀ m ∈ s, gf ζ m = 0) {m : N}
    (hm : m ∈ Submodule.span (MonoidAlgebra ℤ T3) s) : gf ζ m = 0 := by
  induction hm using Submodule.span_induction with
  | mem m hm => exact h m hm
  | zero => exact Lat.ext fun g => by rw [gf_apply, smul_zero, map_zero]; rfl
  | add a b _ _ ha hb => rw [gf_add, ha, hb, add_zero]
  | smul r a _ ha => rw [gf_smul, ha, smul_zero]

theorem apply_of_gf {N : Type} [AddCommGroup N] [Module (MonoidAlgebra ℤ T3) N] {ζ : LocDual T3 N} {m : N} (h : gf ζ m = 0) : (ζ : Dual N) m = 0 := by
  have := DFunLike.congr_fun h 1
  rw [gf_apply, tr_one_smul] at this; exact this

/-- **The `ℤ_n` X-cube code.** -/
def code : PauliCode T3 (Cell n) where
  ω₀ := ω₀ n
  alt x := by
    rw [ω₀_apply, Finset.sum_eq_zero, map_zero]
    intro μ _; ring
  nondeg x h := by
    have hs : ∀ a b, ω₀ n a b = - ω₀ n b a := fun a b => by
      rw [ω₀_apply, ω₀_apply, ← map_neg, ← Finset.sum_neg_distrib]; congr 1
      exact Finset.sum_congr rfl fun μ _ => by ring
    funext ⟨μ, s⟩
    fin_cases s
    · have h1 := h (Pi.single (μ, 1) 1)
      rw [hs, ω₀_Z, neg_neg] at h1
      exact (injective_iff_map_eq_zero _).mp (frac_injective n) _ h1
    · have h1 := h (Pi.single (μ, 0) 1)
      rw [hs, ω₀_X, neg_eq_zero] at h1
      exact (injective_iff_map_eq_zero _).mp (frac_injective n) _ h1
  L := stabilizers n
  lagrangian p := by
    constructor
    · intro hp l hl
      obtain ⟨hE, hM⟩ := syndromes_of_mem n hp
      refine apply_of_gf (ζ := com n p) (gf_eq_zero_of_span _ (fun m hm => ?_) hl)
      rcases hm with rfl | rfl | rfl | rfl
      · rw [gf_cube, hE, map_zero]
      · rw [gf_vertex, hM, map_zero]
      · rw [gf_vertex, hM, map_zero]
      · rw [gf_vertex, hM, map_zero]
    · intro h
      have h1 : ∀ m ∈ stabilizers n, gf (com n p) m = 0 := fun m hm => Lat.ext fun g => h _ (Submodule.smul_mem _ _ hm)
      have hs : ∀ q ∈ ({cube n, vertex n 0, vertex n 1, vertex n 2} : Set _), q ∈ stabilizers n := fun q hq => Submodule.subset_span hq
      have hE : Ecr n p = 0 := lf_injective n (by rw [← gf_cube, h1 _ (hs _ (by simp)), map_zero])
      have hM : ∀ k, Mcr n k p = 0 := fun k => lf_injective n (by
        rw [← gf_vertex, h1 _ (hs _ (by fin_cases k <;> simp)), map_zero])
      obtain ⟨s, r₁, r₂, rfl⟩ := exists_gen n hE hM
      exact gen_mem n s r₁ r₂

end XC
