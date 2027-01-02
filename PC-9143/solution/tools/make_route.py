"""Extract of solution.md: a complete proof of Theorem 1 by the shortest route (Part I), and what is needed in addition for Theorem 6 (Part II).

Usage: python3 make_route.py solution.md short_proof.md
The passages are copied from solution.md without any change and in the order in which they are needed. Added are only the title with the introduction, the
headings of the two parts and of the four passages, and the notes in brackets; some passages begin or end in the middle of a line (a passage which begins
in the middle of a sentence is marked by three dots). The anchors below are checked: each has to occur exactly once.
"""
import sys

L = open(sys.argv[1], encoding='utf-8').read().split('\n')
NOTE = '''# A short version of the proof of Theorem 1

This file is an extract of `solution.md`, made by `tools/make_route.py`; the text is unchanged, and the numbers of sections, statements and formulas are
those of `solution.md`, which remains the authoritative version. Part I is a complete proof of Theorem 1, given the quoted facts of §1.3. Part II contains
what is needed in addition for Theorem 6. Omitted are the second half of §0 (answer to the question, structure of the proof), §4 with Appendix B (a first
proof of the reduction to an open quantum map, by the theorems of [NSZ11]; the four passages of it that are used here are included), §7 (relation to
earlier results), §§8.5–8.8 (the first proof of Theorem 6; two passages are included), §§8.9–8.11 (general ends, counterexamples), D.10 (remarks) and
Appendices A and C. Where the text refers to these parts, the reference is not needed for the proof. In §§5 and 6, (R1)–(R3) mean (1)–(3) of Proposition
D; the parameter M, also in §8.1, belongs to the first proof. In §6 the last paragraph is the proof; of the two paragraphs before it only the reductions are used (the
normalization, 𝒫(1) < 0, the Poincaré section, K₀ compact, R₁ arbitrary), the rest describes the first proof.

*Order of the argument.* Negative pressure makes K_E topologically one-dimensional (§2, Proposition 2), so there is a Poincaré section (Lemma 2.2). §3
studies the return map F: its pressure, coverings of the trapped set with every exponent s > s₀ (Lemma 3.5), and s₀ ≤ d (Lemma 3.7). Proposition D in
Appendix D reduces the problem to this map: after the normalization of §1.2 the resonances hζ, with their multiplicities, are among the zeros of
det(I−𝐌(ζ)), where 𝐌(ζ) = V_hOp(b_ζ)+O(h^∞), V_h quantizes F and |b_ζ| ≤ e^{−Im ζ t_ret}+Ch. Theorem 5 in §5 shows that this determinant has at most
Ch^{−s₀+ε₀} zeros in the box, and §6 puts this together. For other ends (Part II) the resolvent of the operator with absorption is glued from the one for
a surface with Euclidean ends and the resolvent of a nontrapping surface with the given ends (D.9); the rest of the proof is unchanged.
'''
out = [NOTE]


def one(s, start=0):
    hit = [i for i in range(start, len(L)) if s in L[i]]
    assert len(hit) == 1 or (start and hit), (s, [h + 1 for h in hit])
    return hit[0]


def put(a, b, head=None, tail=None, note=None, pre=''):
    """Copies the lines a..b-1. head: the first line is copied from this text on, with pre before it; tail: the last line is copied
    up to the end of this text."""
    x = L[a:b]
    while not x[-1].strip():
        x = x[:-1]
    if head:
        x[0] = pre + x[0][x[0].index(head):]
    if tail:
        x[-1] = x[-1][:x[-1].index(tail) + len(tail)]
    if note:
        out.append(f'\n[From {note}]\n')
    out.append('')
    out.extend(x)


def passage(start, end, note, after=None, tail=None, pre=''):
    """From the line with the text start to the line with the text end (both included)."""
    a = one(start, one(after) if after else 0)
    put(a, one(end, a) + 1, head=start, tail=tail or end, note=note, pre=pre)


s1, s4, s5, s7, s8 = (one(t) for t in ('## 1. Conventions and quoted facts', '## 4. Reduction to an open quantum map', '## 5. The counting theorem',
                                        '## 7. Relation to earlier results', '## 8. Other ends: conic'))
dd, d9, d10, ref = (one(t) for t in ('## Appendix D. A direct proof', '**D.9 The ends of §8.**', '**D.10 Remarks.**', '## References'))
out.append('\n# Part I. Theorem 1')
put(one('## 0. Result'), one('**Answer to the question of PC-9143.**'))
put(s1, s4)
s6 = one('## 6. Proof of Theorem 1')
put(s5, s6)
out.append('\n' + L[s6] + '\n\n[Here the proof is the last paragraph of this section. Of the two paragraphs before it only the reductions are used: the normalization, 𝒫(1) < 0, the '
           'Poincaré section, K₀ compact, R₁ arbitrary. The rest describes the first proof.]')
put(s6 + 1, s7)
out.append('\n## Four passages of §4 and Appendix B that are used in Appendix D')
passage('(4.1)  K_j(0)^∗C_ζK_j(0)v', '= ∫c(m,0)dm.', '§4.2; only the second equality is used, with any symbol c ∈ C_c^∞ in place of ĉ_ζ')
passage('let a ∈ S(1), f ∈ C_c^∞(ℝ) and η > 0 be such that', 'vanishes by Stokes\' theorem.', "§4.3, the argument for (4.3). Here Q' = Op(q') is self-adjoint, q' ∈ S(1), q' = q+O(h^{1−}). In D.6 it is "
        "used with Op(q₀), q₀, χ for Q', q, a and with the function f named there, for which I−Π = f(Op(q₀))(I−Π); so Op(χ)(I−Π) = O(h^∞)", after="(4.3)  Op(a₁)(1−Π') = O(h^∞)", pre='… ')
put(one('**(b) The scaled operator.**'), one('**(c) Damping away from the trapped set.**'), note='Appendix B; used in D.2 with P_ω and y_τ for P_θ and ψ_τ. '
    'The choice θ = M₁h log(1/h) and the statements on E_{−+}, E_±, R_± and (R1) belong to the first proof')
a = one('*Symbols without an expansion in powers of h.* In the second part')
put(a, one('*Cutoffs.* Functions', a), note='Appendix B, (d); only for the second part of Theorem 1')
put(dd, d9)
out.append('\n# Part II. What is needed in addition for Theorem 6')
idea = one('The idea is to change the ends of types (C) and (H)')
put(s8, idea)
out.append('\n[The next paragraph describes the first proof. In D.9 the same operators P₂, P₀ are used, but what is glued is the resolvent of the operator with absorption, and not a Grushin '
           'problem. §§8.5–8.11, to which the text refers, are not part of this file, except for the two passages below, which D.9 uses; the rest is not needed for Theorem 6.]')
put(idea, one('**8.5 The Grushin problem for P₂.**'))
passage('The discs Σ_j are taken of small diameter', 'over X_{<1/4}.', "§8.5, choice of the sections. Only their position over X_{<1/4} is used; ε_∗ and the flow boxes "
        "Ω_j'' belong to the first proof")
passage('Let χ₂, χ̃₂, χ̃₀ ∈ C^∞(X;[0,1])', 'χ₀dχ̃₀ = 0.', '§8.6, the cutoffs')
out.append('\n[The conditions (A1), (A2), (A2\') which are mentioned in D.9 are those of §8.9 for more general ends. They are not part of this file and not needed for Theorem 6.]')
put(d9, d10)
put(ref, len(L))
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('extract:', sum(len(x.split('\n')) for x in out), 'lines')
