# Review: two loops, space-dependent g and ultrametric times (Sec. 2.5 after "Changing slope", and dependent statements)

Reviewed: `solution/solution.md`, snapshot of 18:57 UTC (`scratch/review_i/snap_solution_1857.md`; the reviewed passage was the same at 18:37). Line numbers (l.) refer to it. `dyn_loops_two.py` was changed at 18:56 (mode `second` added); the functions I tested are the same in both versions.
Own scripts and output: `scratch/review_i/`. No author file was changed.

## Verdict

**No FATAL finding: Eq. (2.18), the numbers in the tables and the theorem on ultrametric times are correct; I confirmed all three with independent code (the two-loop table up to 24 time steps, $\ell_0\le3.7$).**
**Three conclusions drawn from them are not justified by the evidence that the text gives: the power of $g_0$ for space-dependent $g$, the growth law of $F_2$, and "come only from times with comparable distances".**
**All three can be repaired: the first two are supported by my runs at larger $\ell_0$ and larger $y$ (with one exception among eight sites), the third follows from a short lemma that I prove below and confirm in exact arithmetic.**

## Findings

### MAJOR 1. Space-dependent $g$: the data do not show what the text concludes (l. 203)

> "$J$ then does not depend on $\ell_0$, and the size (2.15) grows as $\ell_0^3$. The loop itself, divided by $\ell_0^2$, approaches a constant at every site between $\ell_0=1.8$ and 4.4, in the same way as for uniform $g$ (the ratio of the two at the first site of each example changes by at most 10 %) [N]. So the same power of $g_0$ results."

I reproduced the numbers of `sites` with my own solver (`h4_sites.py`, all 16 values at $N=4,8$ to 5 digits). The sentences about them are wrong or do not follow:

* *"does not depend on $\ell_0$"*: between $\ell_0=1.8$ and 4.4 $|J|$ falls by a factor between 1.2 ($b=2$) and 3.3 ($b=0.3$); it is 1.6 for $b=1$ (`k2_prod.py`). It becomes constant only for $\ell_0\to\infty$.
* *"approaches a constant at every site"*: from the author's own output, loop$/\ell_0^2$ at $\ell_0=1.83\to4.44$:

| site | two sites, 1 | 2 | weakly coupled, 1 | 2 | ring, 1 | 2 | 3 | 4 | uniform, $(2-F)/\ell_0$ |
|---|---|---|---|---|---|---|---|---|---|
| change | +53 % | −2 % | +64 % | **+98 %** | +46 % | +3 % | +57 % | +9 % | +63 % |
| $R$ at $\ell_0=1.83$ | 1.38 | 1.68 | 1.23 | 1.08 | 1.45 | 1.64 | 1.41 | 1.53 | 1.19 |
| $R$ at 4.03 (ring: 3.73) | 1.52 | 1.46 | 1.34 | 1.15 | 1.56 | 1.46 | 1.54 | 1.38 | 1.29 |

  $R$ is the loop divided by its value for small slopes, $2\sum_{st}\chi_{xs}\chi_{st}\chi_{tx}|J[g_s,g_t]|$ (`d2_sites_ref.py`; $R\to1$ for small slopes, `d3_ref_check.py`). It is the relative change of the memory term in units that do not contain $g_0$. At five of eight sites it *rises*; at the other three it falls by 10–13 %. (The printed column "divided by 2 chi^3 |J|" shows the same.) Taken alone, these data would suggest "no decrease with $g_0$".
* *"at the first site"*: at the second sites the ratio to the uniform case changes by −40 % (two sites) and +21 % (weakly coupled). This is not said.
* *Why the range is too short*: at $\ell=\ell_0$ the local $y_x=\chi_{xx}|\partial_\ell g_x|$ is 0.02–0.47, i.e. the regime in which (2.15) itself applies. Even with slopes 5–10 times larger ($y$ up to 20) loop$/\ell_0^2$ is not constant below $\ell_0=4$ at most sites (`d4_sites_largey.out`). For uniform $g$ it levels off only from $\ell_0\approx6$ on (table after "Changing slope").

**What I find at larger $\ell_0$** (`d_sites.py`, chain coarsened by a factor 2; factor 1.5 gives the same trends up to 10.5; absolute values are 22 % and 13 % too low at $\ell_0=4$):

| $\ell_0$ | 4.0 | 5.2 | 6.6 | 8.6 | 10.5 | 12.1 |
|---|---|---|---|---|---|---|
| two sites, loop$/\ell_0^2$, site 1; 2 | .134; .045 | .133; .043 | .133; .041 | .134; .041 | .138; .043 | .140; .043 |
| weakly coupled, site 1; 2 | .265; .037 | .265; .042 | .264; .046 | .267; .052 | .273; .057 | .274; **.060** |
| ring, sites 1–4 | .076 .047 .058 .032 | .075 .044 .058 .031 | .074 .043 .059 .030 | .075 .044 .061 .031 | .078 .045 .064 .032 | .079 .046 .065 .033 |

So at seven of eight sites the loop does go as $\ell_0^2$ (within 13 %), and the conclusion is plausible. At the eighth (slope $a=0.2$, $y$ still below 0.6) the crossover is not finished at $\ell_0=12$.

**Fix.** Replace the quoted sentences, for example: "For $\ell_0\le4.4$ the relative change does not yet decrease, as for uniform $g$. On a coarsened grid up to $\ell_0=12$ the loop is proportional to $\ell_0^2$ at seven of eight sites [N]; at the eighth, where $y$ is smallest, the crossover is not finished." Define "the loop itself" ($2\chi_{xx}-L_1(x)$) and "the size (2.15)" for several sites; the code uses $2\chi_{xx}^3|J[g_x]|$, which is not the small-slope limit when sites are coupled. The formula in the new mode `second` is the right one.

### MAJOR 2. "$F_2$ grows no faster than $\ell_0$, so ... vanishes with $g_0$" (l. 215): right, but the table does not reach the regime it is about

* The table has $y=\chi|\partial_\ell g|=\ell_0/8=0.23$–$0.55$ at the time of observation. This is the range in which (2.18) still holds within a factor of about 2. The statement is about $y\gg1$.
* In the same range the one-loop quantity $(2-F)/\ell_0$ still rises from 0.33 to 0.53; it becomes constant only at $\ell_0\approx6$. A ratio $F_2/\ell_0$ that falls by 6 % between $\ell_0=3.0$ and 4.4 is therefore no evidence for a law at $\ell_0\to\infty$.
* The step "so relative to $J$" is missing. It is: $\mathcal T\chi^3$ is independent of $g_0$ by (2.15). With $\chi\propto\ell_0$ the one-loop term relative to $J$ is $\propto(2-F)/\ell_0^2$ and the two-loop term $\propto F_2/\ell_0^2$. Each is $\propto1/\ell_0$ if its $F$-function is $\propto\ell_0$. This counting is correct.

**The conclusion is right.** Better evidence, every time step kept, constant slope with $y=\ell_0$ and $y=3\ell_0$, so $y=1.8$–$12$ (`c_range_const1.out`):

| $\ell_0$ | 1.83 | 2.28 | 2.59 | 3.02 | 3.32 | 3.73 | 4.03 |
|---|---|---|---|---|---|---|---|
| $F_2/\ell_0$, $y=\ell_0$ | 2.44 | 2.61 | 2.69 | 2.76 | 2.78 | 2.78 | 2.76 |
| $F_2/\ell_0$, $y=3\ell_0$ | 2.87 | 3.06 | 3.14 | 3.21 | 3.22 | 3.20 | 3.17 |

The finished `dyn_loops_two.out` already contains what is needed: its constant-slope values, interpolated in $1/y$, give the same numbers to 0.002 and continue them with 2.72 and 3.10 at $\ell_0=4.44$ (`k2_prod.py`).

For the changing slope of the text I extrapolate coarsened chains (factors 2, 1.5, 1.25–1.3) to all time steps: $F_2/\ell_0=1.65(5)$ at $\ell_0=5.6$ and 1.5(1) at 6.6 (test at 4.44: 1.89 against the exact 1.85). At fixed factor 2 it falls further: 0.96, 0.81, 0.73, 0.63 at $\ell_0=6.6$, 8.6, 10.5, 12.1 (`c_range_cub.out`, `c3_refine.out`).
Momentum integral: the table is for equal masses only. For five sets of unequal masses ($\chi_q,\chi_p,\chi_{q-p}$ between $0.3$ and $3\,\ell_0$) $F_2/\ell_0$ falls between $\ell_0=3.7$ and 8.6 as well (`c2_const.out`, factor 2), so in $d=3$, where the integrals are dominated by $q,p\sim M$, the power survives the integration.

**Fix.** Add the constant-slope table (or an equivalent one with $y>1$), state $y$ for the existing table, add the missing step, mark the statement [N], and say in one sentence that unequal masses behave in the same way.

### MAJOR 3. "So the memory term and all its loop corrections come only from times with comparable distances" (l. 222; used in [H4], l. 47): true, but not a consequence of the theorem as proved

The theorem assumes that *all* times are ultrametric. For $g(\ln|t-t'|)$ they never are. The theorem therefore says "without comparable distances there is no correction", not "times at other distances do not contribute". Nor does it cover a $g$ that has come to rest after a motion, because the short distances are then not ultrametric. That the loops die out in this case is what l. 224 needs ("does not affect the static equation"). I see it numerically (example below), but it is not part of the theorem.

**Lemma that closes the gap.** *Let $u,\dots,v$ be successive times whose overlaps with every time outside do not depend on which of them is taken. If at most one external replica lies in this interval, the interval can be replaced by a single time (the external one, if any), whatever the overlaps inside it are.*
Proof. (i) $x_v$ and the $k$ copies $Q_v$ have the same overlaps with all earlier replicas (the later time counts, and it is $t_v$ for both), the same with all later ones ($t_v$ and $t_{v-1}$ both lie in the interval), and the mutual overlap $g(t_v-t_{v-1})$. They are $1+k=0$ equivalent replicas and drop out, unless $x_v$ is external. (ii) $x_u$ and the $k$ copies $Q_{u+1}$ that branch off from it have the same overlaps $g(t_i-t_u)$ with all later replicas, the same with all replicas before $u$, and the mutual overlap $g(t_{u+1}-t_u)$. Again $1+k=0$ equivalent replicas. Repeat (i) and (ii) until one time is left. ∎

**Corollary, for arbitrary overlaps.** *Only times between the two external ones contribute.* The last time of all always satisfies (i) and the first of all always satisfies (ii), because nothing is later or earlier. So everything after $t_a$ and before $t_b$ drops out, without any assumption on $\varphi$. The text uses this (it computes with a chain that starts at $x_b$ and ends at $x_a$) but does not state it.

Consequences: the author's theorem, and the locality statement: isolated clusters of times contract to points, and everything outside the smallest isolated interval that contains $a$ and $b$ drops out. ("Isolated": all distances to other times are much larger than those inside.) The lemma uses only equivalence of replicas, so it holds at every order, for every $\lambda$, and also with vertices $\mu_3$ and with masses that depend on the overlap of the pair (as $\chi^{-1}$ does through $g$). It does not hold for masses that depend explicitly on a single time: $x_u$ and $Q_{u+1}$ sit at different times.

Tests at one and two loops, with random overlaps that are neither stationary nor ultrametric, inside the intervals and between them:
* *Exact arithmetic modulo a prime, generic overlaps* (`m_dyn.py`, `m_test.py`, `m_test2.py`): lemma, 134 external pairs in 5 examples, no violation; corollary, 46 pairs, no violation, and the static value occurs only if no time lies in between. Changing the overlap of the first and the last time breaks the agreement for that pair, so the test can fail.
* *Floating point* (`e3_blocks.py`): 70 pairs agree to $3\cdot10^{-10}$ for overlaps of size 0.3. For size 0.8 (`e3_blocks_08.py`) single pairs differ by up to $3\cdot10^{-4}$. This is rounding: with the same overlaps there is no violation in exact arithmetic (`m_test3.py`).
Clusters at $0,T,2T$ with up to 4 inner times give $F-2=-0.71141$, $F_2=1.91261$ for every inner structure (`e2_nested.py`).

*Wording.* "Comparable distances" is misleading next to "the loop remembers a range $\Delta\ln t\approx2\zeta(2)y$" (l. 192). A chain of times, each comparable with the next, can span a long range of $\ln t$. Example (`e4_rest.py`): $g$ moves for distances 1–3 and then rests. $J=0$ exactly from distance 5 on, but $F-2=-0.54,-0.34,-0.19$ and $F_2=3.4,3.3,3.0$ at distances 5, 6, 7 ($F-2=0.02$, $F_2=0.65$ at 14). So the loops are less local than $J$, and "like this term" in [H4] is not right either.
**Fix.** State the lemma and the corollary, derive the theorem from them, and write "only from times between $t'$ and $t$, and only from chains of times with comparable distances; such a chain can extend over $\Delta\ln t\sim\ell_0$".

### MINOR

1. **Sign and size of the two-loop term** (l. 47, 109, 224, 226, 314, 372, 680, 729: "they weaken the memory term"). In (2.18) the two-loop term has the *opposite* sign. In units of the one-loop reduction $R_1$ it is $3.4R_1^2$ ($d=3$, uniform mass) and $5R_1^2$ (one localised mode), so it cancels the one-loop term at $R_1=0.29$ and 0.2. Consequences:
   * Near a local instability the expansion fails already at $R_1\approx0.2$–0.3, not at "order one".
   * If $F_2\propto\ell_0$, the two-loop term there is $\sim[\mathcal T/(\mu_3\Delta\sigma^2)]^2(\mu_3g_0)^{1/2}\varepsilon^{-6}$. It reaches one at $\varepsilon\sim\{[\mathcal T/(\mu_3\Delta\sigma^2)](\mu_3g_0)^{1/4}\}^{1/3}$, before the one-loop term (l. 226). This still vanishes with $g_0$, but more slowly; if every further loop had the same power, the limit would be $[\mathcal T/(\mu_3\Delta\sigma^2)]^{1/3}$.
   * Sec. 13 (l. 680), "in all cases calculated at one loop, the loops make the motion faster": add that the two-loop term acts in the opposite direction, so the sign of the net effect near instabilities is open.
   * "As long as the factor in (2.18) is positive" is no condition: $1-0.167z+0.095z^2\ge0.92$ for all $z=\mathcal T/(\mu_3\Delta\sigma^2)$. What is meant is that the full sum does not reverse the sign of $J$.
2. **"below 0.1 %"** (l. 47, 224, 372, 729, README l. 26). This is the uniform-mass value 0.00078. On the actual static solution, for which the text quotes 0.102 instead of 0.083 at one loop, I get for the two-loop integral 0.163(6) instead of 0.095 (0.103 for uniform mass on the same lattice), i.e. 0.0013 (`g_static_two.py`; the same code gives 0.104(2) for the one-loop integral). In addition $F_2$ can exceed its value from (2.18), by a factor of up to 1.44 at $\chi=0.3\,\ell_0$, $\ell_0\approx3$. Write "about 0.1 %" and 0.0005–0.002 in the table of Sec. 5 (l. 333).
3. **Summaries that say more than 2.5.** 2.5 has two loops for *uniform* $g$ only, and numerically.
   * l. 3: "shown to two loops only". Better: "shown numerically at one loop, and at two loops for a $g$ that is uniform in space".
   * l. 109 (row 4), l. 314 ($d_c$), l. 372 (Sec. 7, item 1), l. 729 (Sec. 15), README l. 33: "uniform $g$" is missing. l. 372 cites (2.17), which is one loop only.
   * Consistent with 2.5: [H4] (except MAJOR 3 and MINOR 2), l. 333, l. 336, l. 380, l. 668 (one loop, labelled so), README l. 26 and 46.
4. **$d_c$ paragraph (l. 314), two loops for $4<d<6$.** 2.5 treats the two-loop momentum integral in $d=3$ only. By the counting that gives $(6-d)/4$ at one loop, with $F_2$ roughly linear in $\chi_p$ for $\chi_p<\chi_q$ (seen in my runs), I get the power $\frac12$ for $d\le5$ and $(6-d)/2$ for $5<d<6$. This is never smaller than the one-loop power, so the sentence is all right, but the reason should be given.
5. **(2.18) is exact, not [N].** See the first row of the table below. The label can be [D], as for (2.14). The coefficient of $\chi_q^4\chi_p\chi_{q-p}$ is zero.
6. **Points where a reader gets stuck.**
   * l. 205: "inserted into the two-loop diagram". Which one? Give the formula: $-\frac{\mathcal T^2}4V_{ijk}(GSG)_{jk}$ with $S=VGGV$ and $G=(\chi^{-1}-W_\varphi)^{-1}T$ (the $T$ is missing in the text). Say why there is only one diagram: $g$ is the exact mean, so tadpoles are contained in it. In the static part the background $c$ is the tree solution; the change of convention is not mentioned. Say that $q$ belongs to the two outer lines.
   * l. 208: the time of observation of the $F_2$ table ($\ell=\ell_0$) is not given, nor that "its value from (2.18)" uses the actual $J[g]$.
   * l. 215: "extrapolated from up to 32 time steps": say how. With the $N=48$ values, which are now in `dyn_loops_two.out`, I used two forms, $a+bN^{-p}$ (from $N=12,24,48$) and $a+(b+c\ln N)/N$ (from 24, 32, 48). On the one-loop $\kappa$ they enclose the known value within its uncertainty at $y=0.1$–4. For $F_2/y$ they give 3.09, 6.1–6.2, 8.0–8.2 and 7.8–8.3 at $y=0.1$, 0.25, 0.5 and 1, and 5.8–6.3 at $y=2$ (`k_prod.py`). So the upper end of "8–10" at $y=1$ is not supported, and $F_2/y$ seems to fall again beyond $y=1$ (with the reservation that at $y=2$ the runs are shorter than the memory $2\zeta(2)y$). This supports "at most linear" better than the numbers in the text.
   * l. 217–222: "block" means a region of space in *Dynamics* and an interval of time here. In step 1, say why $Q_u$ is not counted (it branches off at $u-1$, outside). In step 2, "$n$" is the number in a group, while $T$ contains the total number, which stays 1.
   * l. 203: $(1+\ell/b\ell_0)$ should read $(1+\ell/(b\ell_0))$; $\chi^{-1}$ is a matrix in the sites here.

## What I checked and found correct

| item | how | result |
|---|---|---|
| order $\varphi^2$ of the two-loop term | `a_static.py`: static replicas, $n=6$–15 with $T$ at $n=1$ and $n=6$–22 with the true projector $T(n)$, random $\varphi$ with zero row sums, exact arithmetic modulo two primes, continued to $n=1$ | multiples of $\varphi_{ab}^2+(\varphi^2)_{ab}=-J$ with coefficients 0, 4, 2, 8 for $\chi_q^4\chi_p\chi_r$, $\chi_q^3\chi_p^2\chi_r$, $\chi_q^2\chi_p^3\chi_r$ (each also with $p\leftrightarrow r$), $\chi_q^2\chi_p^2\chi_r^2$; **total 20**. Extra term $\propto{\rm Tr}\,\varphi^2$, zero in the dynamics; no term $(\varphi^2)_{aa}+(\varphi^2)_{bb}$. Orders $\varphi^0$, $\varphi^1$ vanish. One loop: 2, 0, $-2$ |
| the same in the dynamics | `f_small.py`: own code, random $g(t)$, 3 and 4 steps, four sets of masses | (2.18) within $10^{-5}$ |
| symmetry factor, sign, tadpoles | by hand, one-variable cubic theory: $\langle\varphi\rangle=\frac v2\mathcal T+\frac58v^3\mathcal T^2$ from moments and from the 1PI equation with $-\frac{\mathcal T^2}4v^3G^4$ | agree; the tadpole diagrams come out of the exact mean |
| $12\chi^3\chi^2\chi+8\chi^2\chi^2\chi^2$; $23/(1728\pi^2M^6)$ | relabelling $q\leftrightarrow p$; position space: $15/1728+8/1728$ | correct; 0.0952 at $M^2=0.242$, 0.00078 for 0.0903 |
| $F$, $F_2$ at finite $y$ | `b_dyn.py`: own code, each source pair singled out and solved separately, no function of the author; test with explicit replicas for multiplicities (1,1,2,2), (1,1,3,1,2), (1,1,4), (1,1,1,2,1) | author's numbers to all printed digits, or 1 in the last: changing slope $N=4,6,8,12,16,24$ ($F_2=3.128326$, 4.301631, 5.031850, 5.915079, 6.459236, 7.147075); constant slope 4 cases |
| `sites` | `h4_sites.py`, own solver | 16 values at $N=4$, 8 reproduced |
| shift of the moving background by a constant | own code | $F$, $F_2$ unchanged to $10^{-9}$ |
| ultrametric theorem | read line by line; `e_ultra.py`: random hierarchies, value of $\varphi$ different for every *block* (more general than the author's test), all external pairs, $N=2$–7, 166 pairs; the same in exact arithmetic (`m_test.py`), generic value for every block, 151 pairs | $\lvert F-2\rvert<2\cdot10^{-10}$, $\lvert F_2\rvert<3\cdot10^{-6}$ in floating point; $F=2$, $F_2=0$ exactly for all 151. I could not break it. |

*The proof, step by step.* Step 1: correct, also for unequal sub-blocks. Step 2: correct. At every order in $\varphi$ a diagram is a polynomial in the numbers of the groups if $T$ is taken at total number 1, which does not change when groups are merged or dropped. One external replica in a group with $n=1$ leaves $n-1=0$ others. Step 3: correct. External replicas in different sub-blocks are allowed because each sub-block then contains one of them; the copies that branch off between sub-blocks have the overlap of $B$ with everything in $B$. Last sentence: correct. A uniform background acts as $c\,U$ and vanishes in every diagram by the rule of the static part. "Static" means $F=2$, $F_2=0$, and at higher orders a number independent of $g$.
*Scaling.* $y\propto\ell_0\propto(\mu_3g_0)^{-1/2}$; one loop $[\mathcal T/(\mu_3\Delta\sigma^2)](\mu_3g_0)^{1/2}$ and two loops $[\mathcal T/(\mu_3\Delta\sigma^2)]^2(\mu_3g_0)^{1/2}$ for $F_2\propto\ell_0$ are correct, and so is the prefactor 0.22 in (2.17).

## What I did not check

* Two loops for space-dependent $g$; three or more loops; loops that contain $\mu_3$ vertices in a moving background.
* The exact two-loop value at $N=48$ with my own code (memory). There I rely on the author's output and on the agreement at $N\le24$.
* Absolute values at $\ell_0>4.4$. They come from the author's functions on his coarsened chain (my code gives the same at $\ell_0=3.7$ and 5.2, `b2_coarse.py`). The error of the coarsening is large (two-loop term 26–31 % too low at factor 2, 12–16 % at factor 1.5), so only the trends and the extrapolated values with their errors should be used.
* The $\varepsilon$ scaling near instabilities beyond the estimate in MINOR 1. The two-loop size on the static solution uses 6 samples, $32^3$ sites, lattice constant $\frac12$, and assumes that $g$ moves uniformly.
* (2.16), the constant $C$ and the one-loop table for changing slope (covered by `review_dynamic_loops.md`).
* `dyn_loops_three.py`, which appeared in `solution/code/` at 19:12, and any text newer than the snapshot.

The production run finished at 19:18. All values in the two-loop table of the text agree with the final `dyn_loops_two.out` (`k_prod.py`).

## Notes on my runs

* `b_dyn.py` contains an optional term that acts only on the non-critical modes and controls rounding. An early version of `e4_rest.py` without it gave wrong values ($F_2=0.99$ where 0 is exact). In exact arithmetic the term changes nothing (`m_test.py`, part 1), and the values quoted for `e4_rest.py` do not depend on its size.
* Resource limits: one early run (17 s) had no thread limit and used about 11 cores. Later, background and foreground runs together used more than 3 threads at times. I did not measure memory; two runs of about 2.7 and 2 GB overlapped, so 4 GB may have been exceeded for a short time. Timings of simulations that ran between 18:37 and 19:20 UTC may be affected.
