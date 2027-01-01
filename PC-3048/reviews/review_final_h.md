# Review H: corrected passages after review G (Sec. 13 "Above it", Sec. 7 item 3 and "Not derived", Sec. 8, Sec. 15, Sec. 16, README, status.json)

Final version, 2027-01-01 06:09 UTC (`date -u`). Referee with fresh context; own scripts and outputs in `scratch/review_h/`.
Two states of the text were read: **A** (06:04 UTC) and **B** (`solution.md` 06:07:41, `README.md` 06:07:34, `status.json` 06:08:06). My first version, finished at 06:07:12 UTC (its header wrongly said 06:09), contained findings 1–8 on state A. The author worked them in while I was still reading; I checked this in state B.

**Count: FATAL 0, MAJOR 0, MINOR 16.** 1–8 are done in state B, 9–16 are open. All numbers in the two tables of "Above it" and in the text around them are right.

## Open (state B)

**9 (MINOR). Sec. 13, Sec. 8, Sec. 15, README, status.json: new short form of finding 1.** Quoted: "with the same $\varphi$ within two times ($d=4$) and one time ($d=5$) the error of $\sigma_c$". Right in substance, but hard to understand, because it does not say that $\sigma_c$ has to be shifted, and in which direction (my own short form was no better). Sec. 13 itself is clear. *Corrected:* "with the same $\varphi$ if $\sigma_c$ is lower than the extrapolated value by nearly twice ($d=4$) or about once ($d=5$) its error".

**10 (MINOR). Sec. 13, first sentence of "*Above it*".** Quoted: "the relaxation has the form (8.1) as well". The number that supports this is missing; the text gives only the factors 1.43 and 1.14 that speak against a collapse with the $\varphi$ from below. *Add after the second table:* "With the $\varphi$ above $h_c$ the times at equal $y$ fall together within about 2 % (standard deviation in $\ln\ell$)". (`above_critical.out`: 1.9 and 1.3 %; mine, with $g_c$ and $1/\delta$ refitted: 1.5–2.3 % in $d=4$, 1.2–2.5 % in $d=5$, for $y$ between 0.05 and 0.2 above its limit.)

**11 (MINOR). Sec. 16, row 4; same in Sec. 2.5, second item of "The gaps are".** Quoted: "$F_3$ up to $N=12$ ($N=8$ at $y\approx1$)"; "three loops are calculated for up to eight steps ($F_3$ between $-7$ and $-17$ at $y=1$ and 2)". In `dyn_loops_three.out` $N=8$ exists at $y=2$ only; at $y=1$ the largest is $N=6$, as App. A.5 says. *Corrected:* "($N=6$ at $y=1$, $N=8$ at $y=2$)".

**12 (MINOR). Sec. 16, row 6.** Quoted: "an estimate for one of them, the random mass". Sec. 13 has a second one: walk and changed variance move the branch by $-0.006$ to $-0.007\,\sigma_G$, "so the position of the singularity for the square well has a correction of this size". *Add:* "; for the walk and the changed variance of the field a simulation with a simplified rule gives $-0.006$ to $-0.007\,\sigma_G$ for the square well (Sec. 13)".

**13 (MINOR). Sec. 16, row 12, against row 11 and Sec. 13.** Quoted: "Final exponents for $a\gg\xi_0$ only". Row 11 and Sec. 13 call the same numbers effective exponents. *Corrected:* "The late laws, with effective exponents, are seen for $a\gg\xi_0$ only".

**14 (MINOR). Sec. 16, row 13.** Quoted: "confirmed for infinite range", while the last column asks for a proof "that the mean delay stays finite for $v\to0$". For infinite range it does not stay finite, it grows as $\ln(1/v)$ (Sec. 9(vii), Sec. 15). *Corrected:* "confirmed for infinite range (with the logarithm that it has there), on random graphs and …"; last column: "… stays finite for $v\to0$ when the response has a finite range".

**15 (MINOR). Sec. 16, row 3.** Quoted: "The bound (2.7) does not need [H3], but the true $f_0$; with that of MCT it lies 8 % above the estimate". The reader is not told that it is a lower bound, so that the estimate violates it. *Corrected:* "The lower bound (2.7) does not need [H3], but it needs the true $f_0$; with that of MCT it lies 8 % above the estimate at A₃, i.e. the estimate violates it slightly". Row 14, last column: "in $d=2$" should be "in $d=1$ and 2", since the row is $d\le2$.

**16 (MINOR). status.json.** (a) `open_issues`, [H4]: "Not proved: limit of many time steps for two and more loops at fast motion". Sec. 2.5 and App. B.4 say that for one loop, too, this limit rests on numbers (and a second derivation that takes $\Phi=g+$const from there). *Corrected:* "limit of many time steps at fast motion (one and two loops: supported by numbers)". (b) `verified`, last sentence: "eight minor points, which are worked in" describes my first version; the final one has eight more.

## Done in state B (found in state A)

1. "the same $\varphi$ within the error of $h_c$" (Sec. 13, 8, 15, README, status.json): true in $d=5$, not in $d=4$, where $\varphi$ above minus below is $-0.121(27)$ at the extrapolated $h_c$, $-0.063(29)$ for $h_c$ lower by its error 0.001, $-0.030(30)$ for 0.0015, $-0.002(32)$ for 0.0019. Changed in all places; see 9 for the wording.
2. README, scaling formula: $\mathcal G$ → $\mathcal G_\pm$ (the limits of $y$ on the two sides are about $+2.6$ and $-1.1$ in $d=4$).
3. Sec. 13: "they differ by factors of up to 1.43" → "the values of $|\delta\sigma|^\varphi\ell$ at equal $y$ differ …".
4. Sec. 16, row 6: "their shift of $\sigma$ is only estimated" → only that of the random mass; $\mu_1$ not estimated.
5. Sec. 7, "*Not derived:*": "(2.4)", "(2.2)", "(5)" → "(Sec. 2.4)" etc.
6. Sec. 16, last paragraph: "Gaps 6–14 limit the range …" → 6–9 and 10–14 separated.
7. Sec. 15, "Not decided": "$d\le2$" → "$d\le2$ for $\mu_1<0$".
8. Sec. 16, row 9: "range of the ladder" → "range of a single ladder rung".

These changes introduced no new error apart from the wording in 9. The new sentence on the ends of the runs is right: all 8 runs in $d=4$ and 4 of 8 in $d=5$ end before the last time of the smallest distance.

## Found to be correct
Sec. 7, item 3 (agrees with Sec. 16, row 1); conditions for gaps 2 and 3 (agree with Secs. 2.3, 2.4(i), 7); exception for gaps 4 and 5 (agrees with Sec. 2.5(e) and, through gap 7, with Sec. 13); all references to gap and row numbers; row 10 (agrees with (13.1) and 9(vii)); 4 %, 75 %, 8 % in row 3; `status.json` "14 rows".

## Recomputed
With own code from the files `lattice_d4_L32_r275(up)_s1..8`, `lattice_d5_L16_r204(up)_s1..8`: all 24 entries of the first table (`table1.py`; statistical errors at most 0.010), the factors 1.43 and 1.14 (`ratio.py`), and all ten exponents of the second table with a new fit of the final states and a jackknife (`phi_both.py`): above 0.896(24), 0.922(27), 0.952(30) and 0.850(12), 0.875(13); below 1.018(5), 0.985(5), 0.954(5) and 0.901(4), 0.873(4). They agree with the text within 0.007. Simulations not rerun. What Sec. 7, item 3 says about arXiv:0903.4619 agrees with the TeX file in `sources/`: only local and non-local quadratic terms at second order; higher-order singularities neglected (footnote, line 129); "should be repeated in the inhomogeneous case to complete our proof" (line 172).
