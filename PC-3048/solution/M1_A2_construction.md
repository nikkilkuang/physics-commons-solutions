# M1. The A2 construction of arXiv:2512.13092 in the notation used here, and what changes at lambda = 1

Source: C. C. L. Laudicina, L. M. C. Janssen, G. Szamel, arXiv:2512.13092 ("LJS"). Everything in Secs. 1-3 is theirs, rewritten.
Secs. 4-6 contain my checks and the consequences for A3. "S(k)" static structure factor, "c(k)" direct correlation function,
n density, F(k,t) = <n_k(t) n_-k(0)>/N, F_c = S f_c the plateau, F(k,t) = F_c(k) + S(k)(1-f_c(k)) a_k g(t) in the beta regime.
a*_k, a_k: left/right critical eigenvectors with sum a*a = sum a*a^2 = 1 (Goetze's normalisation; LJS: h_R = (1-f_c)a, h_L = a*/(1-f_c)).

## 1. Diagrams that are kept
1. Szamel's diagram series (arXiv:0705.3645) with vertices V12 (merge), V21 (split), V22 (two-in-two-out, sign -1), lowest order of
   the cluster expansion. Vertices next to long-lived lines are regularised with R(k,t) = delta(t) - M(k,t).
2. Mean field = MCT: M_irr = (n D0/2) int v^2 F F.
3. Rainbow insertion chi_q^{+-}(k): a soft line of momentum q -> 0 is absorbed (+) or emitted (-) by a hard line and the insertion is
   dressed by any number of overarching MCT bubbles. chi_q ~ S(1-f_c) a_k / (1 - E(q)), 1-E(q) = 2 mu2 |g| + Gamma q^2 : it diverges at A2.
4. Kept corrections: MCT diagrams dressed by n pairs (chi+, chi-), every pair joined by a soft line F_c(q) (class A^(2n)), and the same
   dressed once more by overarching bubbles (class F^(2n)). One pair gives three diagrams: A1 (the two insertions sit on the two parallel
   lines of one bubble), A2 and A3 (they sit in two bubbles in series, joined by V22 or by V21-F-V12).

## 2. Power counting and d_c = 8
A^(2n) ~ [ int d^dq chi_q^2 F_c(q) ]^n ~ |eps|^{n(d-4)/4}; the overarching bubbles add 1/(1-E(0)) ~ |eps|^{-1/2}; comparison with the
mean-field g ~ |eps|^{1/2} gives d_c = 8. In the notation of the reduced equation: one loop = mu2 <dg^2>,
<dg^2> = Dsig2 int d^dq/(2pi)^d (Gamma q^2 + 2 mu2|g|)^-2 ~ |g|^{(d-4)/2}, to be compared with mu2 g^2 : d_c = 8.
Comment: the formula of LJS is for their class A^(2n); for n >= 2 the reduced equation also has ladders that merge. The perturbation series of the reduced equation gives
|eps|^{1-n(8-d)/4} for the terms with n insertions in the equation of motion; the two agree for n = 1, and both give d_c = 8.

## 3. Stochastic process and its reduction
F_u obeys the MCT equation of motion with two sources, absorption  R_u v u+ F_u  and emission  u- v R_u F_u ,
<u+_q(t) u-_q'(t')> = F(q,t-t') Theta(t-t') (2pi)^d delta , <u+u+> = <u-u-> = 0, and M_irr[F_u] built with F_u.
Near the plateau both sources project on the critical mode with the same weight mu = sum_k a*_k c(k) S(k) f_c(k).
Replacing u+ + n u- by one frozen Gaussian field of variance n F_c(q) gives stochastic beta-relaxation (SBR; T. Rizzo, EPL 106, 56003):

    sigma + s(x) = -Gamma lap g + (1-lambda) g^2 + J[g],     J[g](t) = d/dt int_0^t g(t-u)g(u)du - g(t)^2 ,      (A2)
    <s(x)s(y)> = Dsig2 delta(x-y),  Dsig2 = mu^2 n F_c(0).

**Where the quadratic coefficient enters.** (i) in the mass 2 mu2|g| of the soft propagator, (ii) as the coefficient of the one-loop
term mu2 <dg^2>, (iii) as the coefficient that makes the static functional (Gamma/2)(grad g)^2 + (mu2/3) g^3 - (sigma+s) g unbounded
below, which is why the A2 transition is destroyed by any disorder.

## 4. Numerical reproduction for Percus-Yevick hard spheres (solution/code/run_hs.py)
| quantity | here (M=300, dk=0.2) | published |
|---|---|---|
| phi_c | 0.51586676 | 0.515866763 (1305.4136) |
| lambda | 0.7361 | 0.735 (1305.4136, LJS) |
| g = sqrt(C0/(1-lambda)) | 2.419 | 2.41 |
| Gamma, as defined by 1-E(q) = Gamma q^2 | 0.0972 | LJS insert 0.0708 |
| Gamma/(2g(1-lambda)), as defined by 1/(1+eps^-1/2 Gamma q^2) | 0.0761 | 0.0708 (1305.4136), 0.072 (cond-mat/0605733) |
| F_c(0) | 0.005757 | – |
| Dsig2 = mu^2 n F_c(0) | 6.9e-7 (our reading of the formula of LJS) | LJS quote 0.0045 |

Published numbers that are not reproduced. (a) Gamma. LJS insert 0.0708 from 1305.4136, which normalises it as 1/(1+eps^-1/2 Gamma q^2); in that
normalisation my value is 0.0761 (7 % larger). cond-mat/0605733 gives 0.072; it writes E(q) = 1 - Gamma q^2 (my definition, 0.0972) but in the same sentence
1/(sqrt|eps| + Gamma q^2) (the normalisation of 1305.4136, 0.0761). A difference of at least 6 % remains that I cannot explain. My value agrees between an analytic-derivative code, an
explicit finite-q evaluation (0.0972, 0.0971), and the independent code of a reviewer (0.0971 at q = 0.1; reviews/review_M2_2.md). (b) Dsig2: with our reading of the formula of LJS we obtain 6.9e-7 and could not reproduce
the quoted 0.0045; the same observation is made in an open Commons submission (#12785). The noise strength used in the A3 construction is a different one, see solution.md Sec. 2.2.

## 5. The covariance: what the literal process gives, and why a frozen field is right
**Literal process** (solution/code/check_covariance.py). In a long-lived block the emission acts at the early end and the absorption at the
late end. The contraction <u+u-> therefore contributes twice when the insertions sit on parallel lines (A1) and once when they sit in
series (A2+A3). With the causal covariance taken literally, the leading one-loop coefficient is 2 lambda - 1 instead of
lambda - 1 (the same observation is made in an open Commons submission, #12785). I checked it by solving the scalar version of
the process to second order in the noise, exactly in time: plateau values 0.1062 (theory 0.1057) at v=6 and 0.0255 (0.0255) at
v=9, whereas a frozen field gives -0.1422 (-0.1443) and -0.0298 (-0.0298). With the symmetrised form that LJS use to obtain a
quenched field (their section "Asymptotic Dynamics Beyond Mean-Field") the coefficient is lambda - 1. The A3 equation (E) does not depend on this.

**Which one is right.** The critical amplitude is a property of the metastable state selected by the initial configuration (solution.md, Sec. 2.1). A frozen difference between two
regions therefore shifts the correlator in the same way for all pairs of plateau times, at both ends of every line, and insertions on parallel lines and in series have the same weight:
the coefficient is lambda - 1. The literal set of diagrams differs from this because it contains neither the change of the static weights with the soft mode nor the exchange of a soft
mode between parallel lines; in the simplest case the missing terms can be written down exactly (solution.md, Sec. 2.4).

## 6. What changes at lambda = 1
1. The mass of the soft propagator becomes 3 mu3 g^2, so xi ~ |g|^-1 ~ |sigma|^{-1/3}.
2. The one-loop term mu2<dg^2> vanishes. The first surviving term is 3 mu3 g <dg^2> ~ |g|^{d-3}; against mu3 g^3 this gives d_c = 6.
   With the causal covariance taken literally a term of coefficient 2 lambda - 1 = 1 would survive, ~ |g|^{d-4}; with the symmetrised
   form that LJS use, as with the frozen field, it vanishes. The A3 construction uses the frozen field.
3. The cubic coefficient mu3 receives contributions from the quadratic MCT kernel, from the Dyson equation at third order and from the
   non-critical modes slaved to g^2; it is not a "cubic term of the kernel" (which is zero in MCT with pair correlations).
4. The static functional becomes bounded, (Gamma/2)(grad g)^2 + (mu3/4) g^4 - (sigma+s) g: the singularity is shifted, not destroyed.
5. J[g] degenerates: for functions of l = ln t it becomes -zeta(2)(dg/dl)^2 + ..., which produces the logarithmic law.

## 7. Novelty check (2026-12-31, repeated at 09:58 and 18:37 UTC and on 2027-01-01 at 00:58 and, single queries, 05:46 to 06:07 UTC)
arXiv API: "stochastic beta-relaxation"; "A3 singularity"; "higher-order singularity" + glass; "cusp singularity" + glass transition;
mode-coupling + logarithmic / critical fluctuations / random field / upper critical dimension; "glass-glass transition" + random field;
"logarithmic relaxation" + stochastic; "terminal critical point" + glass; dynamical field theory + critical point; the same restricted to
2026-06 ... 2026-12; authors Laudicina, Szamel, Rizzo, Nandi, Biroli (the queries are in the session record, `trace/`; the raw results are not part of these materials).
At 18:37 UTC also: "hysteresis" + "random-field Ising" (2026); "replica field theory" + dynamics + loop; replica + loop + glass at n -> 1 (for the loops of Sec. 2.5
of solution.md). At 00:58 UTC again: "stochastic beta-relaxation"; "A3 singularity"; mode-coupling + logarithmic;
mode-coupling theory + fluctuations + glass; "random-field Ising" + hysteresis; "higher-order singularity" + glass; avalanches + "Bethe lattice" + dynamics; authors Laudicina, Rizzo. On 2027-01-01 at 05:46 UTC once more "mode-coupling"
for papers submitted since 2026-12-20 (13 hits, none on glasses); at 06:02 "glass" + "fluctuations" in the abstract for the same time (9 hits, none on dynamics near a mode-coupling singularity); at 06:07 "stochastic beta-relaxation" or "A3 singularity" without limit of time
(8 hits; the relevant ones are the known 2608.21219, 2512.13092, 2512.13082 and 2403.07565). Other queries at these times were refused by arXiv with HTTP 429.
No paper on spatial fluctuations of the dynamics at A3 was found in any of these searches.

**Known, to be credited.** The static side: Franz, Parisi, Ricci-Tersenghi (arXiv:1203.4849) map A3 (terminal critical) points on the phi^4 theory in a
random field, d_c = 6, at one loop, with simulations of a diluted p-spin model; Franz, Jacquin, Parisi, Urbani, Zamponi (arXiv:1206.2482) compute the
random-field strength -(m2+m3), the gradient coefficient (their sigma) and the couplings of the cubic theory for liquids at A2 (also arXiv:1210.7304,
arXiv:1109.4759). Nandi et al. (arXiv:1401.3253) obtain d_c = 6 and xi ~ ln^2 t from inhomogeneous MCT and
draw the analogy with the random-field Ising model. Goetze and Sperl (cond-mat/0205289) give the reduced equation for uniform g with mu1, mu2, mu3.
**Open according to the sources.** LJS conjecture in their discussion, without calculation, that the logarithmic decay persists; Leuzzi-Rizzo (arXiv:2403.07565)
derive C(t)-C(inf) ~ 1/ln^2 t in mean field and state that the fate of the logarithmic decays in finite dimension is not understood; Perrupato-Messina-Rizzo
(arXiv:2612.18833) treat A3 on the Bethe lattice (mean field). arXiv:1203.4849 leaves open why the cubic vertices cancel at lambda = 1 beyond one loop.
**Not found:** any paper on the *dynamics* with spatial fluctuations at an A3 point, i.e. equation (E), its noise strength, or the fate of the logarithmic laws.
Citers: Semantic Scholar lists one paper citing 2512.13092 (arXiv:2608.21219, read; A2 only; the same at 18:37 UTC) and none citing 2512.13082 (morning of 2026-12-31;
later requests were refused with HTTP 429); INSPIRE does not index the paper. OpenAlex
lists three citers, none on A₃.
