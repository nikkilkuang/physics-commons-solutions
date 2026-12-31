# PC-091502 — three strictly convex inclusions with one nonzero far field

**Claim type: negative result** (a proved obstruction, partly computer-assisted). It is not a solution of the full problem: the question of PC-091502 stays open.

## Result in a few lines
Wu and Yang (arXiv:2612.38270) construct *two* different strictly convex homogeneous inclusions with the same nonzero far field for one plane wave. Their domains are small perturbations of two concentric balls, and the contrast q is large. We prove, for d = 2 and d = 3 and for every λ > 0, that small perturbations of balls, at least one of which has a non-resonant radius, do not give a third domain when q is large. For a given range of radii only finitely many pairs (λ, non-resonant radius) have to be excluded. How small and how large depends on λ and on the compact set in which the rescaled radii k√q·s vary; so the inclusions have the size of the interior wavelength, as in the construction of Wu and Yang.

* **Theorem A.** For every S > 1 there is a finite set E(S) of pairs (λ, r), λ ≠ 1, r ∈ [1/S, S], such that the following holds for every λ > 0 and every compact set K ⊂ [1/S, S] of non-resonant radii r with (λ, r) ∉ E(S): if q is large enough (depending on λ, K, S), three different domains that are close to spheres (after scaling by k√q), one with radius in K and two with radii in [1/S, S], never share a far field. ("Resonant" radii are the discrete set of radii at which the limit problem q = ∞ has a non-trivial decaying solution or no monopole response.) E(S) consists of the pairs for which (i) a sphere with the same static fields as B_r violates a linear injectivity condition, or (ii) B_r is one of three concentric balls with common static fields. This is proved without a computer. With interval arithmetic we show in addition that in (ii) only triples with a radius above 51 are needed; so for S ≤ 51 condition (ii) can be omitted. If all three radii are "regular", pairs of type (i) need not be excluded. For λ = 1 it is enough that *one* of the three domains is close to a sphere of non-resonant radius; each of the other two may be near-spherical as above or any domain of bounded geometry for which 1 is not close to the Dirichlet spectrum.
* **Resonant radii (Proposition 7.7).** If the far field is symmetric about the incident direction, as for the pairs of Wu and Yang, and λ lies outside a finite set (depending on S), then for large q three different near-spherical domains with this far field can only exist near one and the same resonant sphere. So for these λ a resonance does not supply a third domain with a different radius. (The finite set contains λ = 1 if S ≥ 7.0156 for d = 2, S ≥ 7.7253 for d = 3.)
* **Theorem B.** For large q the two known domains of Wu and Yang are the only *near-spherical* domains (rescaled radius in a fixed range) with the far field of their pair (for d = 3, λ > 1 under a condition (H) that holds for all λ outside a countable set). For λ = 1 they are the only ones in the class of domains of bounded geometry just described. For λ ≠ 1 a third domain that is not near-spherical is not excluded.
* **Theorem C.** At most three concentric balls share the static exterior fields; three occur only for λ < 1 outside the regime of Wu and Yang.
* **Theorem D (missing ingredient).** Three domains give six real boundary equations for five unknown real functions. At three concentric balls with non-resonant radii and common static fields the linearized problem has a range of infinite codimension; for axisymmetric shapes exactly one real number is missing for every angular order, up to finitely many numbers. Finitely many parameters (q, k, λ, translations, mean radii) cannot repair this.
* **Bounded q (Proposition 6.1).** If (q, λ) stays in a compact set without (1, 1) and the rescaled radii stay in a compact subset of (0, ∞), near-spherical domains with a common far field are close to one and the same ball, and at regular parameters even two of them are equal.

The exact statements with all hypotheses are in `solution/solution.md`, Section 0.

## Which open part it addresses
The second question in [WY, Section 7], "Can three distinct domains in this class give the same g?" (this is the question of PC-091502), for the parameter region in which pairs are known: large q, near-spherical domains.

## Method
1. Rescale and let q → ∞. The far field determines two real "canonical fields" of the domain; near a sphere of non-resonant radius they converge to explicit static fields with two parameters (A, C).
2. Count the concentric balls that share (A, C): one explicit scalar equation with at most three relevant roots (Theorem C). There are only finitely many triples of such balls with bounded radii, all with λ < 1 (Lemma 5.3).
3. Two different domains near the same sphere have different far fields if the injectivity condition holds there (integral identity and compactness). For bounded radii the condition fails only for finitely many pairs (λ, radius) (Lemma 3.5). The sphere may be resonant, if the common far field is also the far field of a domain near a ball of non-resonant radius.
4. Near three different concentric balls with common static fields use only the two outer domains. The common field is analytic slightly inside the second domain. The recursion in the angular order then forces the field to be as small as the forcing by the plane wave, and the equations of order 2 contradict each other (Theorem 4.1).
5. Interval arithmetic (Arb) verifies the hypotheses of step 4 for *all* matched triples of balls with radii below the 16th zero of J₁ or j₁, for all angular orders at once (Proposition 5.1).

## Files
* `solution/short_proof_lambda1.md` — quick start: a self-contained proof of about three pages, without a computer, for λ = 1. It shows the whole mechanism in the simplest case: for large q the far field of a Wu–Yang pair has no third realization among the domains of bounded geometry for which 1 is not close to the Dirichlet spectrum. It is a special case of Theorems A(c) and B(b).
* `solution/solution.md` — statements, full proofs, reproduction table, references. Where to start: Section 0 (statements, status table, idea of the proof); then Sections 1, 2, 3, 5.1, 5.2, 7.1 and 7.2, which contain the complete computer-free proof of Theorem A(a) without its last sentence.
* `code/` — all programs. `code/cert_triples.py` is the only one used in the proof of a theorem (the last sentence of Theorem A(a), and Theorem A(b) for those λ for which three concentric balls with common static fields exist). `code/cert_existence.py` proves that such λ exist, and `code/cert_admissible.py` proves that 22 concrete pairs of radii are admissible reference pairs of Wu and Yang (both are used in no theorem). The other programs are checks, illustrations and exploration; `code/INDEX.md` says which is which.
* `data/cert_final/` — output of the certificate; `data/checks/` — outputs of the other checks.
* `reviews/` — review reports, written by separate AI agents with a fresh context.
* `solution/notes/` — working notes, superseded by `solution/solution.md`.
* `plan.md`, `log.md`, `status.json` — plan with failed routes, work log, status.

## Reproduction
```
pip install --user numpy scipy sympy mpmath python-flint
python3 code/cert_summary.py data/cert_final/cert16      # summary of the stored certificate
# own run of the certificate (8 processes, about 15 minutes), then its summary
for i in 0 1; do python3 code/cert_triples.py 2 16 $i 2 > my_d2_$i.txt & done
for i in 0 1 2 3 4 5; do python3 code/cert_triples.py 3 16 $i 6 > my_d3_$i.txt & done; wait
python3 code/cert_summary.py my
# existence of matched triples, algebra and constants (up to 30 s each)
python3 code/cert_existence.py; python3 code/cert_admissible.py
python3 code/check_T1.py; python3 code/check_T3.py; python3 code/check_H.py; python3 code/check_resonant_forms.py; python3 code/check_lemma52.py; python3 code/check_lemma53.py; python3 code/check_response.py
python3 code/check_exceptional.py 12 40        # about 30 s
python3 code/check_resonant_radii.py 8 8       # about 30 s
python3 code/list_exceptional_pairs.py 12 40   # about 1 min
```
Details are in `solution/solution.md`, Section 10.

## Sources used
* Chengyu Wu, Jiaqing Yang, *Nonuniqueness in inverse scattering from a single plane wave: II. Homogeneous media*, https://arxiv.org/abs/2612.38270 (version 2) — the construction and the first-order multipliers are used.
* Background, opened and read in part: https://arxiv.org/abs/2612.38266, https://arxiv.org/abs/2612.35174, https://arxiv.org/abs/2612.39303, https://arxiv.org/abs/2612.41111, https://arxiv.org/abs/2612.43882, https://github.com/jma02/schiffers-problem; abstract only: https://arxiv.org/abs/2612.40169 and the pages listed at the end of `solution/solution.md`.

## Limitations
* For λ ≠ 1 nothing is proved as soon as one of the three domains is not close to a sphere. For λ = 1 nothing is proved if none of them is close to a sphere of non-resonant radius (apart from the case of Proposition 7.7), or if one of the other two is neither near-spherical nor in the class described in Theorem A (bounded geometry, 1 not close to the Dirichlet spectrum).
* For near-spherical triples in which all three radii are close to resonant values, only the case of Proposition 7.7 is settled. Open are three domains near one and the same resonant sphere, far fields without symmetry about the incident direction, and, for each range of radii, the finitely many λ excluded in Proposition 7.7.
* The finitely many pairs (λ, r) in E(S) are open: two domains near one sphere that violates the injectivity condition, and domains near three concentric balls with common static fields and a radius above 51.
* For bounded q the parameters not covered by Proposition 6.1 are open. Uniformity in λ is proved only on compact sets of parameters that stay away from the excluded pairs, from resonant radii and from λ = 1; the limits λ → 1 (λ ≠ 1), λ → 0, λ → ∞ at large q are not covered.
* Near-spherical domains whose rescaled radii k√q·s do not stay in a fixed compact subset of (0, ∞), for example three inclusions of fixed size with q → ∞, are not covered.
* The thresholds (how close, how large q) come from compactness arguments and are not explicit.
* The result near three concentric balls with common static fields (radii up to 51) depends on a computer calculation (interval arithmetic with the library Arb).
* The statement that no other source of a free function exists is a report on our search, not a theorem.
* Theorem B uses the construction of Wu and Yang. We checked the proof of their Theorem 4.6 (their Sections 2–4) line by line and found no gap; their Section 5 (admissible reference pairs exist for every λ) was not checked. For λ = 1/4, 1/2, 1, 2, 4 we verified concrete admissible pairs with interval arithmetic.
* No human expert has checked the proof yet. The reviews in `reviews/` were made by AI subagents with a fresh context.
