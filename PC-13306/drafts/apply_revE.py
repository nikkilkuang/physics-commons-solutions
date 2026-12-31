"""Repairs of Section 8 after review E (objections 7 and 8): drafts/section8_v1_reviewed_by_E.md -> drafts/section8_draft.md. The other repairs concern apply_section8.py and apply_section8_readme.py."""
s=open('drafts/section8_v1_reviewed_by_E.md',encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:100]); s=s.replace(a,b)
sub("- a second proof of the Theorem. It uses Section 1, Steps 1–4 of Section 3 (up to Lemma 3.6),","- a second proof of the Theorem. It uses Section 1, hypothesis (H0) of Section 2, Steps 1–4 of Section 3 (up to Lemma 3.6),")
sub("We check (Q) for z^δ with r₀/2 in place of r₀ and ω = ω(δ); A₀ depends on z⁰, V and φ. (Q0):","We check (Q) for z^δ with r₀/2 in place of r₀ and ω = ω(δ); A₀ depends on z⁰, V and φ, and δ^(2/3) ≤ r₀/2 for small δ. (Q0):")
sub("We check (Q) with r₀/4 in place of r₀, δ = δ_k, b = b_k, ω = ω_k and A₀ independent of k.","We check (Q) with r₀/4 in place of r₀, δ = δ_k, b = b_k, ω = ω_k and A₀ independent of k. By (4.2), δ_k^(2/3) ≤ x_k/4 ≤ r₀/32 < r₀/4.")
open('drafts/section8_draft.md','w',encoding='utf-8').write(s); print('written',len(s))
