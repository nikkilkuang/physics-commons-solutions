# Referee report on Part (a) of `solution/solution.md` (PC-3048)

Date (from `date -u`): 2026-12-31 08:29 UTC
Reviewed version: `solution/solution.md`, 17249 bytes, modified 2026-12-31 07:55:48 UTC, md5 `3a16ad01af501189fb0062de44656528`.
Scratch code of this review: `scratch/review_a/` (the author's code was copied there and run from the copy; nothing in `solution/` was changed).
The copy was taken at 08:07 UTC. The author changed `f123_lattice.py` at 08:21 (one diagnostic output column that `test_reduction.py` does not read); the other scripts I ran are identical to the current ones.

## Verdict

**Not at the level of control claimed.** Given (i) a frozen Gaussian density field, (ii) local equilibrium of the hard modes in that field and (iii) the
inhomogeneous-MCT closure, equation (E) is correctly derived. I re-derived the reduction, the signs, $\mu_1$, $\mu_3$, $\Gamma$ and the scaling, and reproduced every number I
tested, several of them with independent code. I found no error that changes the form of the boxed equation, so there is **no FATAL finding**. What is not established is that (E)
is a *resummation of the leading diagrams*. The cancellation that gives $d_c=6$ comes from a physical density-shift argument. The diagrams of LJS/Szamel, with their own weights,
do not cancel at A₃ and would give $d_c=7$. A second class with the same double pole is described as less singular in Sec. 2.1; its published value for hard spheres is negative and
about 20 times larger than the noise the text keeps. The "lower bound" (2.5) is an assumption, not a bound. The "exact leading order" statement ignores
cutoff-dominated shifts. For the only A₃ fluid evaluated, the expansion does not apply where the text uses it.
All of this can be repaired by rewording and by stating assumptions; none of it needs a new equation.

---

## Findings

### FATAL
None.

### MAJOR

**M1. The step from diagrams to a frozen field is asserted, and $d_c=6$ depends on it (Secs. 1, 2.1, 2.3, 2.4(i), 7). GAP, with one internal contradiction.**
- With the weights of LJS's own diagrams, the one-loop coefficient is $2\lambda-1$, not $\lambda-1$. Their diagram $A_1$ (one + and one − insertion on the two parallel lines) has weight 1,
  while the MCT bubble has weight 1/2, so it counts $2\lambda$. The two-blocks-in-series diagrams count 1. I get the same from the block-end rule: with $\delta F(t,t')=x[u^+(t)+u^-(t')]$ and
  $\langle u^+(t)u^-(t')\rangle=\Theta(t-t')$, parallel lines give $2x^2$ and series gives $x^2$.
- So the value $2\lambda-1$ belongs to the *diagrams*, not only to "the process taken literally". At A₃ it is 1, not 0. Sec. 2.1 says of the LJS subset "at A₃ that subset cancels";
  Sec. 2.4(i) says the literal value leaves coefficient 1 and $d_c=7$. Both cannot hold.
- Sec. 2.3 is titled "The same statement in Szamel's diagrams [D]". The identity (2.3) is correct, but the static three-point weight it needs is absent from that series, where
  $\langle n_k(t{=}0)n_1^*\rangle=0$ for $k>1$ (0705.3645, source line 554). "The change of $M$ and $c$ with density adds the remaining diagrams" names no diagram.
- The size of the gap: for hard spheres the vertex that *is* in the diagrams gives $\Delta\sigma^2=6.9\times10^{-7}$; the value used is $0.0139$.
- "Explicit evaluation of the one-loop diagrams at A₃ gives the same" is circular. Check 8 of `cas_checks.py` expands the *static* Dyson equation to second order in a frozen perturbation. It presupposes
  $\lambda-1$ and never uses diagram weights.
- *My opinion:* the frozen-field answer is physically right. It is a conservation-law argument plus a closure, not a resummation of an identified diagram class. The problem statement asks for the latter.
- **Smallest fix:** say so in Secs. 1, 2.3 and 7. Delete "at A₃ that subset cancels". State that the truncated Szamel/LJS series violates the density-shift identity and by itself gives $2\lambda-1$. List the
  missing static-weight and $dc/dn$, $dM/dn$ diagrams as an open point. Describe check 8 as what it is.

**M2. A class with the same double pole is called less singular, and the sign of its published value is omitted (Sec. 1 table, 2.1, 2.4(ii), 7 item 3). WRONG as written.**
- Sec. 2.1: a ladder loop "closed without a soft line has a single pole instead ... and is dropped". That is true for a loop of *one* ladder. Two parallel ladders joined by the four-leg vertex have
  $\int_q\chi_q^2$, a double pole. Sec. 7 item 3 itself says "has the same dimension counting".
- The source (1305.4136) gives, for PY hard spheres, $a^2F(0)=1.02\times10^{-6}$ for the soft-line class and $b^{(1)}=-0.1065$, $b^{(2)}=-0.07074$ for this class, and says that it "dominates and makes
  $\delta m(k)$ negative". The text reports only "numerically large" and says it "adds to $\Delta\sigma^2$" as "a non-negative term".
- I recomputed $b^{(1)}$ with my own quadrature: $-0.1074$ (0.9 % from the published value). It is negative at every state point, because every factor in it is positive or squared.
- In the units of the document (the conversion that turns $a^2F(0)$ into the single-vertex $\Delta\sigma^2$):

| | retained $\Delta\sigma^2$ | $b^{(1)}$ class | $b^{(1)}+b^{(2)}$ |
|---|---|---|---|
| hard spheres, A₂ | +0.0139 | −0.173 | −0.287 (using the published ratio) |
| square well, A₃ | +0.0134 | −0.0011 | not computed ($b^{(2)}$ is unpublished) |

- So for hard spheres the omitted part is about −20 times the retained part. At this A₃ point the part I can evaluate is only −8 %, so the damage to the A₃ numbers may be small.
- A negative contribution cannot be the variance $\langle s_\perp s_\perp\rangle$ of a real frozen field. Either the identification is wrong or further diagrams of the same order are missing (for example
  ladders joined by two persistent hard lines).
- "It changes $g_0$, not the equation" is also not shown. In the published form this class corrects only two parallel lines (weight $\lambda$, no $-1$), so on its own it would not cancel at $\lambda=1$.
  This last point is my inference from the structure of the formula, not a separate calculation.
- "Everything follows from $S_k$ ... and from its derivatives" (Sec. 1) is therefore false for $\Delta\sigma^2$.
- **Smallest fix:** split the sentence in 2.1 into the two cases. Quote sign and values. Delete "non-negative" and "adds". State as an *assumption* that all remaining double-pole diagrams sum to a frozen random field, with
  unknown $\Delta\sigma^2$.

**M3. (2.5) is not a lower bound (Sec. 2.4(ii), used in Sec. 6). WRONG as a derived statement.**
- The decomposition $s=A\bar\rho+s_\perp$ is fine. "$A$ is the response of $\sigma$ to a density shift" is not: $A$ is the regression on the *frozen* part of the density. Splitting the equilibrium regression into
  inter-state and intra-state parts gives
  $$\frac{d\sigma}{dn}=f_0A+(1-f_0)B\quad\Rightarrow\quad A=\frac{d\sigma}{dn}+\frac{1-f_0}{f_0}\Big(\frac{d\sigma}{dn}-B\Big),$$
  where $B$ is the response of $\sigma$ to an elastic density change inside one frozen state.
- $A=d\sigma/dn$ only if $B=d\sigma/dn$. If $B>d\sigma/dn$, which is plausible because cages shrink quickly when a glass is compressed, the "bound" is violated.
- Size of the effect, $A^2/(d\sigma/dn)^2$ for $B/(d\sigma/dn)=0,\,1,\,1.5,\,2$: hard spheres ($f_0=0.433$) 5.3, 1, 0.12, 0.10; square-well A₃ ($f_0=0.887$) 1.27, 1, 0.88, 0.76.
- The silent assumption is local equilibrium of all hard degrees of freedom at density $n+\bar\rho$. The same assumption is hidden in "a frozen mode changes the local density and nothing else" (Sec. 2.2).
- "Its value violates the bound" is then not a valid criticism of LJS. The other remark, that their formula does not give their quoted 0.0045, is fair: I also get $6.85\times10^{-7}$.
- **Smallest fix:** introduce local equilibrium as a labelled assumption, replace "≥" by "=, under this assumption, plus $\langle s_\perp s_\perp\rangle$", and drop the label [D].

**M4. Why $F_c(q)$ and not $S_q$: the reason given is insufficient (Sec. 2.2). GAP; the conclusion survives.**
- "The fast part relaxes in a time $\ll t$, hence is averaged out" does not follow. The sources act at block ends, and two insertions at a common end see the equal-time value $S_q$. With
  $\delta F(t,t')=\frac x2[\rho(t)+\rho(t')]$ I find the one-loop coefficient
  $$(\lambda-1)F_c+\tfrac14(2\lambda-1)(S_q-F_c),$$
  which is not zero at $\lambda=1$ and would again give $d_c=7$.
- What saves the claim is the frequency dependence of the ladder. For a field varying at frequency $\omega$ the ladder mass is about $2[g(1/\omega)-g(t)]+\Gamma q^2+\dots$. At $1/\omega\sim1/(D_0q^2)$ this is
  $\approx2\zeta(2)/(\mu_3\ln^2(1/q))\gg\Gamma q^2$, so the fast part is not critically amplified.
- Numerical support (scalar F13 model, $\lambda=0.87$, $t=200$): only 7 % of the critical response comes from lags below 1, 25 % from lags below 9, 47 % from lags below 33.
- **Smallest fix:** add this argument (three lines).

**M5. The translation to LJS notation contradicts $d_c=6$ (Sec. 5). WRONG.**
- "$A^{(2n)}\sim|\sigma|^{n(d-4)/3}$, the ladder at $q=0$ adds $|\sigma|^{-2/3}$": compared with the mean field $|\sigma|^{1/3}$, as LJS do, this gives $d_c=7$ for $n=1$ and $11/2$ for $n=2$.
- The factor $g$ left over by the cancellation at $\lambda=1$ is missing.
- **Correct:** $A^{(2n)}\sim|\sigma|^{1-n(6-d)/3}$, which gives $d_c=6$ for every $n$.

**M6. "All entries vanish ... (E) is the exact leading order" is wrong as stated (Sec. 5, control parameter). WRONG/GAP.**
- The table lists naive sizes at $q\sim1/\xi_0$. For $d>2$ the *averages* of $g\nabla^2g$, $(\nabla g)^2$ and $(d\mu_1/dn)\bar\rho g$ are dominated by the cutoff $\Lambda$. With $c=(d\mu_1/dn)/(d\sigma/dn)$, the shift of $\sigma$ is
  $$\frac{\delta\sigma}{\sigma_G}\sim c\,g_0(\Lambda\xi_0)^{d-2}\;\overset{d=3}{=}\;c\,\frac{\Lambda}{2\pi^2}\Big(\frac{\Gamma}{\mu_3}\Big)^{1/2}.$$
- In $d=3$ this does not vanish with $g_0$: it *grows* with $\Gamma$ at fixed $\Lambda$, and is a constant for $\Lambda\sim\Gamma^{-1/2}$. For the square well it is $-0.13\,\sigma_G$ at $\Lambda=1$ and
  $-0.44\,\sigma_G$ at $\Lambda=\Gamma^{-1/2}$. A lattice solution of the static equation with this term confirms the growth with inverse lattice spacing.
- With $\Lambda\sim\Gamma^{-1/2}$ the shifts of $\sigma,\mu_1,\mu_2$ scale as $g_0^{3-d},g_0^{4-d},g_0^{5-d}$. The text mentions such shifts only for $d\ge4$ and only for the retained cubic term.
- The last table row assumes an amplitude of order 1 for loops without a soft line, without derivation, and ignores the class of M2.
- **Smallest fix:** "(E) is the leading order after $\sigma$ (and $\mu_1$, $\mu_2$ in higher $d$) are measured from the shifted singularity; the shift is not small in units of $\sigma_G$ and is not computed."

**M7. The one A₃ fluid evaluated is outside the range of the theory, and the text understates this (Secs. 6, 7).**
- At $|g|\sim g_0=1.17$ in $d=3$, relative to the terms kept:

| dropped term | size |
|---|---|
| expansion variable $a_kg$ (must be $<1$) | 2.8 (max $a_k=2.38$ at $q=6.6$) |
| quartic term, $(\mu_4/\mu_3)g_0$ with $\mu_4=0.201$ (my fit) | 2.2 |
| random mass, $\lvert d\mu_1/d\sigma\rvert\,g_0$ | 3.4 |
| $\xi_0^{-2}$, $\xi_0^{-3/2}$ | 1.7, 1.5 |
| ladder loops, $\mu_3g_0^2/\Delta\sigma^2$ | 11 |
| $J$ correction, $2\zeta(3)/(\zeta(2)\ell_0)$ | 0.4 |

- The leading formula gives $\phi_k>1$ already at $g=0.5$, and $\xi_0=0.76$ is below one particle diameter although $\Lambda\ll1$ was assumed. The expansion needs $g<0.42$, where $(g_0/g)^3\ge22$. So this fluid has no
  window in which both the expansion and mean-field behaviour hold.
- "Statements about exponents and about the form of the law are not affected" is not established in $d=3$. The argument is that dropped terms carry extra powers of $g$. That works near $d=6$. In $d=3$ the random-field order
  parameter hardly decays with scale: $\beta=0.036\pm0.036$, $1/\nu=0.704\pm0.085$ (cond-mat/9507118, non-equilibrium RFIM), so $|g|\sim\xi^{-0.03}$ and $g$ stays near $g_0$ however close the singularity is.
- **Smallest fix:** say that the leading-order theory does not apply to this fluid in $d=3$ and that the scales are diagnostic only. Restrict the statement on exponents to the neighbourhood of $d=6$, or label it a universality assumption.

**M8. The lattice test is reported selectively (Sec. 4, last paragraph).**
- The quoted run ($h=-0.3$, seed 0, $L=16$) reproduces exactly: $0.079,-0.508,-0.590,-0.615\to-0.634$.
- The same script also runs $h=0$, the critical region, which the text does not mention. Final $\langle g\rangle/g_0$ at $h=0$:

| | $g_0=0.4$ | 0.2 | 0.1 | 0.05 | (U) |
|---|---|---|---|---|---|
| seed 0 | 0.468 | 0.391 | 0.273 | 0.145 | −0.092 |
| seed 1 | 0.453 | 0.355 | 0.195 | 0.012 | −0.191 |

- It converges in the right direction, but at $g_0=0.05$ the sign is still wrong. The author's log notes the slow convergence; the document does not.
- The gradient and the noise are put into this model by hand, so it tests the temporal and local reduction only, not $\Gamma$ or $\Delta\sigma^2$.
- **Smallest fix:** add the $h=0$ rows and this limitation.

### MINOR

- **m1. Conflict with published $\Gamma$ not disclosed.** The document gives 0.0972; the literature has 0.0708 (1305.4136, used by LJS) and 0.072 (cond-mat/0605733). My independent evaluation gives 0.0969, so I believe the author. Only
  `M1_A2_construction.md` mentions the conflict. Its explanation by normalisation fits 1305.4136 up to 7 %, but cond-mat/0605733 defines $\delta\lambda=-\Gamma q_0^2$, which is the author's own normalisation, so there the 26 % difference is unexplained.
- **m2. Ladder counting in 2.1.** "$L$ factors $\int_qF_c\chi_q^2$, one double pole per loop" holds only for $L=1$. For $L\ge2$ internal ladders also carry loop momenta. The scaling argument of Sec. 5 is the correct one. (2.1) also omits $\mu_1$.
- **m3. $\nabla^2\ln|G|$** is singular where $G=0$. Write $G\nabla^2G-|\nabla G|^2$, as the code does.
- **m4. (U).** The $\max\{0,\cdot\}$ and the choice $\partial_\ell g\le0$ are not justified. A sufficient argument: when the bracket is zero at a site, its rate of change there is $-\sum_j\partial_\ell g_j/a^2\ge0$, so it never becomes negative. The claims about
  the "last step" and about $g\to4/\ell^2$ also need a line each.
- **m5. Normalisation.** (2.3) uses $\frac1n d(nF)/dn$, (2.4)(i) uses $d^2F/dn^2$. The difference is less singular, but should be said.
- **m6. Evidence labels.** "20 checks": 7 of them concern the renormalisation group of later parts, and none tests the formula for $\Gamma$ or $\mu_1$. Those two checks exist only in `scratch`, which the reader does not have.
- **m7. Covariance check.** `check_covariance.out` also contains $v=4.5$, where 0.549 is found against 0.667 predicted. This is a short time window: with $T=30$ I get 0.691 at step 0.25. Mention it. All tested points have $\lambda_v\le0.17$, far from A₃.
- **m8. "LJS keep the subset ... three-leg vertices".** Their process contains the full MCT nonlinearity; they state that it also generates subdominant terms.
- **m9. Table.** The random $\mu_2$ term is not listed ($d\mu_2/d\ln n=-3.23$ at this A₃).
- **m10. Temperature-like loops are dangerously irrelevant** in random-field problems (activated events). One sentence is needed on why they do not matter for $\ln t\sim\xi^{1/2}$.
- **m11.** The published $a^2F(0)=1.02\times10^{-6}$ is not reproduced either ($4.3\times10^{-7}$ here). The sum cancels to 5 % ($0.094-0.105$), so it is very sensitive; worth a footnote.
- **m12. Notation.** "[A2]" (assumption) collides with the A₂ singularity. $V^c$ and "unmodulated static weights" are undefined.

---

## Step-by-step table

| Step | Verdict | How checked |
|---|---|---|
| Sec. 1: $\sigma,\mu_1,\mu_2,\mu_3,\Gamma$ | CORRECT | re-derived; numbers below |
| Sec. 1: $\Delta\sigma^2$, "everything follows from $S_k$" | WRONG | M2, M3 |
| 2.1 selection of diagrams | WRONG / GAP | M1, M2; pole counting by hand |
| (2.1) | CORRECT for $\mu_1=0$ | expansion by hand |
| (2.2) as an identity for a strictly frozen Gaussian field | CORRECT | by hand |
| (2.2) as applied: frozen part only, local equilibrium | GAP | M3, M4; lag-resolved response in the F13 model |
| (2.3) algebra | CORRECT | by hand, and `cas_checks.py` rerun |
| (2.3) as a statement about Szamel's series | GAP | M1; source line 554 |
| (2.4) | CORRECT | by hand |
| Literal covariance gives $2\lambda-1$ | CORRECT | block-end derivation; author's code rerun at $v=4.5,6,9$ |
| ... fair to LJS? | Partly | right that their final equation is unaffected; should say their diagrams carry the same weight |
| (2.5) | WRONG as a bound | M3 |
| (3.1) to (3.2) | CORRECT | linearisation by hand; $E(0)=1.0005$ from explicit three-dimensional vectors |
| $\Gamma$ formula (factors 2, $d$, $n$, $k$) | CORRECT | by hand; explicit finite-$Q$ vectors, own code: 0.0969 (hard spheres, $Q=0.05,0.1$); 0.0858 from 99.7 % of the weight at A₃ (document 0.0860) |
| (4.1), (4.2) | CORRECT | by hand; `cas_checks.py` |
| (4.3) $\mu_3$ | CORRECT, complete | by hand; own MCT kernel: $\lambda=0.9999998$, $1.28309-0.96950-0.20510=0.10849$, $\zeta=0.1568$; bordered solution $c_0=c_1=c_2=0$, $c_3=0.1085$ |
| $\mu_1$ | CORRECT | by hand; finite differences of the bordered solution: $-2.87129$, $-0.79544$ |
| Other terms of the same order (linear $\partial_\ell g$, slaved modes, random mass, $\nabla$ on slaved modes, kernel time dependence) | CORRECT: none by naive counting | by hand; cutoff-dominated averages see M6 |
| Lattice test of the reduction | Reproduced; reporting GAP | `test_reduction.py 2 16 0.5`; M8 |
| (5.1), (U) | CORRECT | by hand, `cas_checks.py`; small gaps m4 |
| $d_c=6$ for a frozen field | CORRECT (one loop explicit, higher orders by scaling) | by hand |
| $d_c=6$ from diagrams | GAP | M1, M2, M4 |
| Sentence in LJS notation | WRONG | M5 |
| Ginzburg criterion, $\xi\sim\ln^2t$ | CORRECT | by hand, against 1401.3253 |
| Table rows 1, 3, 4 | CORRECT | by hand |
| Table row 2 | CORRECT naively, incomplete | M6 |
| Table row 5 | GAP (amplitude; class of M2) | M2, M6 |
| Control parameter | WRONG as stated | M6 |
| Sec. 6 numbers | CORRECT | `run_hs.py 300 0.2` and `a3_scales.py` reproduce every entry tested |
| Sec. 6 conclusion on validity | Understated | M7 |
| Sec. 7 item 1 | Contradicts item 3 | M2 |
| Sec. 7 item 2 (0903.4619) | CORRECT quotation; honest label | source read |
| Sec. 7 item 3 (1305.4136) | WRONG (sign omitted) | M2 |
| Other quotations (0.109, 0.157, $4\zeta(2)/\mu_3$, $\zeta$, $\mu_3$, $d_c$ of 1401.3253, status of #12785) | CORRECT | compared with the LaTeX sources |

## Places where a reader cannot follow from the text alone

1. 2.1: no figure or counting table for the trees; "largest possible number of ladders" is not shown.
2. 2.3: origin of the static weight $S_kF/n$; which diagrams carry $dM/dn$ and $dc/dn$.
3. 2.4(i): why the literal process gives $2\lambda-1$ (the block-end argument is only in `M1_A2_construction.md` and a docstring); what "unmodulated static weights" are.
4. 3.1 to 4.1: how the density modulation enters as the source $s_k$; (3.1) contains no source.
5. 3.3: the passage from (3.2) to $\Gamma$ needs $\delta F=S(1-f)a$ and the left vector $a^*/[S(1-f)]$; neither is stated.
6. 5: the initial condition of (U), the stopping time, and the amplitudes in the table.
7. 6: which formula "$d\sigma/dn$ at fixed $c_k$" denotes (only in `mct3d.py`).

## What I did not check

- Anything beyond Part (a), including the seven renormalisation-group checks inside `cas_checks.py`.
- The search for the A₃ point from a cold start: `find_a3.py` did not finish in 90 s. I verified the stored state instead.
- $b^{(2)}$ of 1305.4136: its formula is unpublished. For hard spheres I used the published ratio; for A₃ I have no value.
- $2\lambda-1$ by direct numerics close to $\lambda=1$. I tried an F13 model; the plateau could not be reached with a resolved time step, so near A₃ this rests on the hand derivation.
- The elastic response $B$ in M3 (only its effect is quantified), and a full enumeration of the diagrams missing in M1.
- Convergence of $\mu_3$, $\Gamma$ and $\Delta\sigma^2$ with grid size, and the quality of the MSA closure or of MCT itself.
- The internals of the lattice codes beyond reading and running them.
