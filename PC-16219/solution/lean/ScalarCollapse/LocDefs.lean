import ScalarCollapse.CriticalMain

/-!
# The initial value problem for characteristic data: definitions

This file and the other files `Loc*.lean` prove Proposition A (1)–(3) of `solution.md`, Appendix A, as
far as it is used in Theorem B for characteristic data: existence and uniqueness of the
maximal development, the continuation criterion, and continuous dependence.

The unknowns are `l = ∂_v r` and `a = ∂_r α = λ⁻¹ ∂_v (λ⁻¹ ∂_v (r φ))`. On a cone `C_u` all other
quantities are functionals of the restrictions of `l`, `a` to `C_u`:
`r = ∫_u^v l`, `θ = r⁻¹ ∫_u^v r a l`, `g = exp ∫_u^v θ² l / r`, `h = r⁻² ∫_u^v g θ² l`,
`ḡ = 1 + ∫_u^v h l` (`= r⁻¹ ∫_u^v g l`), and `1 - 2m/r = ḡ/g`, `∂_u r = - l(u,u) ḡ`. The equations are
`∂_u l = Fl`, `∂_u a = Fa`. In Lean `x / 0 = 0`, so on the centre `θ`, `θ/r`, `h`, `h/r` are `0`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

/-! ### Regions and orders of vanishing at the centre -/

/-- The past of `(U, V)` in `Q`. -/
def QQ (U V : ℝ) : Set (ℝ × ℝ) := {p | 1 ≤ p.1 ∧ p.1 ≤ U ∧ p.1 ≤ p.2 ∧ p.2 ≤ V}

/-- `F` is continuous on `QQ U V`. -/
def CQ (F : ℝ → ℝ → ℝ) (U V : ℝ) : Prop :=
  ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (QQ U V)

/-- `F` is continuous on `QQ U V` off the centre. -/
def CO (F : ℝ → ℝ → ℝ) (U V : ℝ) : Prop :=
  ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (QQ U V ∩ {p | p.1 < p.2})

/-- `F = O((v-u)^k)` on `QQ U V` off the centre. (`k = 0`: `F` is bounded.) -/
def OO (k : ℕ) (F : ℝ → ℝ → ℝ) (U V : ℝ) : Prop :=
  ∃ C, ∀ u v, 1 ≤ u → u ≤ U → u < v → v ≤ V → |F u v| ≤ C * (v - u) ^ k

/-! ### Functionals of the restrictions of `l`, `a` to a cone -/

/-- `r` -/
def sR (l : ℝ → ℝ) (u v : ℝ) : ℝ := ∫ y in u..v, l y
/-- `θ = α - φ` -/
def sT (l a : ℝ → ℝ) (u v : ℝ) : ℝ := (∫ y in u..v, sR l u y * a y * l y) / sR l u v
/-- `g` -/
def sG (l a : ℝ → ℝ) (u v : ℝ) : ℝ := Real.exp (∫ y in u..v, sT l a u y ^ 2 * l y / sR l u y)
/-- `h = (g - ḡ)/r` -/
def sH (l a : ℝ → ℝ) (u v : ℝ) : ℝ := (∫ y in u..v, sG l a u y * sT l a u y ^ 2 * l y) / sR l u v ^ 2
/-- `ḡ` -/
def sB (l a : ℝ → ℝ) (u v : ℝ) : ℝ := 1 + ∫ y in u..v, sH l a u y * l y
/-- the Hawking mass -/
def sM (l a : ℝ → ℝ) (u v : ℝ) : ℝ := sR l u v * (1 - sB l a u v / sG l a u v) / 2
/-- right side of the equation for `l` -/
def Fl (l a : ℝ → ℝ) (u v : ℝ) : ℝ := -(l v * l u * sH l a u v)
/-- right side of the equation for `a` -/
def Fa (l a : ℝ → ℝ) (u v : ℝ) : ℝ :=
  l u * (2 * sH l a u v * a v + sG l a u v * sT l a u v ^ 3 / sR l u v ^ 2 -
    3 * sH l a u v * sT l a u v / sR l u v)

/-! ### Truncation -/

/-- `l` cut off to `[1/N, 1]` -/
def tl (N x : ℝ) : ℝ := max (1 / N) (min x 1)
/-- `a` cut off to `[-N, N]` -/
def ta (N x : ℝ) : ℝ := max (-N) (min x N)

/-- right side of the truncated equation for `l` -/
def FlT (N : ℝ) (l a : ℝ → ℝ) (u v : ℝ) : ℝ := Fl (fun y => tl N (l y)) (fun y => ta N (a y)) u v
/-- right side of the truncated equation for `a` -/
def FaT (N : ℝ) (l a : ℝ → ℝ) (u v : ℝ) : ℝ := Fa (fun y => tl N (l y)) (fun y => ta N (a y)) u v

/-! ### The systems -/

/-- Continuous functions `l > 0` and `a` on `QQ U V`. -/
structure Adm (U V : ℝ) (l a : ℝ → ℝ → ℝ) : Prop where
  one_le : 1 ≤ U
  le : U ≤ V
  cont_l : CQ l U V
  cont_a : CQ a U V
  pos : ∀ u v, (u, v) ∈ QQ U V → 0 < l u v

/-- `(l, a)` is a solution on `QQ U V` with `l = 1/2`, `a = 4 ψ'` on the initial cone. -/
structure RSol (dψ : ℝ → ℝ) (U V : ℝ) (l a : ℝ → ℝ → ℝ) : Prop extends Adm U V l a where
  int_l : ∀ u v, (u, v) ∈ QQ U V → l u v = 1 / 2 + ∫ s in (1 : ℝ)..u, Fl (l s) (a s) s v
  int_a : ∀ u v, (u, v) ∈ QQ U V → a u v = 4 * dψ v + ∫ s in (1 : ℝ)..u, Fa (l s) (a s) s v

/-- `(l, a)` is a solution of the truncated system on `QQ U V`. -/
structure TSol (N : ℝ) (dψ : ℝ → ℝ) (U V : ℝ) (l a : ℝ → ℝ → ℝ) : Prop where
  cont_l : CQ l U V
  cont_a : CQ a U V
  int_l : ∀ u v, (u, v) ∈ QQ U V → l u v = 1 / 2 + ∫ s in (1 : ℝ)..u, FlT N (l s) (a s) s v
  int_a : ∀ u v, (u, v) ∈ QQ U V → a u v = 4 * dψ v + ∫ s in (1 : ℝ)..u, FaT N (l s) (a s) s v

/-- The domain of the maximal development. -/
def Dom (dψ : ℝ → ℝ) : Set (ℝ × ℝ) := {p | p ∈ Q ∧ ∃ l a, RSol dψ p.1 p.2 l a}

open Classical in
/-- `l` of the maximal development (`0` outside of the domain) -/
def lD (dψ : ℝ → ℝ) (u v : ℝ) : ℝ :=
  if h : ∃ l a, RSol dψ u v l a then h.choose u v else 0

open Classical in
/-- `a` of the maximal development (`0` outside of the domain) -/
def aD (dψ : ℝ → ℝ) (u v : ℝ) : ℝ :=
  if h : ∃ l a, RSol dψ u v l a then h.choose_spec.choose u v else 0

/-! ### The other quantities as functions of `u`, `v` -/

section
variable (l a : ℝ → ℝ → ℝ) (ψ : ℝ → ℝ)

/-- `r` -/
def rr (u v : ℝ) : ℝ := sR (l u) u v
/-- `θ` -/
def tt (u v : ℝ) : ℝ := sT (l u) (a u) u v
/-- `g` -/
def gg (u v : ℝ) : ℝ := sG (l u) (a u) u v
/-- `h` -/
def hh (u v : ℝ) : ℝ := sH (l u) (a u) u v
/-- `ḡ` -/
def bb (u v : ℝ) : ℝ := sB (l u) (a u) u v
/-- `m` -/
def mm (u v : ℝ) : ℝ := sM (l u) (a u) u v
/-- `∂_u r` -/
def nn (u v : ℝ) : ℝ := -(l u u * bb l a u v)
/-- `∂_u l` -/
def lu (u v : ℝ) : ℝ := -(l u v * l u u * hh l a u v)
/-- `α` -/
def al (u v : ℝ) : ℝ := 2 * ψ v + ∫ s in (1 : ℝ)..u, l s s * hh l a s v * tt l a s v
/-- `φ` -/
def ph (u v : ℝ) : ℝ := al l a ψ u v - tt l a u v
/-- `∫_u^v l h φ` -/
def KK (u v : ℝ) : ℝ := ∫ y in u..v, l u y * hh l a u y * ph l a ψ u y
/-- `∂_u (r φ)` -/
def WW (u v : ℝ) : ℝ := -(l u u * al l a ψ u u) - l u u * KK l a ψ u v
/-- `r ∂_u φ` -/
def BB (u v : ℝ) : ℝ := WW l a ψ u v - nn l a u v * ph l a ψ u v
/-- `∂_u θ` -/
def tu (u v : ℝ) : ℝ := l u u * hh l a u v * tt l a u v - BB l a ψ u v / rr l u v
/-- `∂_u (θ² l / r)` -/
def e1 (u v : ℝ) : ℝ := 2 * tt l a u v * tu l a ψ u v * l u v / rr l u v +
  tt l a u v ^ 2 * lu l a u v / rr l u v - tt l a u v ^ 2 * l u v * nn l a u v / rr l u v ^ 2
/-- `∂_u log g` -/
def E1 (u v : ℝ) : ℝ := ∫ y in u..v, e1 l a ψ u y
/-- `∂_u (g θ² l)` -/
def e2 (u v : ℝ) : ℝ := gg l a u v * E1 l a ψ u v * tt l a u v ^ 2 * l u v +
  2 * gg l a u v * tt l a u v * tu l a ψ u v * l u v + gg l a u v * tt l a u v ^ 2 * lu l a u v
/-- `∂_u h` -/
def hu (u v : ℝ) : ℝ := (∫ y in u..v, e2 l a ψ u y) / rr l u v ^ 2 -
  2 * hh l a u v * nn l a u v / rr l u v
/-- `∂_u (h l)` -/
def e3 (u v : ℝ) : ℝ := hu l a ψ u v * l u v + hh l a u v * lu l a u v
/-- `∂_u ḡ` -/
def E3 (u v : ℝ) : ℝ := ∫ y in u..v, e3 l a ψ u y
/-- `∂_v h` -/
def hv (u v : ℝ) : ℝ := l u v * (gg l a u v * tt l a u v ^ 2 / rr l u v ^ 2 -
  2 * hh l a u v / rr l u v)
/-- `∂_v l` -/
def lv (u v : ℝ) : ℝ := -(l u v * ∫ s in (1 : ℝ)..u, l s s * hv l a s v)
/-- `∂_u² r` -/
def nu (u v : ℝ) : ℝ := -(lv l a u u * bb l a u v) - l u u * E3 l a ψ u v
/-- `∂_u (l h φ)` -/
def e4 (u v : ℝ) : ℝ := lu l a u v * hh l a u v * ph l a ψ u v +
  l u v * hu l a ψ u v * ph l a ψ u v + l u v * hh l a u v * (BB l a ψ u v / rr l u v)
/-- `∂_u ∫_u^v l h φ` -/
def Ku (u v : ℝ) : ℝ := ∫ y in u..v, e4 l a ψ u y
/-- `∂_u² (r φ)` -/
def Wu (u v : ℝ) : ℝ := -(lv l a u u * al l a ψ u u + l u u * (l u u * a u u)) -
  lv l a u u * KK l a ψ u v - l u u * Ku l a ψ u v
/-- `∂_u m` -/
def mu (u v : ℝ) : ℝ := (nn l a u v * (1 - bb l a u v / gg l a u v) -
  rr l u v * (E3 l a ψ u v - bb l a u v * E1 l a ψ u v) / gg l a u v) / 2

end

end Loc

/-- `C¹` data on the initial cone: `ψ = ∂_v (r φ)` on `C_1`, as a function of `v = 2r + 1`. -/
structure Data where
  ψ : ℝ → ℝ
  dψ : ℝ → ℝ
  cont : ContinuousOn ψ (Ici 1)
  dcont : ContinuousOn dψ (Ici 1)
  deriv : ∀ v, 1 < v → HasDerivAt ψ (dψ v) v

end ScalarCollapse
