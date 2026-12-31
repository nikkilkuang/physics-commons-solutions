"""Insert the remark on opposite-sign contacts after the statement of the Theorem (draft copy)."""
import sys
p=sys.argv[1]; s=open(p).read()
old="**Idea.** Near a contact there are places"
new="""**Remark (the same-sign contact is what causes the failure).** For the data covered by Theorem 1.6, which include exterior contacts with θ₁θ₂ < 0, neither (a) nor (b) can occur. Existence is Theorem 1.6. For
the norm, the proof of Proposition 5.2 in [JZ] (with Lemma 5.1 and Proposition 4.7 there) gives sup_{[0,T₀]} L(zᵗ) ≤ M₀ with T₀ > 0 and M₀ depending only on α, |θ|, L(z⁰) and an upper bound for the areas. Here
L ≥ 2‖z‖²_Ḣ² is the functional (1.11) of [JZ]; it contains the distance between two patches in exterior position only if θ₁θ₂ > 0. So for θ₁θ₂ < 0, L is bounded along every sequence of pairs with disjoint interiors that converges
in H² to a touching pair, and the Ḣ² norms of the solutions stay bounded on a common time interval. (Read off from [JZ], not re-proved here, and not used below.)

**Idea.** Near a contact there are places"""
assert s.count(old)==1; open(p,'w').write(s.replace(old,new)); print('remark inserted')
