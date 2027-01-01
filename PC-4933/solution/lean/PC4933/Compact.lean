import PC4933.Theorem5

/-!
# Compactification (`solution.md`, Proposition 13)

Identify the points of space that differ by `W = w ^ m`.  `PTheory.Compactification` lists what is used of the resulting two-dimensional system: the set `X` of the types of its anyons, which may be
non-abelian, fusion with the abelian anyons that come from point-like sectors, and the phases for carrying such an anyon around any other one.  `X` may contain anyons that do not come from
point-like sectors: line-like excitations wound around the compact direction.

* `constraint_group_dual_of_compactification`: if `n ∣ m` and every anyon is the product of a `w`-periodic one and one that comes from a point-like sector, then `C ≅ Hom(W₁, ℚ/ℤ)`.
* `PTheory.AbelianCompactification`: the case in which all anyons are abelian; they form a group `A` with a nondegenerate braiding.
* `constraint_group_dual_of_abelian`: then it is enough that every anyon differs from its translate by `w` only by a point-like sector.
* `constraint_group_dual_of_bounded`: it is also enough that the number of anyons modulo those from `S` is bounded for a sequence of compactifications.
-/

open Module

noncomputable section

namespace PC4933

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

namespace PTheory

variable (P : PTheory T S)

instance : NeZero P.n := ⟨P.n_pos.ne'⟩

/-- What is used of a two-dimensional system that is obtained from a p-theory by identifying `w ^ m` with the identity: the *compactification along `w ^ m`* of `solution.md`, Section 8,
(8.6), (8.7).  `X` is the set of the types of its anyons; they may be non-abelian.  Every point-like sector becomes an abelian anyon.
(In `solution.md` the unit normal vectors are chosen on the side of `w`.  `PTheory` leaves them out: they only fix the signs of the forms.  So here `P` is taken with the signs of that choice.) -/
structure Compactification (w : T) (m : ℕ) (X : Type*) where
  /-- fusion of the anyon `M` with the abelian anyon given by the point-like sector `x` -/
  fuse : X → S → X
  /-- translation of an anyon by `w` -/
  τ : X → X
  /-- the phase for carrying the anyon given by `x` once around the anyon `M` -/
  e : X → S →+ QZ
  e_tr : ∀ M x, e (τ M) (tr w • x) = e M x
  /-- `w ^ m` acts trivially -/
  e_per : ∀ M x, e M (tr (w ^ m) • x) = e M x
  /-- a planon that is carried around `M` and the anyon of `x` is carried around `M` and around all images of `x` -/
  e_fuse : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S) (M : X),
    e (fuse M x) p = e M p + frac P.n (∑ᶠ k : ℤ, P.pair a (tr ((w ^ m) ^ k) • p) x)
  /-- a point-like sector that no anyon detects lies in `(w ^ m - 1) S` -/
  detect : ∀ x, (∀ M, e M x = 0) → ∃ y, x = tr (w ^ m) • y - y

/-- The case in which all anyons are abelian: they form a group `A` with a nondegenerate braiding. -/
structure AbelianCompactification (w : T) (m : ℕ) (A : Type*) [AddCommGroup A] where
  /-- the braiding of the anyons -/
  B : A →+ A →+ QZ
  symm : ∀ a b, B a b = B b a
  /-- only the trivial anyon braids trivially with all anyons -/
  nondeg : ∀ a, (∀ b, B a b = 0) → a = 0
  /-- the action of the translation `w` on the anyons -/
  τ : A ≃+ A
  τ_B : ∀ a b, B (τ a) (τ b) = B a b
  /-- `w ^ m` acts trivially -/
  τ_pow : ∀ a, τ^[m] a = a
  /-- the anyon given by a point-like sector -/
  ι : S →+ A
  ι_tr : ∀ x, ι (tr w • x) = τ (ι x)
  /-- a point-like sector becomes trivial if and only if it lies in `(w ^ m - 1) S` -/
  ι_ker : ∀ x, ι x = 0 ↔ ∃ y, x = tr (w ^ m) • y - y
  /-- the braiding of a planon with a point-like sector is the sum over the images of the planon -/
  ι_B : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S),
    B (ι p) (ι x) = frac P.n (∑ᶠ k : ℤ, P.pair a (tr ((w ^ m) ^ k) • p) x)

variable {P}

theorem pair_move (a : P.Orientation) (p : P.planonModule a) (x : S) (g : T) : P.pair a (tr g • p) x = P.pair a p (tr g⁻¹ • x) := by
  have h := P.pair_inv a g p (tr g⁻¹ • x)
  rwa [← tr_mul_smul, mul_inv_cancel, tr_one_smul] at h

theorem isLocal_pair {a : P.Orientation} {g : T} (hg : P.eta g ∉ a.1) (p : P.planonModule a) : IsLocal g (P.pair a p) := by
  intro y
  by_cases hp : p = 0
  · simp [hp]
  obtain ⟨m, hm⟩ := P.pair_local a p y g (fun i hi => by
    by_contra hne
    exact hp (Subtype.ext (P.eq_zero_of_fix hg p.2 hne (congrArg Subtype.val hi))))
  refine (Set.finite_Ioo (-(m : ℤ)) m).subset fun k hk => ?_
  rw [Set.mem_Ioo, ← abs_lt]
  by_contra h
  refine hk ?_
  have h1 := hm (-k) (by rw [abs_neg]; exact not_lt.mp h)
  rwa [pair_move, zpow_neg, inv_inv] at h1

theorem finsum_pair (a : P.Orientation) (p : P.planonModule a) (x : S) (g : T) :
    ∑ᶠ k : ℤ, P.pair a (tr (g ^ k) • p) x = trace g (P.pair a p) x := by
  unfold trace
  rw [← finsum_comp_equiv (Equiv.neg ℤ)]
  exact finsum_congr fun k => by rw [pair_move, Equiv.neg_apply, zpow_neg, inv_inv]

theorem pair_congr {a : P.Orientation} (p : P.planonModule a) {x y : S} (h : x - y ∈ P.K a) (g : T) :
    P.pair a p (tr g • x) = P.pair a p (tr g • y) := by
  rw [← sub_eq_zero, ← map_sub, ← smul_sub]
  exact (P.K a).smul_mem _ h p

theorem trace_congr {a : P.Orientation} (p : P.planonModule a) {x y : S} (h : x - y ∈ P.K a) (g : T) :
    trace g (P.pair a p) x = trace g (P.pair a p) y := finsum_congr fun k => pair_congr p h (g ^ k)

/-- The form `δ_a` of `solution.md`, (8.2), is antisymmetric (Lemma 11): `p` and `p'` are the planons with `π_a(p) = (g - 1) π_a(x)`, `π_a(p') = (g - 1) π_a(x')`. -/
theorem trace_antisymm {a : P.Orientation} {g : T} (hg : P.eta g ∉ a.1) {p p' : P.planonModule a} {x x' : S}
    (hx : (p : S) - (tr g • x - x) ∈ P.K a) (hx' : (p' : S) - (tr g • x' - x') ∈ P.K a) :
    trace g (P.pair a p) x' = - trace g (P.pair a p') x := by
  let e : ℤ → ZMod P.n := fun k => P.pair a p (tr (g ^ k) • x')
  let f : ℤ → ZMod P.n := fun k => P.pair a p' (tr (g ^ k) • x)
  have hshift : ∀ (q : P.planonModule a) (z : S) (k : ℤ),
      P.pair a q (tr (g ^ k) • (tr g • z - z)) = P.pair a q (tr (g ^ (k + 1)) • z) - P.pair a q (tr (g ^ k) • z) := by
    intro q z k
    rw [smul_sub, map_sub, ← tr_mul_smul, zpow_add_one]
  have h1 : ∀ k, e (k + 1) - e k = f (1 - k) - f (-k) := by
    intro k
    calc e (k + 1) - e k = P.pair a p (tr (g ^ k) • (p' : S)) := by rw [pair_congr p hx', hshift]
      _ = P.pair a p' (tr (g ^ (-k)) • (p : S)) := by
        have h2 := P.pair_symm a p (tr (g ^ k) • p')
        rw [pair_move, ← zpow_neg] at h2
        exact h2
      _ = f (1 - k) - f (-k) := by rw [pair_congr p' hx, hshift, neg_add_eq_sub]
  let u : ℤ → ZMod P.n := fun k => e k + f (1 - k)
  have h2 : ∀ k, u (k + 1) = u k := by
    intro k
    have h3 := h1 k
    have h4 : (1 : ℤ) - (k + 1) = -k := by ring
    change e (k + 1) + f (1 - (k + 1)) = e k + f (1 - k)
    rw [h4]
    linear_combination h3
  have h3 : ∀ k, u k = u 0 := by
    intro k
    induction k using Int.induction_on with
    | zero => rfl
    | succ i hi => rw [h2, hi]
    | pred i hi => rw [← hi, ← h2 (-(i : ℤ) - 1), sub_add_cancel]
  have hfe : {k : ℤ | e k ≠ 0}.Finite := isLocal_pair hg p x'
  have hff : {k : ℤ | f (1 - k) ≠ 0}.Finite :=
    (isLocal_pair hg p' x).preimage (f := fun k : ℤ => 1 - k) (fun a _ b _ hab => by simpa using hab)
  obtain ⟨k, -, hk⟩ := (Set.infinite_univ (α := ℤ)).exists_notMem_finite (hfe.union hff)
  have h4 : u 0 = 0 := by
    simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at hk
    rw [← h3 k]
    change e k + f (1 - k) = 0
    rw [hk.1, hk.2, add_zero]
  have h5 : ∀ k, e k = - f (1 - k) := fun k => eq_neg_of_add_eq_zero_left ((h3 k).trans h4)
  change ∑ᶠ k, e k = - ∑ᶠ k, f k
  rw [← finsum_comp_equiv (Equiv.subLeft (1 : ℤ)) (f := f), ← finsum_neg_distrib]
  exact finsum_congr h5

/-- a transverse translation fixes no nonzero element of `Q` -/
theorem eq_zero_of_tr_Q {g : T} (hg : ∀ a : P.Orientation, P.eta g ∉ a.1) {q : P.Q} (h : tr g • q - q = 0) : q = 0 := by
  funext a
  obtain ⟨x, hx⟩ := (P.K a).mkQ_surjective (q a)
  have h1 : tr g • q a - q a = 0 := congrFun h a
  rw [← hx, ← map_smul, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h1
  rw [← hx, Submodule.mkQ_apply, Pi.zero_apply, Submodule.Quotient.mk_eq_zero]
  exact P.mem_K_of_transverse a (hg a) h1

theorem π_injective (hP : P.PlanonModular) : Function.Injective P.π := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro x hx
  refine (P.coreData hP).modular x fun a => ?_
  have := congrFun hx a
  change (P.K a).mkQ x = 0 at this
  rwa [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at this

/-- a transverse translation fixes no nonzero element of `S` -/
theorem eq_zero_of_tr (hP : P.PlanonModular) {g : T} (hg : ∀ a : P.Orientation, P.eta g ∉ a.1) {x : S} (h : tr g • x - x = 0) : x = 0 := by
  refine π_injective hP ((eq_zero_of_tr_Q hg ?_).trans (map_zero _).symm)
  rw [← map_smul, ← map_sub, h, map_zero]

theorem sum_tr (g : T) (m : ℕ) {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M] (y : M) :
    ∑ j ∈ Finset.range m, tr (g ^ j) • (tr g • y - y) = tr (g ^ m) • y - y := by
  have h := Finset.sum_range_sub (fun j => tr (g ^ j) • y) m
  simp only [pow_zero, tr_one_smul] at h
  rw [← h]
  exact Finset.sum_congr rfl fun j _ => by rw [smul_sub, ← tr_mul_smul, pow_succ]

/-- planons of the same orientation: the sum of the pairings with all translates is symmetric -/
theorem trace_pair_comm (a : P.Orientation) (p p' : P.planonModule a) (g : T) : trace g (P.pair a p) (p' : S) = trace g (P.pair a p') (p : S) := by
  unfold trace
  rw [← finsum_comp_equiv (Equiv.neg ℤ)]
  refine finsum_congr fun k => ?_
  have h1 : P.pair a p (tr (g ^ (-k)) • (p' : S)) = P.pair a (tr (g ^ k) • p) p' := by rw [pair_move, zpow_neg]
  have h2 : P.pair a (tr (g ^ k) • p) p' = P.pair a p' ((tr (g ^ k) • p : P.planonModule a) : S) := P.pair_symm a (tr (g ^ k) • p) p'
  exact h1.trans h2

namespace Compactification

variable {w : T} {m : ℕ} {X : Type*} (κ : P.Compactification w m X)

theorem e_iterate {M : X} (hM : κ.τ M = M) (j : ℕ) (x : S) : κ.e M (tr (w ^ j) • x) = κ.e M x := by
  induction j with
  | zero => rw [pow_zero, tr_one_smul]
  | succ j ih =>
    rw [pow_succ', tr_mul_smul, ← ih]
    conv_lhs => rw [← hM]
    exact κ.e_tr M _

/-- A `w`-periodic anyon sees each of the `m` periods of an array with the same phase; so it sees nothing if `n ∣ m`. -/
theorem e_periodic {M : X} (hM : κ.τ M = M) (hn : P.n ∣ m) (p : S) : κ.e M (∑ j ∈ Finset.range m, tr (w ^ j) • p) = 0 := by
  have h1 : m • p = 0 := by
    obtain ⟨k, hk⟩ := hn
    rw [hk, mul_nsmul, P.n_smul, smul_zero]
  rw [map_sum, Finset.sum_congr rfl fun j _ => κ.e_iterate hM j p, Finset.sum_const, Finset.card_range, ← map_nsmul, h1, map_zero]

theorem e_planon {a : P.Orientation} {p : S} (hp : p ∈ P.planonModule a) (x : S) (M : X) :
    κ.e (κ.fuse M x) p = κ.e M p + frac P.n (trace (w ^ m) (P.pair a ⟨p, hp⟩) x) := by
  rw [← finsum_pair]; exact κ.e_fuse a ⟨p, hp⟩ x M

/-- for a sum `p` of planons, `e (M · x) p - e M p` is additive in `x` and does not depend on `M` -/
theorem exists_form (hW : ∀ a : P.Orientation, P.eta (w ^ m) ∉ a.1) {p : S} (hp : p ∈ ⨆ a, P.planonModule a) :
    ∃ g : S →+ QZ, ∀ M x, κ.e (κ.fuse M x) p = κ.e M p + g x := by
  refine Submodule.iSup_induction (motive := fun p => ∃ g : S →+ QZ, ∀ M x, κ.e (κ.fuse M x) p = κ.e M p + g x) _ hp (fun a p hp => ?_)
    ⟨0, fun M x => by rw [map_zero, map_zero, AddMonoidHom.zero_apply, add_zero]⟩ ?_
  · exact ⟨(frac P.n).comp (AddMonoidHom.mk' (trace (w ^ m) (P.pair a ⟨p, hp⟩)) (trace_add (isLocal_pair (hW a) _))), fun M x => κ.e_planon hp x M⟩
  · rintro p p' ⟨g, hg⟩ ⟨g', hg'⟩
    refine ⟨g + g', fun M x => ?_⟩
    rw [map_add, map_add, hg, hg', AddMonoidHom.add_apply]; abel

/-- **Proposition 13(1).**  Let `w` be a translation that lies in none of the planes and acts trivially on `D = Q / π(Σ S_a)`, let `n` divide `m`, and suppose that identifying `w ^ m` with the
identity gives a two-dimensional system in which every anyon is the product of a `w`-periodic one and one that comes from a point-like sector.
Then `C ≅ Hom(W₁, ℚ/ℤ)`. -/
theorem _root_.PC4933.PTheory.constraint_group_dual_of_compactification [Nonempty X] (hP : P.PlanonModular) (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1)
    (hD : ∀ q : P.Q, ∃ p ∈ ⨆ a, P.planonModule a, P.π p = tr w • q - q) (hm : 0 < m) (hn : P.n ∣ m)
    (κ : P.Compactification w m X) (hU : ∀ M : X, ∃ (M₀ : X) (z : S), κ.τ M₀ = M₀ ∧ κ.fuse M₀ z = M) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have := P.fg
  let D := P.coreData hP
  have hW : ∀ a : P.Orientation, P.eta (w ^ m) ∉ a.1 := fun a => D.tv_pow a w (hw a) m hm
  have hfD := D.finite_D P.n_pos P.n_smul
  have hC : Finite P.C := D.finite_C hfD
  have hW₁ : Finite P.W₁ := D.finite_W hfD
  -- `c q ∈ S` with `π (c q) = (w - 1) q`, and `cW q` with `π (cW q) = (w ^ m - 1) q`
  obtain ⟨c, hc, -⟩ := exists_connect (τ := w) P.π (π_injective hP) (fun q => by
    obtain ⟨p, -, hp⟩ := hD q
    exact ⟨p, hp⟩)
  let cW : P.Q →+ S := AddMonoidHom.mk' (fun q => ∑ j ∈ Finset.range m, tr (w ^ j) • c q) (fun q q' => by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun j _ => by rw [map_add, smul_add])
  have hcW : ∀ q, P.π (cW q) = tr (w ^ m) • q - q := by
    intro q
    refine Eq.trans ?_ (sum_tr w m q)
    change P.π (∑ j ∈ Finset.range m, tr (w ^ j) • c q) = _
    rw [map_sum]
    exact Finset.sum_congr rfl fun j _ => by rw [map_smul, hc]
  have hK : ∀ (q : P.Q) (b : P.Orientation) (x : S), (P.K b).mkQ x = q b → cW q - (tr (w ^ m) • x - x) ∈ P.K b := by
    intro q b x hx
    have h1 : (P.K b).mkQ (cW q) = tr (w ^ m) • q b - q b := congrFun (hcW q) b
    rw [← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply, map_sub, h1, map_sub, map_smul, hx, sub_self]
  have hcS : ∀ q, cW q ∈ ⨆ a, P.planonModule a := by
    intro q
    obtain ⟨p, hp, hpq⟩ := hD q
    have h1 : c q ∈ ⨆ a, P.planonModule a := by rwa [show c q = p from π_injective hP ((hc q).trans hpq.symm)]
    change ∑ j ∈ Finset.range m, tr (w ^ j) • c q ∈ ⨆ a, P.planonModule a
    exact Submodule.sum_mem (⨆ a, P.planonModule a) fun j _ => Submodule.smul_mem (⨆ a, P.planonModule a) (tr (w ^ j)) h1
  -- `F q x` is the phase of the neutral array of `q` with the point-like sector `x`
  let M₁ : X := Classical.arbitrary X
  let F : P.Q →+ (S →+ QZ) := AddMonoidHom.mk' (fun q => AddMonoidHom.mk' (fun x => κ.e (κ.fuse M₁ x) (cW q) - κ.e M₁ (cW q)) (fun x x' => by
      obtain ⟨g, hg⟩ := κ.exists_form hW (hcS q)
      simp only [hg, add_sub_cancel_left, map_add]))
    (fun q q' => AddMonoidHom.ext fun x => by
      change κ.e (κ.fuse M₁ x) (cW (q + q')) - κ.e M₁ (cW (q + q')) = (κ.e (κ.fuse M₁ x) (cW q) - κ.e M₁ (cW q)) + (κ.e (κ.fuse M₁ x) (cW q') - κ.e M₁ (cW q'))
      rw [map_add, map_add, map_add]; abel)
  have hF : ∀ q x M, κ.e (κ.fuse M x) (cW q) = κ.e M (cW q) + F q x := by
    intro q x M
    obtain ⟨g, hg⟩ := κ.exists_form hW (hcS q)
    have h1 : F q x = g x := by
      change κ.e (κ.fuse M₁ x) (cW q) - κ.e M₁ (cW q) = g x
      rw [hg, add_sub_cancel_left]
    rw [hg, h1]
  have hFp : ∀ (a : P.Orientation) (q : P.Q) (h : cW q ∈ P.planonModule a) (x : S), F q x = frac P.n (trace (w ^ m) (P.pair a ⟨cW q, h⟩) x) := by
    intro a q h x
    change κ.e (κ.fuse M₁ x) (cW q) - κ.e M₁ (cW q) = _
    rw [κ.e_planon h, add_sub_cancel_left]
  -- trivial arrays detect nothing (property (A))
  have hF1 : ∀ q ∈ LinearMap.range P.π, F q = 0 := by
    rintro _ ⟨s, rfl⟩
    have h1 : cW (P.π s) = tr (w ^ m) • s - s := π_injective hP (by rw [hcW, map_sub, map_smul])
    ext x
    change κ.e (κ.fuse M₁ x) (cW (P.π s)) - κ.e M₁ (cW (P.π s)) = 0
    rw [h1, map_sub, map_sub, κ.e_per, κ.e_per, sub_self, sub_self, sub_self]
  -- an array of planons of one orientation
  have hsingle : ∀ (a : P.Orientation) (x : S), cW (Pi.single a ((P.K a).mkQ x)) ∈ P.planonModule a := by
    intro a x
    refine (D.mem_Sa_iff a _).mpr fun b hb => ?_
    have h1 := hK (Pi.single a ((P.K a).mkQ x)) b 0 (by rw [Pi.single_eq_of_ne hb, map_zero])
    rwa [smul_zero, sub_zero, sub_zero] at h1
  -- neutral arrays do not detect planons
  have hF2 : ∀ q, ∀ x ∈ ⨆ a, P.planonModule a, F q x = 0 := by
    intro q x hx
    refine Submodule.iSup_induction (motive := fun x => F q x = 0) _ hx (fun b p hp => ?_) (map_zero _) (fun x y hx hy => by rw [map_add, hx, hy, add_zero])
    rw [← Finset.univ_sum_single q, map_sum, AddMonoidHom.finsetSum_apply]
    refine Finset.sum_eq_zero fun a _ => ?_
    obtain ⟨y, hy⟩ := (P.K a).mkQ_surjective (q a)
    rw [← hy, hFp a _ (hsingle a y)]
    by_cases hab : a = b
    · subst hab
      rw [trace_pair_comm a ⟨_, hsingle a y⟩ ⟨p, hp⟩, trace_congr _ (hK _ a y (by rw [Pi.single_eq_same])), trace_sub_eq_zero (isLocal_pair (hW a) _), map_zero]
    · have h1 : p ∈ P.K a := (D.mem_Sa_iff b p).mp hp a hab
      rw [trace_congr (y := 0) _ (by rw [sub_zero]; exact h1)]
      unfold trace
      rw [finsum_eq_zero_of_forall_eq_zero fun k => by rw [smul_zero, map_zero], map_zero]
  -- neutral arrays that detect nothing are trivial (property (B))
  have hF3 : ∀ q, F q = 0 → q ∈ LinearMap.range P.π := by
    intro q hq
    have h1 : ∀ M, κ.e M (cW q) = 0 := by
      intro M
      obtain ⟨M₀, z, hM, rfl⟩ := hU M
      rw [hF, hq, AddMonoidHom.zero_apply, add_zero]
      exact κ.e_periodic hM hn (c q)
    obtain ⟨y, hy⟩ := κ.detect _ h1
    refine ⟨y, (sub_eq_zero.mp (eq_zero_of_tr_Q hW ?_)).symm⟩
    rw [smul_sub, sub_sub_sub_comm, ← hcW, hy, map_sub, map_smul, sub_self]
  -- a sector that no neutral array detects is a sum of planons
  have hF4 : ∀ x, (∀ q, F q x = 0) → x ∈ ⨆ a, P.planonModule a := by
    intro x hx
    have h1 : ∀ a : P.Orientation, ∃ s ∈ P.planonModule a, x - s ∈ P.K a := by
      intro a
      obtain ⟨s, hs⟩ := hF3 (Pi.single a ((P.K a).mkQ x)) (by
        ext y
        have h2 := hx (Pi.single a ((P.K a).mkQ y))
        rw [hFp a _ (hsingle a y)] at h2
        have h3 := trace_antisymm (hW a) (p := ⟨_, hsingle a x⟩) (p' := ⟨_, hsingle a y⟩) (hK _ a x (by rw [Pi.single_eq_same])) (hK _ a y (by rw [Pi.single_eq_same]))
        rw [hFp a _ (hsingle a x), h3, map_neg, h2, neg_zero, AddMonoidHom.zero_apply])
      have h3 : ∀ b, (P.K b).mkQ s = (Pi.single a ((P.K a).mkQ x) : P.Q) b := fun b => congrFun hs b
      refine ⟨s, (D.mem_Sa_iff a s).mpr fun b hb => ?_, ?_⟩
      · have h4 := h3 b
        rwa [Pi.single_eq_of_ne hb, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h4
      · have h4 := h3 a
        rw [Pi.single_eq_same] at h4
        rw [← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply, map_sub, h4, sub_self]
    choose s hs hs' using h1
    have h5 : x = ∑ a, s a := by
      refine sub_eq_zero.mp (D.modular _ fun b => ?_)
      rw [← Finset.add_sum_erase _ _ (Finset.mem_univ b), ← sub_sub]
      exact Submodule.sub_mem _ (hs' b) (Submodule.sum_mem _ fun a ha => (D.mem_Sa_iff a _).mp (hs a) b (Finset.ne_of_mem_erase ha).symm)
    rw [h5]
    exact Submodule.sum_mem _ fun a _ => Submodule.mem_iSup_of_mem a (hs a)
  -- the two injections and counting
  let F₀ : P.Q →+ (P.W₁ →+ QZ) := AddMonoidHom.mk' (fun q => QuotientAddGroup.lift (⨆ a, P.planonModule a).toAddSubgroup (F q) (hF2 q)) (fun q q' => by
    ext z
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ z
    exact DFunLike.congr_fun (map_add F q q') x)
  let F₁ : P.C →+ (P.W₁ →+ QZ) := QuotientAddGroup.lift (LinearMap.range P.π).toAddSubgroup F₀ (fun q hq => by
    ext z
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ z
    exact DFunLike.congr_fun (hF1 q hq) x)
  have hF₁ : Function.Injective F₁ := by
    refine (injective_iff_map_eq_zero F₁).mpr fun z hz => ?_
    obtain ⟨q, rfl⟩ := Submodule.mkQ_surjective _ z
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact hF3 q (AddMonoidHom.ext fun x => DFunLike.congr_fun hz ((⨆ a, P.planonModule a).mkQ x))
  let G : S → (P.C →+ QZ) := fun x => QuotientAddGroup.lift (LinearMap.range P.π).toAddSubgroup (F.flip x) (fun q hq => DFunLike.congr_fun (hF1 q hq) x)
  have hG : ∀ x y, G x = G y → x - y ∈ ⨆ a, P.planonModule a := by
    intro x y hxy
    refine hF4 _ fun q => ?_
    have h1 : F q x = F q y := DFunLike.congr_fun hxy ((LinearMap.range P.π).mkQ q)
    rw [map_sub, h1, sub_self]
  obtain ⟨eC⟩ := dual_equiv P.C
  obtain ⟨eW⟩ := dual_equiv P.W₁
  have hfC : Finite (P.C →+ QZ) := Finite.of_equiv _ eC.symm.toEquiv
  have hfW : Finite (P.W₁ →+ QZ) := Finite.of_equiv _ eW.symm.toEquiv
  have h1 : Nat.card P.W₁ ≤ Nat.card P.C := by
    rw [← Nat.card_congr eC.toEquiv]
    refine Nat.card_le_card_of_injective (fun z : P.W₁ => G z.out) fun z z' hzz => ?_
    have h2 := hG _ _ hzz
    rw [← Submodule.Quotient.mk_eq_zero, Submodule.Quotient.mk_sub, sub_eq_zero] at h2
    rwa [show (Submodule.Quotient.mk z.out : P.W₁) = z from Quotient.out_eq' z, show (Submodule.Quotient.mk z'.out : P.W₁) = z' from Quotient.out_eq' z'] at h2
  let e := AddEquiv.ofBijective F₁ (hF₁.bijective_of_nat_card_le (by rw [Nat.card_congr eW.toEquiv]; exact h1))
  exact ⟨hfin, hC, hW₁, ⟨e⟩, ⟨e.trans eW⟩⟩

end Compactification

namespace AbelianCompactification

variable {w : T} {m : ℕ} {A : Type*} [AddCommGroup A] (κ : P.AbelianCompactification w m A)

theorem ι_pow (j : ℕ) (x : S) : κ.ι (tr (w ^ j) • x) = κ.τ^[j] (κ.ι x) := by
  induction j with
  | zero => rw [pow_zero, tr_one_smul]; rfl
  | succ j ih => rw [pow_succ', tr_mul_smul, κ.ι_tr, ih, Function.iterate_succ_apply']

theorem τ_iterate_B (j : ℕ) (a b : A) : κ.B (κ.τ^[j] a) (κ.τ^[j] b) = κ.B a b := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', κ.τ_B, ih]

/-- An anyon `M` that differs from its translate by a point-like sector is the sum of a `w`-periodic one and one that comes from `S`. -/
theorem exists_periodic (hP : P.PlanonModular) (hW : ∀ a : P.Orientation, P.eta (w ^ m) ∉ a.1) {M : A} (hM : ∃ y, κ.τ M - M = κ.ι y) :
    ∃ z, κ.τ (M - κ.ι z) = M - κ.ι z := by
  obtain ⟨y, hy⟩ := hM
  have h1 : κ.ι (∑ j ∈ Finset.range m, tr (w ^ j) • y) = 0 := by
    rw [map_sum]
    have h2 : ∀ j ∈ Finset.range m, κ.ι (tr (w ^ j) • y) = κ.τ^[j + 1] M - κ.τ^[j] M := by
      intro j _
      rw [κ.ι_pow, ← hy, Function.iterate_succ_apply]
      exact iterate_map_sub κ.τ j (κ.τ M) M
    rw [Finset.sum_congr rfl h2, Finset.sum_range_sub (fun j => κ.τ^[j] M), κ.τ_pow]
    exact sub_self M
  obtain ⟨z, hz⟩ := (κ.ι_ker _).mp h1
  have h3 : y = tr w • z - z := by
    refine sub_eq_zero.mp (eq_zero_of_tr hP hW ?_)
    rw [← sum_tr]
    have h4 : ∀ j ∈ Finset.range m, tr (w ^ j) • (tr w • (y - (tr w • z - z)) - (y - (tr w • z - z)))
        = tr w • (tr (w ^ j) • y - tr (w ^ j) • (tr w • z - z)) - (tr (w ^ j) • y - tr (w ^ j) • (tr w • z - z)) := by
      intro j _
      rw [smul_sub (tr (w ^ j)) (tr w • _), smul_comm (tr (w ^ j)) (tr w), smul_sub (tr (w ^ j)) y]
    rw [Finset.sum_congr rfl h4, Finset.sum_sub_distrib, ← Finset.smul_sum, Finset.sum_sub_distrib, hz, sum_tr, sub_self, smul_zero, sub_zero]
  refine ⟨z, ?_⟩
  rw [map_sub, ← κ.ι_tr, sub_eq_sub_iff_sub_eq_sub, hy, h3, map_sub]

theorem ι_per (x : S) : κ.ι (tr (w ^ m) • x) = κ.ι x := by
  rw [← sub_eq_zero, ← map_sub]; exact (κ.ι_ker _).mpr ⟨x, rfl⟩

/-- a system with abelian anyons is a special case of `Compactification` -/
def toCompactification : P.Compactification w m A where
  fuse M x := M + κ.ι x
  τ := κ.τ
  e M := (κ.B.flip M).comp κ.ι
  e_tr M x := by
    change κ.B (κ.ι (tr w • x)) (κ.τ M) = κ.B (κ.ι x) M
    rw [κ.ι_tr, κ.τ_B]
  e_per M x := by
    change κ.B (κ.ι (tr (w ^ m) • x)) M = κ.B (κ.ι x) M
    rw [κ.ι_per]
  e_fuse a p x M := by
    change κ.B (κ.ι p) (M + κ.ι x) = κ.B (κ.ι p) M + _
    rw [map_add, κ.ι_B]
  detect x h := (κ.ι_ker x).mp (κ.nondeg _ h)

/-- **Proposition 13(2).**  All anyons are abelian, and every anyon differs from its translate by `w` only by a point-like sector. -/
theorem _root_.PC4933.PTheory.constraint_group_dual_of_abelian (hP : P.PlanonModular) (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1)
    (hD : ∀ q : P.Q, ∃ p ∈ ⨆ a, P.planonModule a, P.π p = tr w • q - q) (hm : 0 < m) (hn : P.n ∣ m)
    (κ : P.AbelianCompactification w m A) (hU : ∀ M : A, ∃ y : S, κ.τ M - M = κ.ι y) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) := by
  have hW : ∀ a : P.Orientation, P.eta (w ^ m) ∉ a.1 := fun a => (P.coreData hP).tv_pow a w (hw a) m hm
  refine PTheory.constraint_group_dual_of_compactification hP hw hD hm hn κ.toCompactification fun M => ?_
  obtain ⟨z, hz⟩ := κ.exists_periodic hP hW (hU M)
  exact ⟨M - κ.ι z, z, hz, sub_add_cancel M (κ.ι z)⟩

/-- the same two-dimensional system, seen as a compactification for the translation `t ^ r` -/
def pow {t : T} {N : ℕ} (κ : P.AbelianCompactification t N A) (r m : ℕ) (h : r * m = N) : P.AbelianCompactification (t ^ r) m A where
  B := κ.B
  symm := κ.symm
  nondeg := κ.nondeg
  τ :=
    { toFun := κ.τ^[r]
      invFun := κ.τ.symm^[r]
      left_inv := Function.LeftInverse.iterate κ.τ.left_inv r
      right_inv := Function.RightInverse.iterate κ.τ.right_inv r
      map_add' := iterate_map_add κ.τ r }
  τ_B := κ.τ_iterate_B r
  τ_pow a := by
    change (κ.τ^[r])^[m] a = a
    rw [← Function.iterate_mul, h, κ.τ_pow]
  ι := κ.ι
  ι_tr x := κ.ι_pow r x
  ι_ker x := by rw [← pow_mul, h]; exact κ.ι_ker x
  ι_B a p x := by rw [← pow_mul, h]; exact κ.ι_B a p x

/-- If the group of anyons modulo those from `S` has at most `K` elements, then `t ^ r` acts trivially on it for every multiple `r` of `K!`. -/
theorem exists_sub_eq {t : T} {N : ℕ} (κ : P.AbelianCompactification t N A) {K r : ℕ} (h0 : κ.ι.range.index ≠ 0) (hK : κ.ι.range.index ≤ K) (hr : K.factorial ∣ r) (M : A) :
    ∃ y, κ.τ^[r] M - M = κ.ι y := by
  classical
  let X := A ⧸ κ.ι.range
  have : Finite X := @AddSubgroup.finite_quotient_of_finiteIndex _ _ κ.ι.range ⟨h0⟩
  have : Fintype X := Fintype.ofFinite _
  let σ : X →+ X := QuotientAddGroup.map _ _ κ.τ.toAddMonoidHom (by
    rintro _ ⟨x, rfl⟩
    exact ⟨tr t • x, κ.ι_tr x⟩)
  have hσ : Function.Surjective σ := by
    intro z
    obtain ⟨a, rfl⟩ := QuotientAddGroup.mk_surjective z
    exact ⟨QuotientAddGroup.mk (κ.τ.symm a), congrArg _ (κ.τ.apply_symm_apply a)⟩
  let s : Equiv.Perm X := Equiv.ofBijective σ (Finite.injective_iff_bijective.mp (Finite.injective_iff_surjective.mpr hσ))
  have hs : s ^ r = 1 := by
    have h1 : (Fintype.card X).factorial ∣ r := by
      refine (Nat.factorial_dvd_factorial ?_).trans hr
      rw [← Nat.card_eq_fintype_card]; exact hK
    obtain ⟨k, rfl⟩ := h1
    rw [pow_mul, ← Fintype.card_perm, pow_card_eq_one, one_pow]
  have h2 : ∀ j, (QuotientAddGroup.mk (κ.τ^[j] M) : X) = (s ^ j) (QuotientAddGroup.mk M) := by
    intro j
    induction j with
    | zero => rfl
    | succ j ih => rw [Function.iterate_succ_apply', pow_succ', Equiv.Perm.mul_apply, ← ih]; rfl
  have h3 := h2 r
  rw [hs, Equiv.Perm.one_apply, QuotientAddGroup.eq_iff_sub_mem] at h3
  obtain ⟨y, hy⟩ := h3
  exact ⟨y, hy.symm⟩

/-- **Proposition 13(3).**  Let `t` be a translation that lies in none of the planes, and suppose that for some `K` and for lengths `N` divisible by any given number, identifying `t ^ N` with the
identity gives a two-dimensional system of abelian anyons with nondegenerate braiding in which the anyons modulo those from point-like sectors form a group of at most `K` elements.
Then `C ≅ Hom(W₁, ℚ/ℤ)`. -/
theorem _root_.PC4933.PTheory.constraint_group_dual_of_bounded (hP : P.PlanonModular) (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1) (K : ℕ)
    (h : ∀ r : ℕ, 0 < r → ∃ N : ℕ, 0 < N ∧ r ∣ N ∧ ∃ (A : Type*) (_ : AddCommGroup A) (κ : P.AbelianCompactification t N A), κ.ι.range.index ≠ 0 ∧ κ.ι.range.index ≤ K) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have := P.fg
  let D := P.coreData hP
  have hfD : Finite (P.Q ⧸ Submodule.map P.π (⨆ a, P.planonModule a)) := D.finite_D P.n_pos P.n_smul
  obtain ⟨j, hj, hjD⟩ := CoreData.exists_pow_trivial t (P.Q ⧸ Submodule.map P.π (⨆ a, P.planonModule a))
  have hr0 : 0 < j * K.factorial := Nat.mul_pos hj K.factorial_pos
  obtain ⟨N, hN, ⟨k, hk⟩, A, _, κ, h0, hK⟩ := h (j * K.factorial * P.n) (Nat.mul_pos hr0 P.n_pos)
  have hk0 : 0 < P.n * k := by
    rcases Nat.eq_zero_or_pos (P.n * k) with h1 | h1
    · rw [mul_assoc, h1, mul_zero] at hk; omega
    · exact h1
  let κ' := κ.pow (j * K.factorial) (P.n * k) (by rw [hk]; ring)
  refine PTheory.constraint_group_dual_of_abelian hP (fun a => D.tv_pow a t (ht a) _ hr0) (fun q => ?_) hk0 (Dvd.intro k rfl) κ'
    (fun M => κ.exists_sub_eq h0 hK (Dvd.intro_left j rfl) M)
  have h1 : ∀ i : ℕ, ∀ z : P.Q ⧸ Submodule.map P.π (⨆ a, P.planonModule a), tr (t ^ (j * i)) • z = z := by
    intro i z
    induction i with
    | zero => rw [mul_zero, pow_zero, tr_one_smul]
    | succ i ih => rw [mul_add, mul_one, pow_add, tr_mul_smul, hjD, ih]
  have h2 := h1 K.factorial (Submodule.mkQ _ q)
  rw [← map_smul, ← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h2
  obtain ⟨p, hp, hpq⟩ := h2
  exact ⟨p, hp, hpq⟩

end AbelianCompactification

end PTheory

end PC4933
