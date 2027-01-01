> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked the passages changed
> after review 5, among them Step 0 of 6.3 and an earlier Section 6.6 (the first M_III, replaced afterwards), in the
> version of 23:09 UTC of the text; line and section numbers refer to that version. The report is unchanged below the
> line, except that the container path of the run folder is removed (paths are now relative to the run folder) or
> replaced by "the run folder" (2 places; `../EDITS.md`). The reviewer's own scripts are in `scripts6/` (same path
> edits). Its session record is `../trace/subagents/review6_changes-aed9a5ecfddfda260/`. See `README.md` in this folder.

---

# Referee report on the changed passages of solution.md (review 6)

**Basis.** Only the files in `review_pack6` were read. Own scripts and their outputs: `reviews/scripts6/` (names in brackets below).
Unchanged passages were used as given. "Checked" = re-derived by hand, or computed with my own code; I say which. Numerics is high-precision floating point, not interval arithmetic.

**Overall.** With the definitions of Section 1 I found no false theorem. One proof step is invalid as written (finding 3), one sentence is false (finding 4),
and three statements say more, or less, than what is true (findings 1, 2, 5). All repairs are short.

| Task | Passage | Verdict |
|---|---|---|
| 1 | 6.6, all formal claims | **correct as written**; what Section 0 concludes from it is an overclaim (2); "not PIE" can be sharpened (5) |
| 2 | 6.3 Step 0 | literal version **correct as written**; second version **correct after small repair** (3) |
| 3 | 6.5(ii) | **correct after small repair**: one false sentence (4), one "i.e." (6b), caveat (1) |
| 4 | the other passages | correct as written, except Theorem 3(c) (caveat, 1) and Section 0 bullet 2 / 6.5(i) bullet 3 (caveat, 2) |

---

## Findings, most serious first

### 1. Theorem 3(c): "nor as in the problem statement" holds only for the authors' sharpened definition. For the words of the problem statement it is false.

> Theorem 3(c): "If the poles of M accumulate, then M is not PIE, neither in the literal sense nor as in the problem statement"

Same claim in 6.5(ii) ("no such S-matrix is PIE, in either version") and in Section 9 ("it is not PIE, in either version").

The problem statement asks for "bounded derivative |f_n'(t)| away from finite-order algebraic branch points"; [GJ] below Def. 5 allow (t-t_0)^α "where α is a rational number", with no restriction on its sign.
Section 1 replaces this by the bound (PIE), |f'| <= C r^{-κ} with κ<1, i.e. by α>0. Sharpening the definition is harmless for a *positive* statement (Theorem 2(b)),
but it weakens a *negative* one, and here the difference decides. In the weak reading, which the authors formulate themselves in the last bullet of 6.5(i)
(|f_n'| <= C_η at distance >= η from all branch points, for every η>0), 3(c) is false:

    M_acc(s,t) = (s²+1) h(t) + (t²+1) h(s),   h(x) = Σ_{i>=1} i^{-2}/(x-m_i²) = γ + ψ(x/(x-1)),   m_i² = 1-1/i -> 1

(h is the function of [GJ, (7.4)]; shift s,t by 1 if 4m_φ² >= 0 is wanted). M_acc is single-valued and meromorphic on (C∖{1})², real, symmetric, with simple poles,
residue i^{-2}(t²+1) > 0, no constant zeros. *Proof of the weak PIE property on D = {|t-1/2|<3/4}∖{1} ⊃ [0,1):*
* The zeros are given by H(s) = -H(t), H(x) = h(x)/(x²+1). Since Im h(x) ≠ 0 for x∉R, the only zeros of h are one simple zero t*_i in each segment.
  As H(s) ~ (π²/6)s^{-3}, zeros run to infinity only at the t*_i, three together, f ~ c(t-t*_i)^{-1/3}, cyclically permuted: a branch point of order 3 with α=-1/3.
* The critical values of H tend to infinity when the critical points tend to s=1, namely like (γ+log k ± πi)/2, and H has no finite asymptotic value at s=1.
  So in D the branch points accumulate exactly at the m_i² and at 1.
* If t_1∈D has distance >= η from all branch points, it has this distance also from all t*_i, m_i² and from 1. So every zero germ at t_1 is holomorphic on |t-t_1|<η,
  and on |t-t_1|<=η/2 it is bounded by some R(η), because |H(t)| is bounded below there. Cauchy: |f'(t_1)| <= 2R(η)/η for *all* zero functions.

Numerics [macc]: t*_1=0.3619819406; |s||t-t*|^{1/3} -> 0.4313, three turns restore the zero; max|f'| = 9.3, 28, 65 for η = 0.05, 0.02, 0.01.
M_acc even satisfies |f_n'| <= C r^{-4/3} on D for all zero functions, r as in (PIE): if a germ with radius r at t_1 takes a large value, of modulus Λ, at a point of |t-t_1|<=r/2, this point has distance <= CΛ^{-3} from some t*_i,
and t*_i is a singularity of this germ; so Λ <= C r^{-1/3}; then use Cauchy. [macc_kappa: max |f'| r^{4/3} = 0.45 over 5300 germs, r down to 2e-8; near the m_i² even |f'| r^{1/2} <= 0.98.]
The definition of Section 1 excludes M_acc twice: by κ<1, at the t*_i; and by the clause "all singularities have finite order", because at the m_i² some zeros run to m_∞²=1 and branch points of these zeros accumulate. Neither condition is in the problem statement.
(So there is no conflict with Step 0. (A_O) and (C_O) fail for M_acc, in agreement with 6.4.)

**Repair.** In Theorem 3(c), 6.5(ii) and Section 9 write "not PIE in the literal sense, nor in the sense of Section 1 (singularities of finite order and the bound (PIE) with κ<1, which excludes zeros that run to infinity over D)",
and add to the last bullet of 6.5(i) that in the weak reading 3(c) fails, with this example. In a negative statement the definition of Section 1 should not be called "as in the problem statement".
Also say openly in 6.5(ii) that, with the definitions of Section 1 and single-valued M, [GJ, Theorem 4] is *vacuous* (true but empty), and that this, too, depends on the reading;
"is not what decides about Theorem 4" hides it.

### 2. Section 0, second bullet: M_III does not show what it is used for. Only the "for every k" in (C_O) fails; (6.7) survives, even with single-valued finite products.

> "*Assumptions 1 and 2, imposed on D for each f_n separately, are not enough for a general positive S-matrix.* ... so (C_O) is false for every O∋3/2. What has to be imposed on D is (A_O), which concerns all zeros together."

(also 6.5(i), bullet 3: "are not sufficient ... see the example in 6.6"). By the letter of (C_O) this is correct. But (C_O) demands that A·Π_{n<=k}(s-f_n) is single-valued for *all* k >= k(K),
and this fails for M_III only because infinitely many of these products split a pair x_1(n), x_2(n). The branch points t_n* do nothing but exchange the two members of one pair. By (6.1), N_III ≠ 0 on |s|=2j
for |t-3/2| <= ρ and all large j, so the product of s-f_n(t) over all zeros in |s|<2j is a polynomial in s with coefficients holomorphic in |t-3/2|<ρ. Over compact subsets of a thin D, e.g. {Re t>0.9, |Im t|<1/4}, the products over complete pairs are single-valued, too,
because p sin π(s+t) + q sin πt has multiple zeros there only for t=3/2. With these products 6.1(3),(4) give N_III as a limit as in (6.7), with A_n=1. So for M_III, (6.7) holds over D in a *single-valued* form, although (A_O) is false,
and it can be evaluated at t=m_i² as [GJ] do. The example shows that (C_O) is too strict as a formulation of "single-valued form of (6.7)", not that (A_O) is needed. Contrast 6.5(iii), where
the authors do prove failure "whatever A, the enumeration and the grouping of the zeros".

Checks: [m3_group] min of |Z|e^{-π|Im s|} on |s|=2j, |t-3/2|<=0.2, is 0.31 ... 0.37 for 2j=20, 40, ..., 640 (left half circle: >=0.79); [misc (a)] (q/p)²sin²πt = 1 has in {0.9<Re t<12, |Im t|<1/4} only the double root 3/2, and p has no zero there.

**Repair A (text only).** After "(C_O) is false for every O∋3/2" insert: "(only because infinitely many partial products split a pair of zeros; the products over complete pairs are single-valued, and with them (6.7) holds over D also for M_III)".
Replace "What has to be imposed on D is (A_O)" by "For the form (C_O), in which *all* late partial products are single-valued, one has to impose (A_O)". Same in 6.5(i) bullet 3 and at the end of 6.6.

**Repair B (an example for which no grouping helps).** Use two points of contact:

    M' = (s-3/2)²(s-5/2)²(t-3/2)²(t-5/2)² V(s,t) + (s+1/2)⁴(t+1/2)⁴ [V(s,t/2) + V(s/2,t)],   p = (t-3/2)²(t-5/2)² + q,   q = (t+1/2)⁴ 2^{-t}.

The proof of 6.6 applies, up to signs, at t=3/2 *and* at t=5/2. For large odd n the branch points near 3/2 exchange x_1(n), x_2(n). Along the real axis from 3/2 to 5/2, x_1(n) moves next to n-2 and x_2(n) next to n, where it is exchanged with x_1(n+2).
So over every O that contains the pole segments every large zero has infinitely many continuations, and *no* finite product that contains it is single-valued. Checked [m3_two]: degree n+4, positivity, no constant zeros, no other contact on the real axis;
n=257, 1025, 4097: branch points 1.4946+0.0800i, 1.4989+0.0473i, 1.4999+0.0280i and 2.5035+0.0396i, 2.5007+0.0168i, 2.5001+0.0071i, and the exchanges. Price: one multivalued zero function of M' has infinitely many branch points near 3/2, on different sheets,
so Assumption 1 holds for it only in the path-wise sense of Section 1. This would have to be said.

*Optional (sketch).* If no zero diverges in O, the grouped form (the products are single-valued for a sequence k_j->∞) is equivalent to: *over every compact K⊂O every zero germ has only finitely many continuations.* (=>: the first k_j germs are the roots of a polynomial with single-valued coefficients.
<=: as in 6.1(2), the zeros that meet a given compact set belong to finitely many orbits; multiply over these orbits and go on as in 6.1(3),(4).) This is the natural replacement of (A_O); M_III satisfies it, M' does not.

### 3. Step 0, second version: "any of the branches" is not good enough. Gap in the proof, easily closed.

> "So a zero over a point of I_1 can be followed along I_1, as long as it does not meet m_∞²: at a singularity it has a finite limit, and we continue with any of the branches that arrive there. (The singularities on the way do not accumulate at a point t_2: otherwise pass them on small smooth bumps; this gives a path to t_2 along which the germ is continued, ...)"

The parenthesis treats the followed zero as *one germ continued along one path*. With "any of the branches" it is not: at a multiple zero of N(·,σ) one may pass to another irreducible component. Then the singularities on the way can accumulate, and the zero can run to infinity,
although both properties used hold. Example [misc (b)]: let E be the union of the curves

    E_k:  s = c_k - l_k/2 ± sqrt(t-a_k) ± (1/2)sqrt(a_{k+1}-t),   a_k=-1/k,  l_k=sqrt(a_{k+1}-a_k),  c_{k+1}=c_k+l_k/2   (signs independent).

E is locally finite, hence the zero set of an entire N(s,t) with N(·,t)≢0. Every zero function has two singular points, both of order 2, no infinite limits, and |f'| <= (3/4) r^{-1/2}. But E_k and E_{k+1} meet at (c_{k+1},a_{k+1}), and if one always changes to E_{k+1},
the followed zero is c_k ~ (1/2)log k -> ∞ for t↑0. (This breaks the argument, not the theorem.) In the literal version with one constant C the phrase is harmless, because there the zero stays in a compact set.

**Repair.** "... at a singularity it has a finite limit, and we pass it on a small half circle in Im t>0. So the followed zero is the analytic continuation of one germ [now the parenthesis applies], and passing a point of I_1 in this way maps the zeros on its left bijectively, with multiplicities, to those on its right."
Take N ≠ 0 on |s|=R for t in a complex neighbourhood of B. With this change I went through the whole argument (constancy of p on B, Rouché for p<∞, open-closed, contradiction to (S3)) and find it **correct**.

*Are the two properties implied by the definition?* Yes: "all singularities have finite order" is its first clause, for points of I_1⊂D; "no infinite limit" follows from (PIE) as written (r=|t-t_2| near an isolated singularity t_2). No other property is used. Zeros that run to m_∞² are not excluded, but are not followed (|s|>R>|m_∞²|).

*Last paragraph of Step 0* ("The second one also applies if, instead of (PIE), |f_n'| is bounded near I_1 for each n, with a bound that depends on n ... and Section 1 gives the two properties"): correct with the same repair, which is indispensable here, since with "any of the branches" the constant changes at every switch.
Add that the bound must hold on all sheets of f_n over a neighbourhood of I_1, and that Section 1 gives the two properties for zeros that stay away from m_∞² (enough, as only |s|>R is used).

### 4. 6.5(ii), Coon amplitude: a false sentence.

> "No single-valued factor can do this for all i: the residue above has the winding number -i around σ=0, and that of a factor which is holomorphic and zero-free in (C∖{0})² does not depend on τ."

The reason given covers zero-free factors only, and without "zero-free" the sentence is false. With E(x)=Π_{n>=0}(1-qⁿ/x) and l_i(x)=E(x)/(E'(q^i)(x-q^i)),

    F(σ,τ) = Σ_i [σ^i l_i(τ) + τ^i l_i(σ)] - Σ_{i,j} q^{ij} l_i(τ) l_j(σ)

is holomorphic on (C∖{0})², symmetric, real, and F(σ,q^i)=σ^i for all i>=0. So F times the product has the same polynomial residues as the multivalued amplitude [coon: F(σ,q^i)=σ^i to 1e-24 for i<=6, residues to 1e-17; winding number i of F(·,q^i), i<=4]. (F has zeros; by Theorem 3(c) the result is not PIE.)
**Repair:** "No single-valued *zero-free* factor can do this for all i (factors with zeros can)". Nothing else depends on it.

### 5. M_III is not PIE in the second version either; the text leaves this open.

> 6.6: "M_III is not PIE in the literal sense; we do not claim that it is PIE with finite-order branch points excepted."  Section 0: "a positive S-matrix M_III, not PIE in the literal sense"

For n ≡ 1 mod 4 and t=n+ε, 0<ε<=0.1, there is a real zero s=1-X, n<X<2n, given up to exponentially small terms by Γ(X-t/2)/Γ(X-t) · [(s-3/2)(t-3/2)/((s+1/2)(t+1/2))]² = 2 sin(πε/2) Γ(t)/Γ(t/2).
It is holomorphic on |t'-t| <= ε/2, and |f'| ≈ 1/(ε[ψ(X-t/2)-ψ(X-t)]). While ε decreases from about e^{-0.2n} to about 2^{-n}, X decreases from 5n/4 to n+3; but (PIE) with κ<1 would bound this displacement by C∫_0^{0.1}(ε/2)^{-κ}dε, for all n.
The points n+ε are real, so (PIE) fails on every D. (For n ≡ 3 mod 4 take ε<0.)
*Sketch of proof.* The neglected term (from V(s/2,t)), divided by the main one, is at most Γ(a)Γ(b)Γ(c)/Γ(a+b+c-1) with a=(1+X)/2, b=t+(1-X)/2, c=X-t, which is exponentially small for t<X<3n/2. Y=X-t is given by log Γ(Y+t/2) - log Γ(Y) = log ε + const (+ small terms),
and the derivative of the left side is ψ(Y+t/2)-ψ(Y) >= log(1+t/(2Y)) >= log 3 for Y<=t/4 and varies slowly for Y>=3. So, by the inverse function theorem, Y is a holomorphic function of log ε' for |log(ε'/ε)| <= log 2.
*Computed* [m3_notpie]: displacement 25.8 for n=81 (ε from 1e-1 to 1e-12) and 53.9 for n=161 (1e-1 to 1e-24), with |f'|ε between 1.55 and 0.69; holomorphy on the disc tested with Cauchy's formula.
**Repair.** Section 0 and 6.6: "not PIE in either version", and say that the example has therefore no bearing on the open question of Section 9 about S-matrices that are PIE in the second version.

### 6. Minor points and matters of taste (no errors)

* (a) Section 1, second version of PIE: "all singularities of zero functions at points with dist(t,D)<δ have finite order". If the poles accumulate, t=m_∞² is such a point, and N is not defined there. Restrict the clause to t∈𝒮; otherwise a reader may think that 3(c) is true by definition. Step 0 does not use it.
* (b) 6.5(ii): "(C_O), i.e. the single-valued form of (6.7)" -> "(6.7) in the form (C_O)". For products that are single-valued only along a sequence k_j, 6.4 proves nothing: part (2) needs that the germs near m_∞² are holomorphic on W_ν, i.e. (A_O).
* (c) Row `segments.py`: "exactly one zero in every (j-1,j], j<40" -> "2<=j". At t=1 there are two zeros in (0,1]: s=1 and the zero s=0.420 of R_1.
* (d) "PIE in the literal sense" is the *uniform* version (one C for all n); [GJ] write "bounded within D for all i". This is disclosed in Section 1 and Section 9; "uniform literal sense" in Theorem 3(b) would be clearer.
* (e) Row `ass_on_d.py`: the limit is available: |t_n*-3/2| n^{3/8} -> [2√(2π)/(Γ(3/4)(π²+√2))]^{1/2} = 0.60213 (from the next term (2√π/Γ(3/4)) n^{-3/4} of (6.1) at t=3/2); computed 0.60592 (n=1025), 0.60218 (n=262145).

---

## Task 1: Section 6.6, claim by claim

| Claim | Verdict | Check |
|---|---|---|
| residue R_n, simple poles, degree n+2, positive for t>0, symmetry, reality | correct | [m3_basic] contour integrals, n<=8: 6e-33, no double pole 8e-33; leading coefficients n<=12; positivity is evident from the formula |
| no constant zeros: R_1, R_2 at the zeros of the bracket, M_III(s,0) | correct | R_1 = t(44t²+12t+27)/32; R_2 = t(t+1/2)²(7t+232)/16 there; M_III(s,0) recomputed |
| three formulas before (6.1) | correct | 60 random complex points, <=6e-41 |
| (6.1) with c=min(1, Re t/2), and the limit for Re s<=0 | correct | Stirling redone; observed exponents 0.300, 0.748, 0.986, 1.000 for Re t = 0.6, 1.5, 2.7, 4.3, \|s\| up to 1e5 |
| p>0 on (0,∞); D; no zero diverges in D; singularities isolated, of finite order | correct | by hand: f->∞; Re f>0; Im f bounded; Hurwitz with period 2; Section 1 |
| p(3/2)=q(3/2)=√2, Φ, its expansion, Φ(x,0) | correct | symbolic |
| two zeros in \|x\|<1/4; Δ_n holomorphic; Δ_∞ has a zero of order exactly 2; Hurwitz | correct | [m3_branch] winding number of Δ_n on \|τ\| = 1.6·0.602 n^{-3/8} is 2 for n=65, ..., 262145 |
| sign argument; the two zeros of Δ_n are not real, hence conjugate and simple | correct | sign of Z(n,t) recomputed from the residue; Z(n,t)>0, Z(n±1/4,t)<0, Δ_n>0 for real \|τ\|<=0.05; Δ_n'(t_n*)≠0 |
| square-root branch points, t_n*->3/2 | correct | one turn exchanges the zeros (n=65, 1025); authors' t_n* for n=5, 9, 17, 65, 257, 1025 confirmed with independent code [m3_small_n, m3_branch] |
| "(A_O) and (C_O) are false for every O∋3/2" | correct by the letter | but see finding 2 |
| "not PIE in the literal sense" by Theorem 3(b) | correct | more is true, finding 5 |

## Task 2: Section 6.3, Step 0

* (S3) and its proof: correct. Literal version: correct as written. Second version: correct after repair 3. Both properties follow from the definition (finding 3). Last paragraph: correct with the additions in finding 3.
* I tried to break the second version. In the sense of Section 1 this is impossible (after the repair the proof is complete). In the weak reading of 6.5(i) the statement is false: M_acc (finding 1).

## Task 3: Section 6.5(ii), sentence by sentence

* "The only theorem of [GJ] that uses (6.7) for S-matrices which are PIE but not IE is Theorem 4 ..." and both quotations: correct (compared with the TeX source).
* "If this means that M is meromorphic ... no such S-matrix is PIE, in either version": correct for Section 1, caveat 1. "no other hypothesis on the zero functions can give (C_O)": correct; the following "i.e." is not (6b).
* "they obtain Π_n K_n(s,m_i²)=y(m_i²)(s-m_∞²)^i for their zero-free factors K_n": correct, [GJ, (6.36)]. The winding-number remark is correct for single-valued K_n, and the text states this condition.
* Coon amplitude: zeros σ=qⁿ/τ, |f_n'|=qⁿ/|τ|², bounded near each segment but not on their union: correct. Residue formula: correct (relative error 1e-25, i<=5). The factor exp(log σ log τ/log q): makes the residues polynomials, is multivalued: correct.
* "No single-valued factor can do this for all i": **false as stated**, finding 4. Last sentence ("We do not treat ..."): fair.

## Task 4: the other changed passages

| Passage | Verdict |
|---|---|
| Theorem 3(b) | correct as written (one constant C, all sheets; says so) |
| Theorem 3(c) | correct for the definitions of Section 1; caveat needed (finding 1) |
| Section 0, bullet 1 | correct as written; "in the form (C_O)" is the right wording |
| Section 0, bullet 2 | correct by the letter, overclaim (finding 2); "not PIE in the literal sense" understated (finding 5) |
| "Guide" | correct as written |
| Section 1, "PIE" | correct as written (the name "as in the problem statement" misleads in negative statements, finding 1): uniform bound C_η follows from (PIE); M_I: distance from D_I to -1/2 is exactly 1, all other singularities have finite order by 6.5(v). Remark (6a) |
| Section 6, "Setting" | correct as written (a real d exists by Weierstrass' theorem) |
| 6.3, "Following zeros", first sentence | correct as written |
| 6.3, Step 4, description of O | correct as written (union of convex symmetric sets, consecutive ones overlap) |
| 6.4, first sentence | correct as written |
| 6.5(i), first paragraph | correct as written; I checked where [GJ] use the canonical form |
| 6.5(i), bullet 2 | correct as written (E in finding 3 illustrates why the estimate Cℓ is lost) |
| 6.5(i), bullet 3 | correct by the letter; same remark as finding 2 |
| Remark 2.1, last but one sentence | correct: two branch points confirmed for even k=10, ..., 26; distance·k·2^k = 5.40, ..., 6.27 (k=16), ..., 6.65 (k=26), limit 12/√π=6.77 [m1_rows_rem] |
| Section 8, row `segments.py` | correct up to (6c): authors' script reproduces the data; own code (2F1, 63 values of t): one zero in each (j-1,j), 2<=j<=40, speeds in [0.9982,1.0018], gap 0.99944, displacement 0.2499 [m1_rows_seg, m1_cplx] |
| Section 8, row `ass_on_d.py` | correct as written; output reproduced |
| Section 9, "Factorization near the pole segments" | correct as written ("may depend on n": on all sheets, see finding 3) |
| Section 9, "Accumulating poles" | correct for the definitions of Section 1; caveat of finding 1 |

**Is Section 0 honest about what is proved?** Yes, except for the two places in findings 1 and 2. The sentences about what is *not* known (bullet 1, Section 9) are accurate, and the restriction to one constant C in (b) is stated.

## Numerics: remarks

My scripts run in a single process with OMP_NUM_THREADS=1. Two runs were longer than the minute asked for: `macc.py` (3.5 min) and `m3_notpie.py` (77 s). `authors/`: the authors' `ass_on_d.py` and `segments.py` (pool reduced to 6), outputs identical to `data/`.

## What I did not check

* Unchanged text, used as given: Sections 2-5, 6.1, 6.2, 6.3 Steps 1-3 (only re-read), 6.4(1)-(3), 6.5(iii)-(v), last two bullets of 6.5(i), Section 7.
* All other scripts and rows of Section 8, the figure, and the layout of the PDF (I only verified that it contains the changed passages).
* External sources: Physics Commons entries, DLMF, the published version of [GJ].
* Whether M_III is PIE in the weak reading of 6.5(i); whether M_acc satisfies NIR or enhanced crossing symmetry (so I do not claim a counterexample to [GJ, Theorem 4]).
* Whether a grouped single-valued form of (6.7) is possible for accumulating poles; whether an S-matrix that is PIE in the second version can violate (A_O) (the authors' open question).
* Rigorous error bounds for my numerics; the proof in finding 5 is only sketched, and for M' (finding 2) I did not write out the proof, only checked the points listed. Odd k in Remark 2.1.
