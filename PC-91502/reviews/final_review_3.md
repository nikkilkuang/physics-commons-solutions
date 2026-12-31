# Final review 3: Proposition 6.1, Section 1.2, Sections 8.1–8.2 (Theorem D, Proposition 8.1)

**The reviewer is an AI agent (a separate agent with a fresh context). This is not a review by a human expert.**

Document: `reviews/solution_reviewed_v2.md` (md5 `c9214d64…`, 669 lines). Line numbers below refer to this file.
Scripts of this review: `reviews/scratch_final3/` (`t1_…py` to `t15_…py`, stored output in `outputs.txt`; one run takes about 2 minutes, the others at most 30 seconds). I did not open the reports of the other referees.

## Overall verdict: PASS WITH FIXES

I checked every formula and every proof step of the three passages by hand (after reading the text once) and tested the central ones numerically. I found **no error in a numbered statement or in a proof** of these passages: Proposition 6.1 (a), (b), (c), formula (1.3), Proposition 8.1 (i)–(iii) and the codimension count of Theorem D are correct.
What has to be fixed is wording: some sentences say more than is proved (finding 1), the statement of Theorem D in Section 0.2 does not match the proof exactly (findings 2 and 3), and some steps are too short (findings 4 to 6). All fixes are local.

## Findings, most serious first

**1. "Bounded q" is not what Proposition 6.1(b) proves.**
*Place:* line 455 ("This is the only regime in which near-spherical domains with different radii can share a far field"), line 484 ("So for bounded $q$, …", "The matching of two different radii … needs $q\to\infty$"), Section 9, third bullet of "Settled", and `README.md` line 9.
*Problem:* Proposition 6.1(b) holds for $(q,\lambda)$ in a *compact* subset of $(0,\infty)^2$ without $(1,1)$ and for radii in $[1/S,S]$; $\delta$ depends on this set. The limits $q\to0$, $\lambda\to0$, $\lambda\to\infty$, $(q,\lambda)\to(1,1)$ and unbounded or vanishing scaled radii are not covered. So "the only regime" and "needs $q\to\infty$" are not proved.
*Is it false?* I found no counterexample. For concentric balls with $s'/s\ge1.15$ and radii in $[0.5,8]$, the smallest relative distance of the two far fields is small only at the tested points with large $q$ (at most 0.011 at $q=10^2$ and $2\cdot10^{-4}$ at $q=10^4$). It is above 0.036 at all other tested points, including $q=10^{-3}$, $\lambda=10^{\pm3}$ and points near $(1,1)$ (`t12_only_regime.py`). This is evidence, not a proof.
*Affects a stated result:* no numbered statement; it affects the summary sentences.
*Fix:* replace "for bounded $q$" by "for $(q,\lambda)$ in a compact subset of $(0,\infty)^2\setminus\{(1,1)\}$ and radii in a compact set", and "This is the only regime" by "By Proposition 6.1(b), on compact parameter sets this cannot happen when $\delta$ is small".
*Optional:* the point $(1,1)$ can be included. If $(q_k,\lambda_k)\to(1,1)$, divide the far fields by $\sigma_k=|\lambda_k-1|+|\varepsilon_k^2-1|$. The limit for a ball $B_s(a)$ is a constant times $[\beta_1\cos\vartheta-\beta_2]\,e^{i(e-\theta)\cdot a}\,(s/z)^{d/2}J_{d/2}(sz)$, $z=|\theta-e|$, with $(\beta_1,\beta_2)=\lim\big(\frac{\lambda_k-1}{\sigma_k},\frac{\lambda_k-\varepsilon_k^2}{\sigma_k}\big)\ne(0,0)$. It is not zero, and it determines $s$ (value at $z\to0$) and $a$ (phase). Then the proof of (b) works as before. (Limit formula checked for $a=0$ in `t14_born.py`; I did not write out this extension in detail.)

**2. The statement of Theorem D (Section 0.2, line 44) does not match what is proved.**
*(a) Missing hypothesis.* Section 8.1 assumes a matched triple of **non-resonant** radii. Theorem D says only "three concentric balls with common static fields". If $\mu_n(r_j)=0$ for some $n\geq2$, the linearization (1.3) is not defined. *Fix:* add "non-resonant".
*(b) Two different counts are mixed.* "One real number for every angular order" is the count for axisymmetric shapes (a function of the polar angle). "One real function on the sphere" is the count for general shapes ($2n+1$ numbers of order $n$ for $d=3$, two for $d=2$). Proposition 8.1, which is cited for both, treats only axisymmetric shapes.
*(c)* The linearization is the one of the limit problem $q=\infty$ (static fields $E_0,E_1$). This should be said, because for finite $q$ the three balls do not share their fields.
*(d)* Line 607 (Section 9) says "misses **exactly** one real number for each angular order". Correct is "up to finitely many". In the examples of `t6_rank.py` the data of orders $\le N$ satisfy exactly $N-2$ independent conditions ($N=6,7,8,10,12$, axisymmetric).
*Affects a stated result:* the wording of Theorem D; the content is correct once the wording is fixed.
*Suggested text:* "Let $r_1<r_2<r_3$ be non-resonant radii with common static fields. The linearization at these balls, for $q=\infty$, of 'the three domains have the same exterior fields' has a range whose closure has infinite codimension, also after adding finitely many parameters. For axisymmetric shapes the range is closed and, up to finitely many numbers, one real condition is missing for every angular order, i.e. one real function of the polar angle. For general shapes the same count holds for every azimuthal index, i.e. one real function on the sphere."

**3. The reason given for general shapes (line 574) is not correct as written, and the closed range must not be extended to general shapes.**
*Place:* "one real function on $S^{d-1}$ for general shapes, since for each azimuthal index the matrices are the same up to non-zero factors of the columns".
*Problem:* for $d=3$ and azimuthal index $m$ the factor $c_n^-$ is **zero** for $n=|m|$. This happens for every $m$, so it is not one of "finitely many" exceptions.
*The claim itself is true.* Short proof: let $|m|\ge n_0$. In row $n=|m|$ of (8.2) the middle column is absent. The columns $(1)_j$ and $(V_n(r_j))_j$ are linearly independent because $\det M_n\neq0$. So the three equations determine $q_n^1$ and $q^0_{n+1}$ and leave one condition. Together with $\Lambda_l$, $l\ge|m|+1$, this is exactly one condition for every $l\geq|m|$. The finitely many classes with $|m|<n_0$ give finitely many exceptions. The numerical ranks agree with this count for $m=0,1,2,3,5$ ($d=3$) and for the cosine and sine classes ($d=2$) (`t6_rank.py`).
*Warning:* for $d=3$ part (iii) ("the range is closed") is **false** for general shapes with the analogous norms. Take $h_j=Y_{m}^{m}/G_m(r_j)$, $j=1,2,3$. Then all differences of $q^0$ vanish, and the differences of $q^1$ carry the factor $c^{-}_{m+1}=(2m+3)^{-1/2}$. So $\|\mathcal L h\|_{\mathcal Y}/\|h\|_{\mathcal X}\to0$ as $m\to\infty$ (`t9_general_shapes.py`: 2.5 at $m=80$, 1.1 at $m=320$), while the kernel is finite-dimensional in all these classes together. The document claims (iii) only for axisymmetric shapes, so this is not an error, but it should be said.
*Fix:* insert the short proof and one sentence with the warning.

**4. The paragraph after Proposition 6.1 (line 484): the proof is too short, and one reference is ambiguous.**
*(a)* "$(q,\lambda,s)$ is regular for all large $q$" is true, but three steps are missing. (i) Since $\kappa$ is real, (6.1) for $U=a_{00}E_0+a_{11}E_1$ is equivalent to (6.1) for both real canonical fields, because $a_{00},a_{11}$ are linearly independent over $\mathbb R$ for small $\varepsilon$ (by (3.1)). (ii) For $d=2$, $U\to0$; the conditions $U\ne0$ and $\partial_\rho U^+\neq0$ follow after division by $a_{00}$, because $a_{11}/a_{00}\to0$. (iii) The operator $T_0$ formed with $E_0^{B_s}$ converges in $\mathcal L(L^2,H^{-1})$ to the multiplier $g_n$, and $|g_n|\geq c(1+n)$ for large $n$. This gives $\|\kappa\|_{L^2}\le c\|\kappa\|_{H^{-1}}$ for kernel elements, uniformly for large $q$; hence the weak limit is not zero. I checked the claim numerically for 12 pairs $(\lambda,s)$, $d=2$, among them 9 with $G_N(s)=0$ for some $N$ (`t8_large_q.py`): the smallest singular value converges to the positive static value.
*(b)* "So Theorem A(a) and (c) can be combined": here "(c)" must be "Proposition 6.1(c)"; as written it reads as Theorem A(c).
*(c)* For $\lambda=1$ the combination needs $q_1>1$. At $(q,\lambda)=(1,1)$ the two bullet conditions of (c) hold trivially but every far field is $0$. "Regular" should explicitly include $(q,\lambda)\neq(1,1)$.
*Affects a stated result:* no.

**5. Section 1.2, $d=2$, $n=0$: the convention is not stated.**
*Place:* lines 88 and 90. For $d=2$ the order-0 part of $e$ is a constant, not "decaying", and the growing solution of order 0 is $\log\rho$, not $\rho^0$. With this convention (1.3) is correct for $n=0$ ($\partial_\rho e_0=0=-\frac{n+p}{s}e_0$, $\mu_0=\lambda d_0$). But "an added growing multipole $P\rho^n$ … produces the response $D_nP$" has no meaning for $d=2$, $n=0$: the formula gives $D_0=-1$, while the response to $P\log\rho$ is $-A(s)P$. $D_0$ with $d=2$ is not used anywhere (Section 4 uses $D_n$ for $n\geq1$ only).
*Fix:* "For $d=2$, $n=0$ the 'growing' solution is $\log\rho$ and the 'decaying' one is the constant; the statement on $D_n$ is for $n\ge1$ if $d=2$."

**6. Proposition 6.1(a): radii with $b_n(s)=0$ are not mentioned.**
*Place:* line 468. If $b_n(s)=0$, then $d_n(s)=\infty$ and the formula has to be read as $\alpha_n(s)=-b_n(\varepsilon s)/h_n(\varepsilon s)$. This happens for finitely many $n$ only, so the argument (which uses large $n$) is not affected. Part (b) is not affected either, because (1.1) is uniquely solvable for every ball. *Fix:* one sentence.

**7. Check programs (cosmetic).**
(a) The header of `code/check_response.py` announces "one non-axisymmetric numerical test"; the program contains only symbolic checks. Remove the words or add a test (`t4_static_response.py` of this review can be used).
(b) The header of `code/check_ball_coefficients.py` refers to "Remark 6.1"; it should be Proposition 6.1(a).
(c) In `data/checks/check_fixed_q.txt` the row $s=5$, $q=9$, $\lambda=0.7$ gives $\sigma_{\min}=0.0292,\,0.0147,\,0.0065$ for $K=20,40,80$, which looks like convergence to $0$. It is not: I get $0.00645,\,0.00641,\,0.00641$ for $K=80,320,640$ (`t3_sigma.py`). Add a larger $K$.
*Status:* this finding describes the programs as they were when this review started. The authors changed all three between 06:31 and 06:33 UTC, during this review: both headers are corrected, and $K$ now goes up to 320. I ran the new versions (`check_fixed_q.py` only for the case above); the output agrees with the stored files, and $K=320$ gives $0.00641$ as in my computation.

**8. Table 0.4 (cosmetic).** Theorem D is listed with "(1.3), (1.4)" only. The proof of Proposition 8.1(i) also needs $\lambda\neq1$ and $C\ne0$, which come from Theorem C, and the parenthesis in (ii) uses Proposition 5.1. Proposition 6.1 has no row (it uses the proof of (3.6), (DN) and pseudodifferential operators).

*Remark (no change needed).* $\det M_2=0$ for every matched triple, because $U_2(s)$ depends only on $(A,C)$: $U_2=-2C$ ($d=2$), $U_2=3C/A$ ($d=3$); this is the translation. So $n_0\geq3$ always, which agrees with the exception $n=2$ in (ii).

## Passage 1: Section 6.1, Proposition 6.1

**(a) correct.**
* $\alpha_n$ derived from the $2\times2$ matching system; agreement with the formula to $3\cdot10^{-79}$ (80 digits), also for $b_n(s)=0$ (`t1_alpha.py`).
* Asymptotics derived by hand for both cases. For $\lambda=1$ the numerator is $d_n(s)-d_n(\varepsilon s)=-(1-\varepsilon^2)s^2/(2n+d)+O(n^{-3})$ and the denominator $2n+O(1)$. Numerical limits agree for $d=2,3$ and $\lambda=1$, $\lambda\neq1$; the growth $(s/s')^{2n+p}$ and the closed form of $c_n(\varepsilon)$ agree as well.
* Extension: the terms of the multipole series are $O((Cs^2/\rho)^n/n!)$, so the series converges on $\mathbb R^d\setminus\{a\}$; $\mathbb R^d\setminus\{a,a'\}$ is connected; for $a\neq a'$ the field is entire and radiating, hence $0$, against $\alpha_n\ne0$ for large $n$. Correct.

**(b) correct.** Existence and uniqueness for (1.1) hold for every ball and every $\varepsilon,\lambda>0$, so no non-resonance is needed for the continuity in the domain and in $(q,\lambda)$. The limit far field is not $0$ (by the proof of (a)); so the closures intersect, the centres stay bounded, and the limit balls have the same far field. The contradiction covers every admissible choice of centre and radius.

**(c) correct; the hypothesis is the right one.**
* *Identity (3.5) for fixed $\varepsilon>0$:* derived by hand with $b-b'=(\lambda-\varepsilon^2)(\chi_D-\chi_{D'})$. This gives the factor $\lambda-\varepsilon^2$ in (6.1), where Lemma 3.3 has $\lambda$. Numerical test for two non-symmetric domains whose boundaries cross (with the boundary term, since their far fields differ): relative error $10^{-6}$ to $10^{-12}$, and (integral) $-$ (main term) is $O(\|\kappa\|^2)$ (`t7_identity.py`).
* *(6.1) is the linearized far-field map.* I derived that the first-order change of the outgoing coefficient of order $n$ is $(T\kappa)_n/(\varepsilon h_n'/h_n-\lambda d_n/s)$ with $T=T_0+iT_1$. Finite differences of a nonlinear solver agree to $10^{-10}$ for $d=2$ and $d=3$, non-axisymmetric $\kappa$, $\lambda=1$ and $\lambda\neq1$ (`t2_T_operator.py`). So the condition "no real kernel" is exactly injectivity of the linearized problem. The restriction to real $\kappa$ is the right one: for complex $\kappa$, (6.1) would be the single equation $T_0\kappa+\,iT_1\kappa=0$, and to exclude complex solutions would be a stronger hypothesis than needed. It is used correctly: $\kappa=h_1-h_2$, $E_i$ and $\varphi_i$ are real, and $T_i$ maps real functions to real distributions.
* *Error terms:* the convergence $\operatorname{Re}U_j,\operatorname{Im}U_j\to E_0,E_1$ in $C^2$ on each side, (DN) (needs $b_n(s)\ne0$, which is assumed), $|W|\le c|\kappa|$ in $D\setminus D'$, and the change from $(\lambda_k,\varepsilon_k)$ to $(\lambda_*,\varepsilon_*)$ give the stated bound. For $\lambda_k=1$ the $H^1$ term is absent, as needed for $\varphi_i=T_i\kappa$.
* *$\lambda\neq1$:* principal symbol $\eta(|\xi|\partial_\rho E_i^+-i\xi\cdot\nabla_tE_i)$ correct (scaling: $\Lambda_s\sim n/s$). Since $E_i$ is real, $\sum_i|\cdot|^2=\eta^2(|\xi|^2|\partial_\rho U^+|^2+|\xi\cdot\nabla_tU|^2)$, so the a priori estimate holds. The lower-order term is removed on the closed real subspace of $L^2$. $\varphi_i=(1-\Delta_\omega)^{-1}T_i\kappa$ has order $-1$ with smooth coefficients, so $L^2\to H^1$ and $C^{1,\alpha}\to C^{2,\alpha}$ are correct, and $\varphi_i$ is real. (For $d=2$, $\nabla U^+\ne0$ would be enough for ellipticity.)
* *$\lambda=1$:* correct.
* *The hypothesis can be satisfied:* the smallest singular value of $(T_0,T_1):L^2\to H^{-1}\times H^{-1}$ converges to a positive number in all five tested cases for $d=2$ (`t3_sigma.py`), and it is positive for five cases with $d=3$ and the tested azimuthal indices $0,1,2,3,5,8,12$ (`t13_sigma_d3.py`).
* *Text after the proof:* the claims on large $q$ and on the combination with Theorem A(a) are correct ($[q_1,q_0]\times\{\lambda\}\times K$ is compact; take the smaller $\delta$); see findings 1 and 4.

## Passage 2: Section 1.2

**Correct.** I re-derived the two jump conditions, the formula for $e_n$, the constants $c=-(n+p)$ and $c=n$, and $G_n$, $K_n^\pm$, $D_n$ from the transmission problem, for $d=2,3$ and all $n\ge0$. (I had read the text before, so this is a re-derivation, not a blind one.)
* `t4_static_response.py`: nonlinear static transmission problem on $\rho=s+\tau h$ with $h$ containing all harmonics (non-axisymmetric, order 0 included), central differences. Relative deviation from (1.3) at most $7\cdot10^{-10}$ for $E_0$ and $E_1$, $d=2,3$, $\lambda<1$, $=1$, $>1$. The order-0 components (in particular $d=2$, $n=0$) are listed separately and agree to $4\cdot10^{-9}$ or better. $D_n$ agrees to $2\cdot10^{-13}$ for $n=1,2,3$ ($d=2$), $n=0,\dots,3$ ($d=3$).
* `t11_small_checks.py`: (1.2), the bound for $u_n$, $A'=\mp G_0$, $C'=K_1^-$, $C=D_1$, $K_0^+=-dY_0s^p$, $G_1=-Y_0s^p$. All agree.
* (1.4) derived by hand; the numerical limits agree with error $O(1/n)$.
* The multipliers are those of [WY, Lemma 4.1] times $s^{n+p}$ (compared with the TeX source in `sources`).
* `check_response.py` runs and is correct as algebra (see finding 7a).

## Passage 3: Sections 8.1–8.2

**Correct for axisymmetric shapes; the count is also correct for general shapes.**
* *Omission of $q_0^1$:* correct. $q^1_0=d\,\Pi_0(\cos\theta\,q_1^0)$ with the same factor for all radii.
* *Count:* $4N+2$ equations, $3(N+2)$ unknowns, codimension $\geq N-4$. The projection to orders $\le N$ is continuous and onto, so this holds for the closure of the range; finitely many parameters do not change it. For azimuthal index $|m|\ge1$ ($d=3$): $4(N-|m|+1)$ equations, $3(N-|m|+2)$ unknowns; the same conclusion.
* *Norm equivalence:* correct; it needs $G_m(r_j)\neq0$ for $m\geq n_1$ and the non-zero limit of $r_j^{-m}G_m(r_j)$.
* *(i)* limits of $U_n,V_n$ and the Descartes argument correct. $\det M_n$ converges to the predicted limit for 10 triples with error $O(1/n)$ (`t5_prop81.py`, `t10_more_triples.py`).
* *(ii)* correct. Proposition 5.1 does give $G_n(r_j)\ne0$ for $j=1,2,3$ and (N3), so the parenthesis is justified. For the smallest triple of each dimension the kernel has dimension 1.
* *(iii)* Cramer formulas (signs), continuity and independence of $\Lambda_m$, converse and closed range: all correct. `t15_converse.py`: random data corrected to satisfy $\Lambda_m=0$ ($m\geq4$) give $h$ with bounded weighted norm; all equations of order $\ge n_0=3$ hold to $10^{-57}$; 3 further conditions remain. This agrees with the rank count.
* *Precise meaning of "one real function" (could be added):* the map $(\eta_n,\zeta_n)\mapsto(A_n,B_n)$ is invertible with bounded inverse, uniformly in $n\geq n_0$, because its determinant is a non-zero multiple of $1/\det M_n$. So for any sequence $(\lambda_m)$ in the weighted $\ell^1$ space there are data with $\Lambda_m=\lambda_m$. Up to finite dimension, the quotient by the range is this full sequence space.

The three check programs of the authors, in the versions at the start of this review, reproduced the stored outputs in `data/checks/` exactly (for the later versions see finding 7).

## Not checked
* Lemmas 3.1–3.4, Theorem A and Proposition 5.1 were used as black boxes. I re-derived only (3.5) and the main and error terms of (3.6), because Proposition 6.1(c) uses them for fixed $\varepsilon$.
* Sections 2, 4, 5, 7 (read for context only) and Section 8.3 (the table), and the construction of [WY].
* Standard facts (Schauder estimates, calculus of pseudodifferential operators on the sphere, Alexander duality, Rellich) were accepted.
* Whether Proposition 6.1(b) extends to $q\to0$, $\lambda\to0$ or $\lambda\to\infty$ (finding 1): only a numerical search with concentric balls.
* The later copy `solution_reviewed_v3.md`, which appeared during this review. All findings refer to version 2; whether version 3 repairs them was not checked, except for finding 7.
* All numerical tests of this review are in floating-point or high-precision arithmetic, not interval arithmetic.
